#!/usr/bin/env bash
# DeepSeek V4.1 Flash FailLoc repeats 2 and 3 on subset50, from whichever source answers: freemodel.in first
# (key in .env), else the free oneaiapikey tier through the local proxy (100 requests/day, refills 00:00 UTC =
# 07:00 Vietnam). Answers not served by a deepseek model are refused. Same run ids, so programs already done are
# kept. Retries every 5 min; gives up after 96 h.
#   setsid nohup bash scripts/deepseek_any_source.sh > runs/deepseek_any_source.log 2>&1 < /dev/null &
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src FLX_REQUIRE_SERVED=deepseek FLX_LLM_MAX_RETRIES=2
PROXY_URL=$FLX_LLM_BASE_URL PROXY_KEY=$FLX_LLM_API_KEY
deadline=$(( $(date +%s) + 96 * 3600 ))

run() {  # <repeat> <base url> <key> <model> <workers>
  FLX_LLM_BASE_URL=$2 FLX_LLM_API_KEY=$3 .venv/bin/python scripts/run_direct_cov.py --programs subset50 \
    --model "$4" --workers "$5" --no-coverage --run-id direct_tests_sub50_deepseek_r$1
}

for r in 2 3; do
  until run $r "$SANDBASE_BASE_URL" "$SANDBASE_API_KEY" "$SANDBASE_DEEPSEEK_MODEL" 3 \
        || run $r "$FREEMODEL_BASE_URL" "$FREEMODEL_API_KEY" "$FREEMODEL_DEEPSEEK_MODEL" 2 \
        || run $r "$PROXY_URL" "$PROXY_KEY" deepseek-v4.1-flash 1; do
    [ "$(date +%s)" -gt $deadline ] && { echo "$(date '+%F %T') deadline reached"; exit 1; }
    echo "$(date '+%F %T') r$r incomplete on both sources; retrying in 5 min"; sleep 300
  done
  echo "$(date '+%F %T') r$r DONE"
done
echo "ALL DEEPSEEK FAILLOC DONE"
