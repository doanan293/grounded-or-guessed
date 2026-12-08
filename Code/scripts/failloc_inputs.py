"""What FailLoc's prompt gains from the failing tests' names and from their error messages → data/failloc_inputs.csv.

    python scripts/failloc_inputs.py
A 2x2 on the failing-test block of the FailLoc prompt (source + failing tests, no coverage; 3 Gemini repeats each):
                    no error text      first error line
  real test names   names              err
  test_1, test_2…   anon               anonerr
SemFault (test split): "names" is the published FailLoc run (direct_tests_test_gemini_r*): its prompt carried no
error text (pytest's -rf summary line has none for plain asserts). BugsInPy: the published FailLoc run
(direct_tests_bip_gemini_r*) had error text for 26/31 bugs (unittest messages reach that line), so all four cells
were rerun (--no-errors / --errors). LLM-Direct (source only) is the floor on SemFault.
Rows "cell" give Acc@1/3/5 (mean of repeats); rows "contrast" give paired differences with bootstrap 95% CIs
(SemFault: template clusters; BugsInPy: one bug = one unit).
"""
import csv
import json
from pathlib import Path

from flx.coverage import load
from flx.gt import load_variants
from flx.stats import paired_diff_ci

ROOT = Path(__file__).resolve().parents[1]
RANK = ROOT / "data" / "rankings"
SEMFAULT = {"direct": "direct_test_gemini_r", "names": "direct_tests_test_gemini_r", "err": "direct_err_test_gemini_r",
            "anon": "direct_anon_test_gemini_r", "anonerr": "direct_anonerr_test_gemini_r"}
BUGSINPY = {"published": "direct_tests_bip_gemini_r", "names": "direct_names_bip_gemini_r",
            "err": "direct_err_bip_gemini_r", "anon": "direct_anon_bip_gemini_r",
            "anonerr": "direct_anonerr_bip_gemini_r"}
CONTRASTS = {"error_with_names": ("err", "names"), "error_without_names": ("anonerr", "anon"),
             "names_with_error": ("err", "anonerr"), "names_without_error": ("names", "anon")}


def runs(prefix: str) -> list[dict]:
    """The names-only FailLoc runs (direct_tests_*) live in data/rankings/names_only/ once
    scripts/promote_error_runs.sh has put the error-message reruns in their place."""
    archived = sorted((RANK / "names_only").glob(f"{prefix}[0-9].json"))
    files = archived if prefix.startswith("direct_tests_") and archived else sorted(RANK.glob(f"{prefix}[0-9].json"))
    return [json.loads(f.read_text()) for f in files]


def hits(preds: list[dict], gt: dict, progs: list[str], k: int) -> list[dict]:
    return [{p: any(ln in gt[p] for ln in rep.get(p, [])[:k]) for p in progs} for rep in preds]


def acc(preds: list[dict], gt: dict, progs: list[str], k: int) -> float:
    hs = hits(preds, gt, progs, k)
    return sum(sum(h[p] for h in hs) / len(hs) for p in progs) / len(progs)


def table(bench: str, subset: str, preds: dict, gt: dict, progs: list[str], clusters: dict | None) -> list[dict]:
    rows = []
    for cell, ps in preds.items():
        if ps:
            rows.append({"bench": bench, "subset": subset, "kind": "cell", "name": cell, "n": len(progs),
                         "repeats": len(ps), **{f"acc{k}": round(acc(ps, gt, progs, k), 4) for k in (1, 3, 5)}})
    for name, (a, b) in CONTRASTS.items():
        if preds.get(a) and preds.get(b):
            row = {"bench": bench, "subset": subset, "kind": "contrast", "name": f"{name} ({a} - {b})",
                   "n": len(progs), "repeats": min(len(preds[a]), len(preds[b]))}
            for k in (1, 3):
                d, lo, hi = paired_diff_ci(hits(preds[a], gt, progs, k), hits(preds[b], gt, progs, k), progs, clusters)
                row[f"d_acc{k}"], row[f"d_acc{k}_lo"], row[f"d_acc{k}_hi"] = round(d, 4), round(lo, 4), round(hi, 4)
            rows.append(row)
    return rows


def main() -> None:
    rows = []
    test = json.loads((ROOT / "data" / "split.json").read_text())["test"]
    clusters = {r["program"]: int(r["cluster_t0.8"]) for r in csv.DictReader(open(ROOT / "data" / "semfault_templates.csv"))}
    preds = {c: runs(pre) for c, pre in SEMFAULT.items()}
    for gname, gt in load_variants().items():
        if gname in ("original", "repaired"):
            rows += table("semfault", gname, preds, gt, [p for p in test if p in gt], clusters)
    targets = json.loads((ROOT / "data" / "bugsinpy_targets.json").read_text())
    bugs = sorted(targets)
    gt = {b: set(targets[b]["faulty_lines"]) for b in bugs}
    covs = {b: load(ROOT / "data" / "coverage" / "bugsinpy" / f"{b}.json") for b in bugs}
    reached = [b for b in bugs if gt[b] & set().union(*(set(t["lines"]) for t in covs[b]["tests"] if not t["passed"]))]
    preds = {c: runs(pre) for c, pre in BUGSINPY.items()}
    for subset, progs in (("all", bugs), ("reached", reached)):
        rows += table("bugsinpy", subset, preds, gt, progs, None)
    fields = list(dict.fromkeys(k for r in rows for k in r))
    out = ROOT / "data" / "failloc_inputs.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        if r["kind"] == "cell":
            print(f"{r['bench']:9} {r['subset']:9} {r['name']:10} n={r['n']:3} x{r['repeats']} "
                  f"Acc@1 {100 * r['acc1']:5.1f}  Acc@3 {100 * r['acc3']:5.1f}  Acc@5 {100 * r['acc5']:5.1f}")
        else:
            print(f"{r['bench']:9} {r['subset']:9} {r['name']:36} dAcc@1 {100 * r['d_acc1']:+5.1f} "
                  f"[{100 * r['d_acc1_lo']:+.1f}, {100 * r['d_acc1_hi']:+.1f}]  dAcc@3 {100 * r['d_acc3']:+5.1f} "
                  f"[{100 * r['d_acc3_lo']:+.1f}, {100 * r['d_acc3_hi']:+.1f}]")


if __name__ == "__main__":
    main()
