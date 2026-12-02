#!/usr/bin/env bash
# DeepSeek SemLoc repeats in parallel (SandBase free tier, 30 req/min), each retried until healthy.
# scripts/heal_semloc.sh clears counterfactual errors between passes.
#   setsid nohup bash scripts/deepseek_semloc_par.sh 2 3 > runs/deepseek_semloc_par.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src FLX_REQUIRE_SERVED=deepseek FLX_LLM_MAX_RETRIES=2 \
       FLX_LLM_BASE_URL="$SANDBASE_BASE_URL" FLX_LLM_API_KEY="$SANDBASE_API_KEY" WORKERS=2
M=$SANDBASE_DEEPSEEK_MODEL
deadline=$(( $(date +%s) + 48 * 3600 ))
for r in "$@"; do
  ( until bash scripts/run_matrix.sh semloc_sub50_deepseek "$M" subset50 $r $r; do
      [ "$(date +%s)" -gt $deadline ] && exit 1
      echo "$(date '+%F %T') r$r incomplete, retry in 5 min"; sleep 300
    done; echo "$(date '+%F %T') r$r DONE" ) &
done
wait
