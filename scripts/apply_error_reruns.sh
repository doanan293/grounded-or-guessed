#!/usr/bin/env bash
# Put the finished error-message reruns in place and rebuild tables/figures, with no LLM calls (2/12/2026).
# Propose-and-verify is NOT rerun (Antigravity access was disabled): its dev (r1-3) and test (r4-6) runs and
# rankings stay the names-only ones; the partial new PAV runs are moved to runs/pav_partial_errors/.
set -eu
cd "$(dirname "$0")/.."
MAIN_RUNS=/home/andv/personal/HUST/principle-technique-program-analysis/Code/runs
PY=.venv/bin/python

mkdir -p runs/pav_partial_errors
for f in runs/pav_*; do
  if [ -f "$f" ] && [ ! -L "$f" ] && [ "${f%.sh}" = "$f" ]; then mv "$f" runs/pav_partial_errors/; fi
done
ln -sfn "$MAIN_RUNS/bip" runs/bip
for e in "$MAIN_RUNS"/*; do
  n=$(basename "$e")
  case $n in llm_log.jsonl|llm_cache) continue ;; esac
  [ -e "runs/$n" ] || ln -s "$e" "runs/$n"
done
if [ ! -f runs/llm_log.worktree.jsonl ]; then
  cp runs/llm_log.jsonl runs/llm_log.worktree.jsonl
  cat "$MAIN_RUNS/llm_log.jsonl" runs/llm_log.worktree.jsonl | $PY -c "
import sys, json
seen = set(); rows = []
for l in sys.stdin:
    r = json.loads(l); k = l
    if k not in seen:
        seen.add(k); rows.append((r['ts'], l))
sys.stdout.writelines(l for _, l in sorted(rows, key=lambda x: x[0]))
" > runs/llm_log.merged.jsonl
  mv runs/llm_log.merged.jsonl runs/llm_log.jsonl
fi
if ! ls data/rankings/names_only/*.json >/dev/null 2>&1; then bash scripts/promote_error_runs.sh; fi
bash scripts/regenerate_all.sh
