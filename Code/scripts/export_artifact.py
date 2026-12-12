"""Package the run outputs, LLM call log and LLM response cache for the GitHub release attached to the final submission.

    python scripts/export_artifact.py --out dist/
Writes dist/grounded-or-guessed-runs-<YYYYMMDD>.tar.gz with, for every healthy run listed in data/runs.csv:
  runs/<semloc run>/{scores,refined_base_cf,constraints,results_cf_base}/, runs/bip_semloc/<run>/,
  runs/<single-prompt run>.json, runs/pav_*_gemini_r<k>.json, the whole runs/llm_log.jsonl, runs/llm_cache/<key>.json
  (keys of the kept runs' successful calls), and MANIFEST.json (sha256 per file). With the cache in place and FLX_LLM_OFFLINE=1,
  every LLM call of these runs replays without network access. Refuses to write the archive if any file matches
  flx.secrets_scan.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
import tarfile
import time
from pathlib import Path

from flx.secrets_scan import scan

ROOT = Path(__file__).resolve().parents[1]
SEMLOC_PARTS = ("scores", "refined_base_cf", "constraints", "results_cf_base")


def collect() -> dict[str, bytes]:
    """Archive path → bytes."""
    with open(ROOT / "data" / "runs.csv") as f:
        runs = [r for r in csv.DictReader(f) if r["healthy"] == "True" and r["finished"] == "True"]
    ids = {r["run_id"] for r in runs}
    files: dict[str, bytes] = {}
    for r in runs:
        rid = r["run_id"]
        if r["kind"] == "semloc":
            for part in SEMLOC_PARTS:
                for p in sorted((ROOT / "runs" / rid / part).rglob("*")):
                    if p.is_file():
                        files[str(p.relative_to(ROOT))] = p.read_bytes()
        elif r["kind"] == "semloc_bugsinpy":
            for p in sorted((ROOT / "runs" / "bip_semloc" / rid).rglob("*")):
                if p.is_file() and not p.is_symlink():
                    files[str(p.relative_to(ROOT))] = p.read_bytes()
        else:
            p = ROOT / "runs" / f"{rid}.json"
            if p.exists():
                files[str(p.relative_to(ROOT))] = p.read_bytes()
    # SemLoc re-executed with the authors' published constraints (scripts/rq1_rerun_gap.py --build; no LLM call)
    for part in ("scores", "violations"):
        for p in sorted((ROOT / "runs" / "replay_pubconstraints_dev" / part).rglob("*")):
            if p.is_file():
                files[str(p.relative_to(ROOT))] = p.read_bytes()
    # FailLoc+Verify outputs are read by scripts/pav_eval.py but are not listed in data/runs.csv
    for p in sorted((ROOT / "runs").glob("pav_*_gemini_r[0-9].json")):
        files[str(p.relative_to(ROOT))] = p.read_bytes()
        ids.add(p.stem)
    # the whole call log (token counts, cache keys, errors; no prompt text): data/llm_cost.csv and data/llm_spend.csv
    # count every call, including pilots and label checks; the cache holds the answers of the runs kept above
    raw = (ROOT / "runs" / "llm_log.jsonl").read_text()
    keys = set()
    lines = []
    for line in raw.splitlines():
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            lines.append(line)
            continue
        # keep only the exception class of a provider error: the message carries provider-side text, and every
        # reader of the log (llm_spend.py, run_health.py) tests only whether the call failed
        if isinstance(rec.get("error"), str) and re.match(r"^\w+(Error|Exception):", rec["error"]):
            rec["error"] = rec["error"].split(":")[0]
            line = json.dumps(rec)
        lines.append(line)
        if rec.get("run_id") in ids and not rec.get("error"):
            keys.add(rec["key"])
    files["runs/llm_log.jsonl"] = ("\n".join(lines) + "\n").encode()
    for k in sorted(keys):
        c = ROOT / "runs" / "llm_cache" / f"{k}.json"
        if c.exists():
            files[f"runs/llm_cache/{k}.json"] = c.read_bytes()
    return files


def scrub(data: bytes) -> bytes:
    """Replace the run machine's home directory in raw test output (pytest echoes $PATH and checkout paths)."""
    repo = str(ROOT.parent).encode()
    home = str(Path.home()).encode()
    return data.replace(repo, b"<repo>").replace(home, b"/home/user")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "dist")
    args = ap.parse_args()
    files = {path: scrub(data) for path, data in collect().items()}
    leaks = {path: hits for path, data in files.items() if (hits := scan(data.decode("utf-8", "replace")))}
    if leaks:
        for path, hits in list(leaks.items())[:20]:
            print(f"SECRET? {path}: {hits}", file=sys.stderr)
        sys.exit(f"refusing to export: {len(leaks)} file(s) match secret patterns")
    manifest = {p: hashlib.sha256(d).hexdigest() for p, d in sorted(files.items())}
    files["MANIFEST.json"] = json.dumps(manifest, indent=1).encode()
    args.out.mkdir(parents=True, exist_ok=True)
    out = args.out / f"grounded-or-guessed-runs-{time.strftime('%Y%m%d')}.tar.gz"
    with tarfile.open(out, "w:gz") as tar:
        for path, data in sorted(files.items()):
            info = tarfile.TarInfo(path)
            info.size, info.mtime, info.mode = len(data), 0, 0o644
            tar.addfile(info, io.BytesIO(data))
    print(f"{out}: {len(files)} files, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
