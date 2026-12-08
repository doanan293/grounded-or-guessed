"""RQ4 (model families): paired differences with 95% template-cluster bootstrap CIs on the 50-program test subset,
per family and label set: FailLoc − SemLoc and SemLoc − SemLoc−Bonus, at Acc@1 and Acc@3. Same rankings and runs as
scripts/rq3_families.py (healthy finished repeats only); a family without three FailLoc repeats gets no FailLoc row.

    python scripts/rq3_families_ci.py --out data/rq3_families_ci.csv
"""
import argparse
import csv
import json
from pathlib import Path

from flx.gt import load_variants
from flx.stats import paired_diff_ci
from rq3_families import FAMILIES, ROOT, direct_files, file_ranks, run_ranks, usable_runs

PAIRS = (("llm_tests", "semloc"), ("semloc", "semloc_no_prior"))


def hits(ranks: dict, k: int) -> dict:
    return {p: r is not None and r <= k for p, r in ranks.items()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "rq3_families_ci.csv")
    args = ap.parse_args()
    sub = json.loads((ROOT / "data" / "subset50.json").read_text())["programs"]
    clusters = {r["program"]: int(r["cluster_t0.8"]) for r in csv.DictReader(open(ROOT / "data" / "semfault_templates.csv"))}
    rows = []
    for gname, gt in load_variants().items():
        if gname not in ("original", "repaired"):
            continue
        progs = [p for p in sub if p in gt]
        for label, prefix, _ in FAMILIES:
            runs = usable_runs(ROOT / "runs", prefix)
            ranks = {m: [run_ranks(r, gt, progs, m) for r in runs] for m in ("semloc", "semloc_no_prior")}
            ranks["llm_tests"] = [file_ranks(f, gt, progs) for f in direct_files("llm_tests", prefix, progs)]
            for a, b in PAIRS:
                if not ranks[a] or not ranks[b]:
                    continue
                row = {"gt": gname, "family": label, "a": a, "b": b, "n": len(progs)}
                for k in (1, 3):
                    d, lo, hi = paired_diff_ci([hits(r, k) for r in ranks[a]], [hits(r, k) for r in ranks[b]], progs, clusters)
                    row.update({f"d_acc{k}": d, f"d_acc{k}_lo": lo, f"d_acc{k}_hi": hi})
                rows.append(row)
                print(row)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
