"""Single entry point for every LLM call in the experiments.

All calls go to the OpenAI-compatible proxy (FLX_LLM_BASE_URL). Each call is
logged as one JSONL record and, unless FLX_LLM_CACHE=0, cached on disk under a
key that includes FLX_RUN_ID, so repeated runs of one configuration (different
run ids) always reach the model while re-running the same run id is free.
"""
import hashlib
import json
import os
import tempfile
import time
from pathlib import Path

import openai

RETRYABLE = (openai.RateLimitError, openai.APIConnectionError, openai.APITimeoutError,
             openai.InternalServerError)


class LLMUnavailable(RuntimeError):
    """The model could not be reached after all retries."""


class LLMEmptyResponse(RuntimeError):
    """The model answered with no content."""


def _client() -> openai.OpenAI:
    return openai.OpenAI(base_url=os.environ.get("FLX_LLM_BASE_URL", "http://localhost:8317/v1"),
                         api_key=os.environ.get("FLX_LLM_API_KEY", ""),
                         timeout=float(os.environ.get("FLX_LLM_TIMEOUT", "600")), max_retries=0)


def _key(model, system, user, temperature, run_id, max_tokens=None, config_tag="") -> str:
    fields = {"model": model, "system": system, "user": user, "temperature": temperature, "run_id": run_id}
    # optional fields join the key only when set, so cache keys of earlier runs stay valid
    if max_tokens is not None:
        fields["max_tokens"] = max_tokens
    if config_tag:
        fields["config_tag"] = config_tag  # FLX_CONFIG_TAG: bump when proxy-side settings change
    blob = json.dumps(fields, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def _atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, path)


def _log(record: dict) -> None:
    path = Path(os.environ.get("FLX_LLM_LOG", "runs/llm_log.jsonl"))
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:  # one short line per write; appends are atomic enough across workers
        f.write(json.dumps(record) + "\n")


def chat(model: str, system: str, user: str, temperature: float = 0.0,
         max_tokens: int | None = None) -> str:
    run_id = os.environ.get("FLX_RUN_ID", "default")
    use_cache = os.environ.get("FLX_LLM_CACHE", "1") != "0"
    key = _key(model, system, user, temperature, run_id, max_tokens, os.environ.get("FLX_CONFIG_TAG", ""))
    cache_file = Path(os.environ.get("FLX_LLM_CACHE_DIR", "runs/llm_cache")) / f"{key}.json"
    rec = {"ts": time.time(), "run_id": run_id, "model": model, "temperature": temperature,
           "cache_hit": False, "prompt_tokens": None, "completion_tokens": None,
           "latency_s": None, "error": None, "served_model": None, "key": key}

    cached = json.loads(cache_file.read_text()) if use_cache and cache_file.exists() else None
    need = os.environ.get("FLX_REQUIRE_SERVED")
    if cached and need and need not in (cached.get("served_model") or ""):
        cached = None  # an earlier answer from a substituted model is not reused
    if cached:
        _log({**rec, "cache_hit": True, "prompt_tokens": cached.get("prompt_tokens"),
              "completion_tokens": cached.get("completion_tokens"), "served_model": cached.get("served_model")})
        return cached["content"]
    if os.environ.get("FLX_LLM_OFFLINE") == "1":  # replay-only: never touch the network
        _log({**rec, "error": f"offline cache miss: {key}"})
        raise LLMUnavailable(f"offline cache miss: {key}")

    max_retries = int(os.environ.get("FLX_LLM_MAX_RETRIES", "6"))
    # a timed-out call already cost a full FLX_LLM_TIMEOUT; retry it less than a cheap 429
    timeout_retries = int(os.environ.get("FLX_LLM_TIMEOUT_RETRIES", "1"))
    kwargs = {"model": model, "temperature": temperature,
              "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if max_tokens is not None:
        kwargs["max_tokens"] = max_tokens
    if os.environ.get("FLX_OMIT_TEMPERATURE") == "1":  # reasoning models on the OpenAI API accept only the default;
        kwargs.pop("temperature")                      # the Codex proxy dropped it silently, so luna runs match
    t0 = time.time()
    for attempt in range(max_retries + 1):
        try:
            resp = _client().chat.completions.create(**kwargs)
            need = os.environ.get("FLX_REQUIRE_SERVED")  # reseller routers may answer with another model: refuse that
            served = getattr(resp, "model", None) or ""
            if need and need not in served:
                _log({**rec, "latency_s": time.time() - t0, "served_model": served,
                      "error": f"served by {served!r}, required {need!r}"})
                if attempt >= max_retries:
                    raise LLMUnavailable(f"{model}: answered by {served!r}, required {need!r}")
                time.sleep(min(2 * 2 ** attempt, 60))
                continue
            break
        except openai.APIError as e:
            limit = min(max_retries, timeout_retries) if isinstance(e, openai.APITimeoutError) else max_retries
            if not isinstance(e, RETRYABLE) or attempt >= limit:
                _log({**rec, "latency_s": time.time() - t0, "error": f"{type(e).__name__}: {e}"[:300]})
                if not isinstance(e, RETRYABLE):
                    raise  # 4xx (bad model id, auth, quota refusal): logged, not retried
                raise LLMUnavailable(f"{model}: {e}") from e
            time.sleep(min(2 * 2 ** attempt, 60))

    content = resp.choices[0].message.content if resp.choices else None
    usage = getattr(resp, "usage", None)
    rec.update(latency_s=time.time() - t0,
               prompt_tokens=getattr(usage, "prompt_tokens", None),
               completion_tokens=getattr(usage, "completion_tokens", None),
               served_model=getattr(resp, "model", None))  # upstream may substitute the requested model
    if not content or not content.strip():
        _log({**rec, "error": "empty response"})
        raise LLMEmptyResponse(model)
    _log(rec)
    if use_cache:
        _atomic_write(cache_file, json.dumps({"content": content, "prompt_tokens": rec["prompt_tokens"],
                                              "completion_tokens": rec["completion_tokens"],
                                              "served_model": rec["served_model"]}))
    return content
