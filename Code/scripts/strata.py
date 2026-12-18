"""Results by label-validation status and by program group (test split, Gemini 3.8 Flash, 3 repeats). No LLM call.

Answers two questions from the instructor's final notice (group M9):
  * label status: do the conclusions hold on programs whose label was confirmed by execution, moved by execution,
    left unverified, and for each source of the reviewed label (kept by the LLM pre-review, decided by a team member,
    overridden by execution)?
  * program groups: does FailLoc's lead over SemLoc, or the weight of SemLoc's LLM-guess bonus, differ between groups
    of programs (where the labelled line sits relative to coverage, template family size, number of failing tests,
    program length)?
  * template overlap with dev (sensitivity, not in the Holm family): does the result hold on test programs whose
    template cluster has no member in the dev split?

Unit of observation: the program (hits averaged over the three repeats before anything else). CIs: 95% bootstrap over
template clusters (10 000 draws). Heterogeneity across groups: permutation test of the between-group sum of squares
(flx.stats.heterogeneity_perm, 9 999 permutations, so p cannot fall below 1e-4), Holm-corrected over every test in the
file. Outputs: data/strata.csv (one row per stratum and method) and data/strata_heterogeneity.csv.

    python scripts/strata.py
"""
import csv
import importlib.util
import json
from pathlib import Path

from flx._semloc import SEMLOC_ROOT
from flx.coverage import load
from flx.gt import load_variants
from flx.labels import labels_for
from flx.params import chosen_params
from flx.stats import heterogeneity_perm, paired_diff_ci

ROOT = Path(__file__).resolve().parents[1]
COV = ROOT / "data" / "coverage" / "semfault"
CLUSTERS = {r["program"]: int(r["cluster_t0.8"]) for r in csv.DictReader(open(ROOT / "data" / "semfault_templates.csv"))}
N_PERM = 9999


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rq2 = _load("rq2_ours")
holm = _load("holm_main").holm
METHODS = {"semloc": "SemLoc", "semloc_no_prior": "SemLoc w/o bonus", "llm_direct": "LLM-Direct",
           "llm_tests": "FailLoc", "llm_coverage": "FailLoc+Cov"}
CONTRASTS = {"failloc_vs_semloc": ("llm_tests", "semloc"), "bonus": ("semloc", "semloc_no_prior")}


def hits_per_repeat(gt: dict, progs: list[str], gname: str) -> dict[str, list[dict]]:
    """method → [ {program: rank} per repeat ] on the test split under one label set."""
    params = chosen_params(gname if gname != "verified_strict" else "repaired")
    out: dict[str, list[dict]] = {m: [] for m in METHODS}
    for i in (1, 2, 3):
        sem = rq2.semloc_variants(ROOT / "runs" / f"semloc_test_gemini_r{i}", gt, progs, params)
        out["semloc"].append(sem["semloc"])
        out["semloc_no_prior"].append(sem["semloc_no_prior"])
        for m, f in (("llm_direct", "direct"), ("llm_tests", "direct_tests"), ("llm_coverage", "direct_cov")):
            preds = json.loads((ROOT / "data" / "rankings" / f"{f}_test_gemini_r{i}.json").read_text())
            out[m].append(rq2.ranks_from_list(preds, gt, progs))
    return out


def hit(reps: list[dict], k: int) -> list[dict]:
    return [{p: r.get(p) is not None and r[p] <= k for p in r} for r in reps]


def avg_hit(reps: list[dict], p: str, k: int) -> float:
    return sum(r.get(p) is not None and r[p] <= k for r in reps) / len(reps)


def dev_overlap(test: list[str], dev: list[str]) -> dict[str, str]:
    """program → 'shared_with_dev' if its template cluster also has a dev program, else 'test_only'."""
    dev_clusters = {CLUSTERS[p] for p in dev}
    return {p: "shared_with_dev" if CLUSTERS[p] in dev_clusters else "test_only" for p in test}


