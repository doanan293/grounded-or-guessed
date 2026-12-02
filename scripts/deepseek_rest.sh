#!/usr/bin/env bash
# DeepSeek V4.1 Flash, rest of the set on subset50 through SandBase's free model: FailLoc with per-line coverage x3,
# then SemLoc x3 (same configs as the other models in scripts/rerun_failloc_errors.sh). Waits for the FailLoc script.
# Answers not served by a deepseek model are refused. Rerun to resume; retries every 5 min, gives up after 96 h.
#   setsid nohup bash scripts/deepseek_rest.sh > runs/deepseek_rest.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src FLX_REQUIRE_SERVED=deepseek FLX_LLM_MAX_RETRIES=2 \
       FLX_LLM_BASE_URL="$SANDBASE_BASE_URL" FLX_LLM_API_KEY="$SANDBASE_API_KEY" WORKERS=3
M=$SANDBASE_DEEPSEEK_MODEL
deadline=$(( $(date +%s) + 96 * 3600 ))
while pgrep -f "[d]eepseek_any_source.sh" >/dev/null; do sleep 60; done
again() { until "$@"; do
  [ "$(date +%s)" -gt $deadline ] && { echo "$(date '+%F %T') deadline: $*"; exit 1; }
  echo "$(date '+%F %T') incomplete, retry in 5 min: $*"; sleep 300; done; }
for r in 1 2 3; do
  again .venv/bin/python scripts/run_direct_cov.py --programs subset50 --model "$M" --workers 3 --run-id direct_cov_sub50_deepseek_r$r
  echo "$(date '+%F %T') cov r$r DONE"
done
for r in 1 2 3; do
  again bash scripts/run_matrix.sh semloc_sub50_deepseek "$M" subset50 $r $r
  echo "$(date '+%F %T') semloc r$r DONE"
done
echo "ALL DEEPSEEK DONE"
