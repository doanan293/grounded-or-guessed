import json
from types import SimpleNamespace

import openai
import pytest

from flx import llm_gateway


class FakeClient:
    """Stands in for openai.OpenAI; records calls and returns a scripted reply."""

    def __init__(self, content="hello", raise_exc=None, usage=(11, 7)):
        self.calls = 0
        self._content, self._raise, self._usage = content, raise_exc, usage
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **kwargs):
        self.calls += 1
        if self._raise is not None:
            raise self._raise
        msg = SimpleNamespace(content=self._content)
        usage = SimpleNamespace(prompt_tokens=self._usage[0], completion_tokens=self._usage[1])
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)], usage=usage, model="served-" + kwargs["model"])


def _rate_limit_error():
    # Build the SDK's own exception without touching its HTTP layer (openai 3.x uses httpx2).
    err = openai.RateLimitError.__new__(openai.RateLimitError)
    Exception.__init__(err, "slow down")
    return err


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("FLX_LLM_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setenv("FLX_LLM_LOG", str(tmp_path / "log.jsonl"))
    monkeypatch.setenv("FLX_RUN_ID", "default")
    monkeypatch.delenv("FLX_LLM_CACHE", raising=False)
    monkeypatch.delenv("FLX_LLM_OFFLINE", raising=False)  # the Docker image sets it; these tests use a fake client
    monkeypatch.setattr(llm_gateway.time, "sleep", lambda s: None)
    return tmp_path


def _use(monkeypatch, client):
    monkeypatch.setattr(llm_gateway, "_client", lambda: client)
    return client


def _log(env):
    return [json.loads(line) for line in (env / "log.jsonl").read_text().splitlines()]


def test_cache_hit_skips_api(env, monkeypatch):
    c = _use(monkeypatch, FakeClient())
    assert llm_gateway.chat("m", "s", "u", 0.8) == "hello"
    assert llm_gateway.chat("m", "s", "u", 0.8) == "hello"
    assert c.calls == 1
    assert [r["cache_hit"] for r in _log(env)] == [False, True]


def test_run_id_separates_cache(env, monkeypatch):
    c = _use(monkeypatch, FakeClient())
    monkeypatch.setenv("FLX_RUN_ID", "r1")
    llm_gateway.chat("m", "s", "u", 0.8)
    monkeypatch.setenv("FLX_RUN_ID", "r2")
    llm_gateway.chat("m", "s", "u", 0.8)
    assert c.calls == 2


def test_cache_disabled(env, monkeypatch):
    c = _use(monkeypatch, FakeClient())
    monkeypatch.setenv("FLX_LLM_CACHE", "0")
    llm_gateway.chat("m", "s", "u")
    llm_gateway.chat("m", "s", "u")
    assert c.calls == 2


def test_retries_then_raises(env, monkeypatch):
    c = _use(monkeypatch, FakeClient(raise_exc=_rate_limit_error()))
    monkeypatch.setenv("FLX_LLM_MAX_RETRIES", "2")
    with pytest.raises(llm_gateway.LLMUnavailable):
        llm_gateway.chat("m", "s", "u")
    assert c.calls == 3
    assert not list((env / "cache").glob("*.json"))


def test_empty_response_not_cached(env, monkeypatch):
    _use(monkeypatch, FakeClient(content=None))
    with pytest.raises(llm_gateway.LLMEmptyResponse):
        llm_gateway.chat("m", "s", "u")
    assert not list((env / "cache").glob("*.json"))


def test_log_records_tokens(env, monkeypatch):
    _use(monkeypatch, FakeClient(usage=(11, 7)))
    llm_gateway.chat("m", "s", "u", 0.3)
    rec = _log(env)[0]
    assert (rec["prompt_tokens"], rec["completion_tokens"], rec["error"]) == (11, 7, None)
    assert rec["model"] == "m" and rec["temperature"] == 0.3 and rec["run_id"] == "default"


def test_log_records_served_model(env, monkeypatch):
    _use(monkeypatch, FakeClient())
    llm_gateway.chat("m", "s", "u")
    llm_gateway.chat("m", "s", "u")
    assert [r["served_model"] for r in _log(env)] == ["served-m", "served-m"]


def test_require_served_refuses_substituted_model(env, monkeypatch):
    """An answer whose served model id does not match: it is neither returned nor cached, and the log says why."""
    c = _use(monkeypatch, FakeClient())  # FakeClient serves "served-<model>"
    monkeypatch.setenv("FLX_REQUIRE_SERVED", "deepseek")
    monkeypatch.setenv("FLX_LLM_MAX_RETRIES", "2")
    with pytest.raises(llm_gateway.LLMUnavailable):
        llm_gateway.chat("model-a", "s", "u")
    assert c.calls == 3 and not list((env / "cache").glob("*.json"))
    assert all("required 'deepseek'" in r["error"] for r in _log(env))


def test_require_served_ignores_cached_substituted_answer(env, monkeypatch):
    """An answer cached from a substituted model must not be replayed once a served model is required."""
    c = _use(monkeypatch, FakeClient(content="from-model-a"))
    llm_gateway.chat("model-a", "s", "u")  # cached with served_model "served-model-a"
    monkeypatch.setenv("FLX_REQUIRE_SERVED", "served-model")
    assert llm_gateway.chat("model-a", "s", "u") == "from-model-a" and c.calls == 1  # matches: cache reused
    monkeypatch.setenv("FLX_REQUIRE_SERVED", "deepseek")
    with pytest.raises(llm_gateway.LLMUnavailable):
        monkeypatch.setenv("FLX_LLM_MAX_RETRIES", "0")
        llm_gateway.chat("model-a", "s", "u")  # does not match: cache skipped, network answers wrongly, refused
    assert c.calls == 2


def test_require_served_accepts_matching_model(env, monkeypatch):
    c = _use(monkeypatch, FakeClient(content="ok"))
    monkeypatch.setenv("FLX_REQUIRE_SERVED", "deepseek")
    assert llm_gateway.chat("host-b-deepseek-x", "s", "u") == "ok"
    assert c.calls == 1 and _log(env)[0]["error"] is None


def test_client_timeout_from_env(monkeypatch):
    seen = {}
    monkeypatch.setattr(llm_gateway.openai, "OpenAI", lambda **kw: seen.update(kw) or object())
    monkeypatch.delenv("FLX_LLM_TIMEOUT", raising=False)
    llm_gateway._client()
    assert seen["timeout"] == 600
    monkeypatch.setenv("FLX_LLM_TIMEOUT", "900")
    llm_gateway._client()
    assert seen["timeout"] == 900


def test_non_retryable_api_error_is_logged_and_raised(env, monkeypatch):
    err = openai.PermissionDeniedError.__new__(openai.PermissionDeniedError)
    Exception.__init__(err, "quota or auth")
    c = _use(monkeypatch, FakeClient(raise_exc=err))
    with pytest.raises(openai.PermissionDeniedError):
        llm_gateway.chat("m", "s", "u")
    assert c.calls == 1
    rec = _log(env)[-1]
    assert rec["error"].startswith("PermissionDeniedError")
    assert not list((env / "cache").glob("*.json"))


def test_config_tag_and_max_tokens_separate_cache(env, monkeypatch):
    c = _use(monkeypatch, FakeClient())
    llm_gateway.chat("m", "s", "u")
    monkeypatch.setenv("FLX_CONFIG_TAG", "settings-v2")
    llm_gateway.chat("m", "s", "u")
    llm_gateway.chat("m", "s", "u", max_tokens=50)
    assert c.calls == 3


def test_timeouts_retry_less_than_rate_limits(env, monkeypatch):
    err = openai.APITimeoutError.__new__(openai.APITimeoutError)
    Exception.__init__(err, "timed out")
    c = _use(monkeypatch, FakeClient(raise_exc=err))
    monkeypatch.setenv("FLX_LLM_MAX_RETRIES", "6")
    monkeypatch.delenv("FLX_LLM_TIMEOUT_RETRIES", raising=False)
    with pytest.raises(llm_gateway.LLMUnavailable):
        llm_gateway.chat("m", "s", "u")
    assert c.calls == 2  # one retry for a timed-out (expensive) call by default


def test_empty_choices_is_empty_response(env, monkeypatch):
    c = _use(monkeypatch, FakeClient())
    c.chat.completions.create = lambda **kw: SimpleNamespace(choices=[], usage=None, model="m")
    with pytest.raises(llm_gateway.LLMEmptyResponse):
        llm_gateway.chat("m", "s", "u")


def test_offline_mode_never_calls_the_api(env, monkeypatch):
    """FLX_LLM_OFFLINE=1 replays the cache only: a miss raises, the client is never built or called."""
    def boom():
        raise AssertionError("network client used in offline mode")
    monkeypatch.setattr(llm_gateway, "_client", boom)
    monkeypatch.setenv("FLX_LLM_OFFLINE", "1")
    with pytest.raises(llm_gateway.LLMUnavailable, match="offline cache miss"):
        llm_gateway.chat("m", "s", "u", 0.8)
    assert _log(env)[-1]["error"].startswith("offline cache miss")
    monkeypatch.delenv("FLX_LLM_OFFLINE")
    _use(monkeypatch, FakeClient())
    llm_gateway.chat("m", "s", "u", 0.8)                     # fills the cache online
    monkeypatch.setenv("FLX_LLM_OFFLINE", "1")
    monkeypatch.setattr(llm_gateway, "_client", boom)
    assert llm_gateway.chat("m", "s", "u", 0.8) == "hello"   # replayed offline
