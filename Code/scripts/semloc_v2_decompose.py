"""Grounded or guessed, on SemLoc v2: split its accuracy between the LLM's candidate lines and the constraint evidence.

No LLM call and no execution of SemLoc: reads the authors' released outputs inside the v2 artifact
(doi:10.5281/zenodo.23119381, semloc-artifact_v2.zip, md5 f0395370f051308bb7e3b7a314e3df08, CC-BY 4.0; not redistributed
here). For every run (4 models x 3) and SemBugs program we rebuild three rankings from the raw files, following the
artifact's src/semloc/ranking.py and experiments/evaluate.py (worst-case ties):
    candidates   the LLM's own lines, in its order (tier L)
    constraints  lines with constraint evidence, the 1.2 fault-line prior removed (tier S)
    both         L, then S (the paper's "SemLoc w/o CF")
and check each best rank against the authors' expected/eval/per_program.csv. Two-player Shapley values as in decompose.py.

    python scripts/semloc_v2_decompose.py semloc-artifact_v2.zip     # writes data/semloc_v2_decomposition.csv, ~10 s
"""
import csv
import hashlib
import json
import sys
import zipfile
from pathlib import Path

from flx.decompose import shapley

ROOT = Path(__file__).resolve().parents[1]
MD5 = "f0395370f051308bb7e3b7a314e3df08"
PRIOR = 1.2
THEIRS = {"candidates": "semloc_Llist", "constraints": "semloc_constraints", "both": "semloc_noCF"}


def best_rank(cands: list[int], evidence: dict[int, float], truth: set[int]) -> int | None:
    """Best rank of a faulty line: candidates first in their order, then evidence lines, ties at the worst rank."""
    ranks = {ln: i + 1 for i, ln in enumerate(cands)}
    rest = {ln: s for ln, s in evidence.items() if ln not in ranks}
    for ln, s in rest.items():
        ranks[ln] = len(cands) + sum(o >= s - 1e-12 for o in rest.values())
    return min((ranks[t] for t in truth if t in ranks), default=None)


def candidates(cj) -> list[int]:
    if not isinstance(cj, dict):
        return []
    raw = cj.get("fault_lines") if isinstance(cj.get("fault_lines"), list) and cj["fault_lines"] else [cj.get("fault_line")]
    return list(dict.fromkeys(int(x) for x in raw if isinstance(x, int) or (isinstance(x, str) and x.isdigit())))


def evidence(sc) -> dict[int, float]:
    if not isinstance(sc, dict):
        return {}
    s = {int(k): float(v) for k, v in sc.get("line_scores", {}).items()}
    if sc.get("fault_line_pred") in s:
        s[sc["fault_line_pred"]] -= PRIOR
    return {k: v for k, v in s.items() if v > 1e-9}


def main(path: str) -> None:
    if hashlib.md5(Path(path).read_bytes()).hexdigest() != MD5:
        sys.exit("not the v2 artifact this script was written for (md5 differs)")
    z = zipfile.ZipFile(path)
    names, root = set(z.namelist()), "semloc-artifact/"
    rows = [r for r in csv.DictReader(z.read(root + "expected/eval/per_program.csv").decode().splitlines())
            if r["dataset"] == "sembugs" and not r["label"].startswith(("daikon", "dbook", "union", "sbfl"))]
    key = lambda r: (r["label"], r["temperature"], r["repeat"])
    theirs = {(*key(r), r["program"], r["method"]): int(float(r["best_rank"])) if r["best_rank"] else None for r in rows}
    truth = {r["program"]: set(json.loads(r["gt"])) for r in rows}
    runs = sorted({key(r) for r in rows if r["method"] == "semloc"})
    load = lambda n: json.loads(z.read(n)) if n in names else None
    ranks, mismatches = {m: [] for m in THEIRS}, 0
    for label, temp, rep in runs:
        base = f"{root}outputs/sembugs/{label}/T{'0.0' if temp == 'cli-default' else temp}/r{rep}/"
        for p in sorted(truth):
            c, e = candidates(load(f"{base}constraints/{p}.json")), evidence(load(f"{base}scores/{p}.json"))
            for m, r in (("candidates", best_rank(c, {}, truth[p])), ("constraints", best_rank([], e, truth[p])),
                         ("both", best_rank(c, e, truth[p]))):
                ranks[m].append(r)
                mismatches += r != theirs[(label, temp, rep, p, THEIRS[m])]
    out = []
    for k in (1, 3, 5):
        acc = {m: sum(r is not None and r <= k for r in v) / len(v) for m, v in ranks.items()}
        game = {frozenset(): 0.0, frozenset({"L"}): acc["candidates"], frozenset({"S"}): acc["constraints"],
                frozenset({"L", "S"}): acc["both"]}
        phi = shapley(lambda s: game[s], ["L", "S"])
        out.append({"metric": f"acc{k}", "programs": len(truth), "runs": len(runs), **{m: round(a, 4) for m, a in acc.items()},
                    "phi_candidates": round(phi["L"], 4), "phi_constraints": round(phi["S"], 4),
                    "cells": 3 * len(ranks["both"]), "mismatches": mismatches})
    with open(ROOT / "data" / "semloc_v2_decomposition.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(*out, sep="\n")


if __name__ == "__main__":
    main(sys.argv[1])
