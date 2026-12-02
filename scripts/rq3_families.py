"""RQ3c: SemLoc, FailLoc and FailLoc+Cov across model families on the fixed 50-program test subset (3 repeats each, provider-default
reasoning), original and repaired ground truth.

    python scripts/rq3_families.py --out data/rq3_families.csv
"""
import argparse
import csv
import json
from pathlib import Path
from statistics import mean, stdev

from flx.coverage import load as load_cov
from flx.covgate import covgate_scores, semloc_attribute
from flx.gt import load_variants
from flx.params import chosen_params  # noqa: F401 (re-exported for pareto_data)
from flx.workdir import program_source
from flx.ranking import metrics, rank_of

ROOT = Path(__file__).resolve().parents[1]
COV = ROOT / "data" / "coverage" / "semfault"
RANK = ROOT / "data" / "rankings"
FAMILIES = [  # (label, run prefix, served model id)
    ("Gemini 3.8 Flash", "semloc_test_gemini", "gemini-3.8-flash-n"),
    ("GPT-6 luna", "semloc_sub50_luna", "gpt-6-luna"),
    ("Claude Sonnet 5.5", "semloc_sub50_claude55", "claude-sonnet-5-5"),
    ("gpt-oss-120b", "semloc_sub50_gptoss", "gpt-oss-120b-medium"),
    ("Gemini 3.5 Flash-Lite", "semloc_sub50_flashlite", "gemini-3.5-flash-lite"),
    ("DeepSeek V4.1 Flash", "semloc_sub50_deepseek", "deepseek-deepseek-v4.1-flash:free"),
]


def is_healthy(run: Path) -> bool:
    from flx.run_health import health
    return health(run, run.name, ROOT / "runs" / "llm_log.jsonl")["healthy"]


def usable_runs(runs_root: Path, prefix: str) -> list[Path]:
    """Finished repeats (summary written) that passed flx.run_health; partial or unhealthy runs never enter a table."""
    cands = [runs_root / f"{prefix}_r{i}" for i in (1, 2, 3)]
    return [r for r in cands if (r / "results_cf_base" / "summary.json").exists() and is_healthy(r)]  # finished + healthy


METHODS = ("semloc", "semloc_no_prior", "covgate")
# One-call LLM baselines: data/rankings/<prefix>_<family>_r<i>.json; Gemini's come from the full test-split runs
# (subset50 is part of the test split). A family without three complete repeats is skipped (GPT-6 luna has no
# FailLoc run: its quota ran out before the defence).
DIRECT = {"llm_tests": "direct_tests", "llm_coverage": "direct_cov"}
DIRECT_FAMILY = {"semloc_test_gemini": "test_gemini", "semloc_sub50_luna": "sub50_luna",
                 "semloc_sub50_claude55": "sub50_claude55", "semloc_sub50_gptoss": "sub50_gptoss",
                 "semloc_sub50_flashlite": "sub50_flashlite", "semloc_sub50_deepseek": "sub50_deepseek"}


def direct_files(method: str, prefix: str, progs: list[str]) -> list[Path]:
    """The three repeats of a one-call baseline for a family, or [] unless all three cover every program."""
    files = [RANK / f"{DIRECT[method]}_{DIRECT_FAMILY[prefix]}_r{i}.json" for i in (1, 2, 3)]
    if not all(f.exists() and set(progs) <= set(json.loads(f.read_text())) for f in files):
        return []
    return files


def file_ranks(f: Path, gt: dict, progs: list[str]) -> dict:
    preds = json.loads(f.read_text())
    return {p: next((k + 1.0 for k, ln in enumerate(preds.get(p, [])) if ln in gt[p]), None) for p in progs}


def run_ranks(run: Path, gt: dict, progs: list[str], method: str = "semloc", params: dict | None = None) -> dict:
    """semloc: SemLoc's scores as produced; semloc_no_prior: without the +1.2 on the LLM's guess;
    covgate: CovGate with every dev-chosen knob (flx.params); llm_guess: the LLM's fault_line alone."""
    opts = {"semloc": {"gate": False, "lam": 0.0, "no_prior": False},
            "semloc_no_prior": {"gate": False, "lam": 0.0, "no_prior": True}}.get(method, params)
    out = {}
    for p in progs:
        f = run / "scores" / f"{p}.json"
        if f.exists():
            sem = json.loads(f.read_text())
            if method == "llm_guess":
                fp = sem.get("fault_line_pred")
                out[p] = rank_of({fp: 1.0} if isinstance(fp, int) else {}, gt[p])
                continue
            attr = (semloc_attribute(run / "constraints" / f"{p}.json", program_source(run, p))
                    if opts.get("grounded_prior") else None)
            out[p] = rank_of(covgate_scores(sem, load_cov(COV / f"{p}.json"), **opts, attribute=attr), gt[p])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "rq3_families.csv")
    args = ap.parse_args()
    sub = json.loads((ROOT / "data" / "subset50.json").read_text())["programs"]
    rows = []
    for gname, gt in load_variants().items():
        if gname == "verified_strict":
            continue
        progs = [p for p in sub if p in gt]
        params = chosen_params(gname)
        for label, prefix, model in FAMILIES:
            runs = usable_runs(ROOT / "runs", prefix)
            for method in (*METHODS, *DIRECT):
                if method in DIRECT:
                    ms = [metrics(file_ranks(f, gt, progs), progs) for f in direct_files(method, prefix, progs)]
                else:
                    ms = [metrics(run_ranks(r, gt, progs, method, params), progs) for r in runs]
                if not ms:
                    continue
                row = {"gt": gname, "family": label, "model": model, "method": method, "n": len(progs),
                       "repeats": len(ms)}
                for k in ("acc1", "acc3", "acc5"):
                    vals = [m[k] for m in ms]
                    row[f"{k}_mean"] = round(mean(vals), 4)
                    row[f"{k}_sd"] = round(stdev(vals), 4) if len(vals) > 1 else 0.0
                rows.append(row)
                print(row)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
