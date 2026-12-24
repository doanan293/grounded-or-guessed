import csv
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("v2dec", ROOT / "scripts" / "semloc_v2_decompose.py")
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)


def test_candidates_come_first_and_ties_take_the_worst_rank():
    assert v2.best_rank([7, 3], {3: 0.9, 5: 0.5, 6: 0.5}, {3}) == 2
    assert v2.best_rank([7, 3], {3: 0.9, 5: 0.5, 6: 0.5}, {5}) == 4  # tied with 6
    assert v2.best_rank([], {1: 0.2}, {9}) is None


def test_the_prior_is_removed_from_the_evidence():
    assert v2.evidence({"line_scores": {"4": 1.2, "5": 0.3}, "fault_line_pred": 4}) == {5: 0.3}


def test_released_decomposition_matches_the_authors_and_the_corollary():
    rows = {r["metric"]: r for r in csv.DictReader(open(ROOT / "data" / "semloc_v2_decomposition.csv"))}
    assert all(r["mismatches"] == "0" for r in rows.values())
    a = {k: float(v) for k, v in rows["acc1"].items() if k != "metric"}
    assert abs(a["both"] - a["candidates"]) < 1e-3  # evidence next to the candidates adds nothing at rank 1
    assert abs(2 * a["phi_constraints"] - a["constraints"]) < 1e-3
