"""RQ1b: why re-executing SemLoc with the paper's model (Claude Sonnet 4.6, T = 0.8) on the dev split does not match
the authors' log. Three sources on the same dev programs and original labels:
  published   the authors' released log (scores as released)
  replay      the authors' released constraints, re-instrumented and re-executed on the released benchmark (no LLM call)
  rerun       our full re-execution (new LLM call), runs/semloc_dev_claude46_r1
published → replay isolates the change in execution (the benchmark's programs/tests); replay → rerun isolates the new
LLM sample. Also counts tests that fail in the authors' log but pass on the released benchmark.

    python scripts/rq1_rerun_gap.py --build      # once: builds and executes runs/replay_pubconstraints_dev (steps 1,4,5,6)
    python scripts/rq1_rerun_gap.py --out data/rq1_rerun_gap.csv
"""
import argparse
import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

from flx._semloc import SEMLOC_ROOT
from flx.gt import load_variants
from flx.ranking import metrics
from flx.workdir import make_workdir
from rq3_families import run_ranks

ROOT = Path(__file__).resolve().parents[1]
PUB = SEMLOC_ROOT / "results" / "RQ1" / "semloc_claude_T0.8"
RERUN = ROOT / "runs" / "semloc_dev_claude46_r1"
REPLAY = ROOT / "runs" / "replay_pubconstraints_dev"
COV = ROOT / "data" / "coverage" / "semfault"


def programs() -> list[str]:
    return sorted(p.stem for p in (RERUN / "scores").glob("*.json"))


def build() -> None:
    dev = json.loads((ROOT / "data" / "split.json").read_text())["dev"]
    shutil.rmtree(REPLAY, ignore_errors=True)
    make_workdir(SEMLOC_ROOT / "benchmark", dev, REPLAY)
    (REPLAY / "constraints").mkdir()
    for p in dev:
        shutil.copy(PUB / "constraints" / f"{p}.json", REPLAY / "constraints" / f"{p}.json")
    env = {**os.environ, "PATH": f"{ROOT / '.venv' / 'bin'}:{os.environ['PATH']}"}
    subprocess.run([str(ROOT / ".venv" / "bin" / "python"), "src/run_eval.py", "--working-dir", str(REPLAY),
                    "--model", "claude-sonnet-4-6", "--temperature", "0.8", "--workers", "4", "--steps", "1,4,5,6"],
                   cwd=SEMLOC_ROOT, env=env, check=True)


def extra_failures(progs: list[str]) -> list[tuple[str, str, str]]:
    """(program, test, kind) for tests failing in the authors' log that pass on the released benchmark."""
    out = []
    for p in progs:
        ours = {t["id"].split("::")[-1]: t["passed"] for t in json.loads((COV / f"{p}.json").read_text())["tests"]}
        for line in open(PUB / "violations" / f"{p}.jsonl"):
            r = json.loads(line)
            name = r["nodeid"].split("::")[-1]
            if r["outcome"] != "passed" and ours.get(name) is True:
                lr = r["longrepr"] or ""
                kind = "did_not_raise" if "DID NOT RAISE" in lr else "assertion" if "assert" in lr else "error"
                out.append((p, name, kind))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "rq1_rerun_gap.csv")
    args = ap.parse_args()
    if args.build:
        build()
    progs = programs()
    dev = json.loads((ROOT / "data" / "split.json").read_text())["dev"]  # denominator: the whole dev split
    gt = load_variants()["original"]
    extra = extra_failures(progs)
    rows = []
    for source, run in (("published", PUB), ("replay", REPLAY), ("rerun", RERUN)):
        failing = sum(json.loads((run / "scores" / f"{p}.json").read_text())["n_failing"] for p in progs)
        for method in ("semloc", "semloc_no_prior"):
            m = metrics(run_ranks(run, gt, dev, method), dev)
            rows.append({"source": source, "method": method, "n": len(dev), "failing_tests": failing,
                         **{k: round(m[k], 4) for k in ("acc1", "acc3", "acc5")}})
    for kind in ("all", "did_not_raise", "assertion", "error"):
        sel = extra if kind == "all" else [e for e in extra if e[2] == kind]
        rows.append({"source": "extra_failures", "method": kind, "n": len({e[0] for e in sel}), "failing_tests": len(sel),
                     "acc1": "", "acc3": "", "acc5": ""})
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
