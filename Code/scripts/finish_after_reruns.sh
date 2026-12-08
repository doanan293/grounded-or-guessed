#!/usr/bin/env bash
# Wait for the last reruns (Gemini pav_test x3, DeepSeek lane), then put their results in place and rebuild every
# derived table and figure. Does NOT edit report/paper/slides and does NOT commit or merge.
#   bash scripts/finish_after_reruns.sh > runs/finish_after_reruns.log 2>&1
# Stops with a message at the first problem; every step is repeatable.
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
MAIN_RUNS=/home/andv/personal/HUST/principle-technique-program-analysis/Code/runs
say() { echo "$(date '+%F %T') $*"; }

pav_complete() {
  PYTHONPATH=src $PY - <<'EOF'
import json, sys
from pathlib import Path
for r in (1, 2, 3):
    f = Path(f"runs/pav_test_gemini_r{r}.json")
    if not f.exists() or len(json.loads(f.read_text())) < 200:
        sys.exit(1)
EOF
}
deepseek_done() {
  grep -q "LANE deepseek DONE" runs/lane_deepseek.log 2>/dev/null && ! grep -q "GAVE UP" runs/lane_deepseek.log \
    && [ -f runs/semloc_sub50_deepseek_r3/results_cf_base/summary.json ]
}
still_running() { pgrep -f "[p]av_test_parallel.sh" >/dev/null || pgrep -f "[r]erun_failloc_errors.sh deepseek" >/dev/null; }

say "waiting for pav_test (3x200) and the DeepSeek lane"
until pav_complete && deepseek_done; do
  if ! still_running && ! { pav_complete && deepseek_done; }; then
    say "STOP: nothing is running any more but the reruns are incomplete (see runs/pav_test_r*.log, runs/lane_deepseek.log)"
    exit 1
  fi
  sleep 300
done
say "reruns complete"

# the worktree's runs/ lacks the main checkout's SemLoc runs, BugsInPy checkouts and the older half of the LLM log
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
" > runs/llm_log.merged.jsonl && mv runs/llm_log.merged.jsonl runs/llm_log.jsonl
  say "LLM log merged: $(wc -l < runs/llm_log.jsonl) lines (worktree part kept in runs/llm_log.worktree.jsonl)"
fi

say "promote the error-message reruns (old names-only rankings go to data/rankings/names_only/)"
if [ -d data/rankings/names_only ] && ls data/rankings/names_only/*.json >/dev/null 2>&1; then
  say "already promoted; skipping"
else
  bash scripts/promote_error_runs.sh || { say "STOP: promote_error_runs.sh refused (incomplete reruns?)"; exit 1; }
fi

say "regenerate every table and figure (runs scripts/regenerate_all.sh)"
bash scripts/regenerate_all.sh > runs/regenerate_all.log 2>&1 || { say "STOP: regenerate_all.sh failed; tail of runs/regenerate_all.log:"; tail -15 runs/regenerate_all.log; exit 1; }

say "old (names only) vs new (error messages), Acc@1 / Acc@3, repaired and original ground truth"
PYTHONPATH=src $PY runs/compare_old_new.py direct_tests_test_gemini direct_tests_dev_gemini direct_tests_renamed_gemini \
  direct_cov_test_gemini direct_cov_renamed_gemini direct_tests_sub50_claude55 direct_tests_sub50_flashlite \
  direct_tests_sub50_gptoss direct_tests_sub50_luna pav_test_gemini 2>&1 | tee runs/finish_summary.txt
say "ALL DONE: results promoted, tables and figures rebuilt (uncommitted, worktree only)"
