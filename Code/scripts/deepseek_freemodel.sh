#!/usr/bin/env bash
# DeepSeek V4.1 Flash FailLoc repeats 2 and 3 on subset50 through freemodel.in (key from .env, never printed).
# Only FailLoc (~100 calls) until the real credit use has been checked. Retries every 10 min while overloaded;
# rerunning a run id resumes it. Gives up after 48 h.
#   setsid nohup bash scripts/deepseek_freemodel.sh > runs/deepseek_freemodel.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src FLX_LLM_BASE_URL="$FREEMODEL_BASE_URL" FLX_LLM_API_KEY="$FREEMODEL_API_KEY" \
       FLX_REQUIRE_SERVED=deepseek FLX_LLM_MAX_RETRIES=3
deadline=$(( $(date +%s) + 48 * 3600 ))
for r in 2 3; do
  until .venv/bin/python scripts/run_direct_cov.py --programs subset50 --model "$FREEMODEL_DEEPSEEK_MODEL" \
          --workers 2 --no-coverage --run-id direct_tests_sub50_deepseek_r$r; do
    [ "$(date +%s)" -gt $deadline ] && { echo "$(date '+%F %T') deadline reached"; exit 1; }
    echo "$(date '+%F %T') r$r incomplete; retrying in 10 min"; sleep 600
  done
  echo "$(date '+%F %T') r$r DONE"
done
echo "ALL DEEPSEEK FAILLOC DONE"