def program_groups(test: list[str], gt_rep: dict) -> dict[str, dict[str, str]]:
    """grouping → {program: group}; groupings that do not depend on the label set use the repaired labels' programs."""
    verified = {v["program"]: v["status"] for v in json.loads((ROOT / "data" / "semfault_verified_gt.json").read_text())}
    reviewed = {r["program"]: r["source"] for r in json.loads((ROOT / "data" / "semfault_reviewed_gt.json").read_text())}
    n_fail = {r["program"]: int(r["n_fail"]) for r in csv.DictReader(open(ROOT / "data" / "semfault_labels.csv"))}
    size: dict = {}
    for c in CLUSTERS.values():
        size[c] = size.get(c, 0) + 1
    loc = {p: sum(1 for ln in (SEMLOC_ROOT / "benchmark" / "programs" / f"{p}.py").read_text().splitlines()
                  if ln.strip() and not ln.strip().startswith("#")) for p in test}
    cuts = sorted(loc[p] for p in test)
    t1, t2 = cuts[len(cuts) // 3], cuts[2 * len(cuts) // 3]
    cat = labels_for({p: gt_rep[p] for p in test if p in gt_rep}, COV)
    return {
        "repair_status": {p: verified.get(p, "unverified") for p in test},
        "review_source": {p: reviewed[p] for p in test},
        "coverage_category": cat,
        "template_family": {p: "singleton" if size[CLUSTERS[p]] == 1 else "family>=2" for p in test},
        "failing_tests": {p: "1" if n_fail[p] == 1 else ">=2" for p in test},
        "length_tercile": {p: "short" if loc[p] < t1 else ("medium" if loc[p] < t2 else "long") for p in test},
    }


# which label set each grouping is read under (a grouping by repair status is read under the original and the repaired
# labels, so a reader sees how moving a label moves each method)
PLAN = {"repair_status": ("original", "repaired", "reviewed"), "review_source": ("reviewed",),
        "coverage_category": ("repaired",), "template_family": ("repaired", "reviewed"),
        "failing_tests": ("repaired", "reviewed"), "length_tercile": ("repaired", "reviewed"),
        "dev_overlap": ("original", "repaired", "reviewed")}
NO_HET = {"dev_overlap"}  # a sensitivity split: reported per group, kept out of the heterogeneity/Holm family


def main() -> None:
    split = json.loads((ROOT / "data" / "split.json").read_text())
    test = split["test"]
    variants = load_variants()
    groups = program_groups(test, variants["repaired"])
    groups["dev_overlap"] = dev_overlap(test, split["dev"])
    per_gt = {}
    rows, het = [], []
    for grouping, gts in PLAN.items():
        for gname in gts:
            gt = variants[gname]
            progs = [p for p in test if p in gt]
            if gname not in per_gt:
                per_gt[gname] = hits_per_repeat(gt, progs, gname)
            reps = per_gt[gname]
            g = {p: groups[grouping][p] for p in progs if p in groups[grouping]}
            for name in sorted(set(g.values())):
                plist = [p for p in progs if g.get(p) == name]
                row = {"grouping": grouping, "gt": gname, "group": name, "n": len(plist),
                       "clusters": len({CLUSTERS[p] for p in plist})}
                for m in METHODS:
                    for k in (1, 3):
                        row[f"{m}_acc{k}"] = round(sum(avg_hit(reps[m], p, k) for p in plist) / len(plist), 4)
                for cname, (a, b) in CONTRASTS.items():
                    for k in (1, 3):
                        d, lo, hi = paired_diff_ci(hit(reps[a], k), hit(reps[b], k), plist, CLUSTERS)
                        row[f"{cname}_d{k}"], row[f"{cname}_d{k}_lo"], row[f"{cname}_d{k}_hi"] = d, lo, hi
                rows.append(row)
            if len(set(g.values())) < 2 or grouping in NO_HET:
                continue
            for cname, (a, b) in CONTRASTS.items():
                for k in (1, 3):
                    d = {p: avg_hit(reps[a], p, k) - avg_hit(reps[b], p, k) for p in g}
                    q, pv, mode, res = heterogeneity_perm(d, g, CLUSTERS, n_perm=N_PERM)
                    het.append({"grouping": grouping, "gt": gname, "contrast": cname, "metric": f"acc{k}",
                                "groups": len(set(g.values())), "n": len(g), "Q": q, "p_perm": round(pv, 6),
                                "perm_unit": mode, "n_perm": N_PERM, "resolution": round(res, 6)})
    for h, adj in zip(het, holm([h["p_perm"] for h in het])):
        h["p_holm"], h["family_size"] = round(adj, 6), len(het)
    for path, data in ((ROOT / "data" / "strata.csv", rows), (ROOT / "data" / "strata_heterogeneity.csv", het)):
        with open(path, "w", newline="", encoding="utf8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(data)
    print(f"{len(rows)} strata, {len(het)} heterogeneity tests")


if __name__ == "__main__":
    main()
