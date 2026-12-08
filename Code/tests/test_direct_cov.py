from flx.direct_cov import build_prompt, parse_ranking

COV = {"program": "prog", "tests": [
    {"id": "t::test_a", "passed": True, "lines": [2, 3, 5, 7]},
    {"id": "t::test_b", "passed": True, "lines": [2, 3, 5, 7]},
    {"id": "t::test_c", "passed": False, "lines": [2, 3, 5, 7]},
    {"id": "t::test_d", "passed": False, "lines": [2, 3, 4]}]}
SRC = "def f(x):\n    y = x * 2\n    if x > 100:\n        return y\n    if x < -100:\n        return -1\n    return y - 1 if x == 3 else y\n"


def test_prompt_annotates_coverage():
    p = build_prompt(SRC, [{"name": "test_c", "error": "assert 5 == 6"}], COV)
    assert "7:     return y - 1 if x == 3 else y   [f=1/p=2]" in p
    assert "6:         return -1   [f=0/p=0]" in p
    assert "test_c" in p and "assert 5 == 6" in p


def test_parse_ranking_tolerates_fences():
    assert parse_ranking('```json\n{"lines": [7, 4, 3]}\n```') == [7, 4, 3]


def test_parse_ranking_bad_json_empty():
    assert parse_ranking("line 7 is wrong") == []
    assert parse_ranking('{"lines": "seven"}') == []


def test_prompt_first_line_offsets_numbering():
    """BugsInPy target functions keep their absolute line numbers; the default keeps SemFault prompts (and cache) intact."""
    cov = {"program": "b", "tests": [{"id": "t.f", "passed": False, "lines": [41]},
                                      {"id": "t.p", "passed": True, "lines": [40, 41]}]}
    p = build_prompt("def f(x):\n    return x + 1\n", [{"name": "t.f", "error": ""}], cov, first_line=40)
    assert "40: def f(x):   [f=0/p=1]" in p and "41:     return x + 1   [f=1/p=1]" in p
    assert build_prompt(SRC, [], COV) == build_prompt(SRC, [], COV, first_line=1)
    assert "1: def f(x):" in build_prompt(SRC, [], COV)


def test_parse_failed_keeps_declared_only():
    from flx.direct_cov import parse_failed
    out = ("FAILED test/test_utils.py::TestUtil::test_parse_iso8601 - AssertionError: 1 != 2\n"
           "FAILED test/test_utils.py::TestUtil::test_compat_getenv - KeyError: 'HOME'\n")
    got = parse_failed(out, {"test.test_utils.TestUtil.test_parse_iso8601"})
    assert got == [{"name": "test.test_utils.TestUtil.test_parse_iso8601", "error": "AssertionError: 1 != 2"}]


def test_prompt_without_coverage_keeps_everything_else():
    """Ablation: same prompt minus the per-line [f/p] annotations and the sentence that explains them."""
    fails = [{"name": "test_c", "error": "assert 5 == 6"}]
    full, abl = build_prompt(SRC, fails, COV), build_prompt(SRC, fails, COV, coverage=False)
    assert "[f=" not in abl and "annotated" not in abl
    assert "7:     return y - 1 if x == 3 else y\n" in abl
    assert "exactly one faulty line. 2 tests fail and 2 pass." in abl
    assert "test_c: assert 5 == 6" in abl and abl.endswith("most suspicious first.")
    assert build_prompt(SRC, fails, COV, coverage=True) == full


JUNIT = """<?xml version="1.0" encoding="utf-8"?><testsuites><testsuite name="pytest">
<testcase classname="test_votes_apportion" name="test_ok_pass" time="0.001" />
<testcase classname="test_votes_apportion" name="test_truncation_sum_equals_total_fail" time="0.006"><failure message="AssertionError: sum=9, expected 10 (lost remainder)&#10;assert 9 == 10">E ...</failure></testcase>
<testcase classname="test.test_utils.TestUtil" name="test_compat_getenv" time="0.1"><error message="KeyError: 'HOME'">E ...</error></testcase>
<testcase classname="t" name="test_blank" time="0.1"><failure message="">E ...</failure></testcase>
</testsuite></testsuites>"""


def test_junit_messages_first_line_of_failures_and_errors(tmp_path):
    from flx.direct_cov import junit_messages
    x = tmp_path / "r.xml"
    x.write_text(JUNIT)
    got = junit_messages(x)
    assert got["test_votes_apportion.test_truncation_sum_equals_total_fail"] == \
        "AssertionError: sum=9, expected 10 (lost remainder)"
    assert got["test.test_utils.TestUtil.test_compat_getenv"] == "KeyError: 'HOME'"
    assert got["t.test_blank"] == ""
    assert "test_votes_apportion.test_ok_pass" not in got


def test_junit_messages_missing_file_is_empty(tmp_path):
    from flx.direct_cov import junit_messages
    assert junit_messages(tmp_path / "none.xml") == {}


def test_prompt_anonymised_test_names():
    """`anon_tests=True` replaces each failing test's name by test_1, test_2, ... and keeps its error."""
    fails = [{"name": "test_truncation_sum_equals_total_fail", "error": "AssertionError: sum=9"},
             {"name": "test_other_fail", "error": ""}]
    p = build_prompt(SRC, fails, COV, coverage=False, anon_tests=True)
    assert "truncation" not in p and "test_other_fail" not in p
    assert "- test_1: AssertionError: sum=9\n- test_2: \n" in p
    assert build_prompt(SRC, fails, COV, anon_tests=False) == build_prompt(SRC, fails, COV)


def test_failing_tests_with_errors_on_real_program():
    """SemFault votes_apportion: the default keeps the published (name-only) prompt; errors=True adds the message."""
    from flx._semloc import SEMLOC_ROOT
    from flx.direct_cov import failing_tests
    b = SEMLOC_ROOT / "benchmark"
    prog, test = b / "programs" / "votes_apportion.py", b / "testcases" / "test_votes_apportion.py"
    src = prog.read_text()
    assert failing_tests(src, prog, test) == [{"name": "test_truncation_sum_equals_total_fail", "error": ""}]
    assert failing_tests(src, prog, test, errors=True) == [
        {"name": "test_truncation_sum_equals_total_fail", "error": "AssertionError: sum=9, expected 10 (lost remainder)"}]


def test_failing_tests_with_errors_class_based_tests():
    """Class-based tests (path::Class::test): the name stays the bare test name, the message is still found."""
    from flx._semloc import SEMLOC_ROOT
    from flx.direct_cov import failing_tests
    b = SEMLOC_ROOT / "benchmark"
    prog, test = b / "programs" / "adjust_supply.py", b / "testcases" / "test_adjust_supply.py"
    got = failing_tests(prog.read_text(), prog, test, errors=True)
    assert got and all(t["error"] and "::" not in t["name"] for t in got)
    assert [t["name"] for t in got] == [t["name"] for t in failing_tests(prog.read_text(), prog, test)]


def test_prompt_drop_errors_keeps_names_only():
    fails = [{"name": "test.test_utils.TestUtil.test_match_str", "error": "AssertionError: True is not false"}]
    p = build_prompt(SRC, fails, COV, coverage=False, drop_errors=True)
    assert "- test.test_utils.TestUtil.test_match_str: \n" in p and "AssertionError" not in p
    anon = build_prompt(SRC, fails, COV, coverage=False, drop_errors=True, anon_tests=True)
    assert "- test_1: \n" in anon and "match_str" not in anon
    assert build_prompt(SRC, fails, COV, drop_errors=False) == build_prompt(SRC, fails, COV)
