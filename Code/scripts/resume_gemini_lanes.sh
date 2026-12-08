#!/usr/bin/env bash
# Finish the Gemini lanes of rerun_failloc_errors.sh under the Antigravity quota: wait until Gemini answers,
# run two lanes at a time, and repeat any lane that gave up (quota hit mid-run) until every lane finishes clean.
#   bash scripts/resume_gemini_lanes.sh            (logs: runs/lane_<lane>.log, runs/resume_gemini.log)
set -u
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src WORKERS=${WORKERS:-3}
PAIRS=("dev_pav cov" "semfault_renamed pav_test")
deadline=$(( $(date +%s) + 72 * 3600 ))

gemini_up() {
  FLX_LLM_CACHE=0 FLX_LLM_MAX_RETRIES=0 FLX_LLM_LOG=runs/ping_log.jsonl .venv/bin/python -c \
    "from flx.llm_gateway import chat; chat('gemini-3.8-flash-high', 'Reply OK', 'ping', temperature=0)" \
    >/dev/null 2>&1
}
clean() { grep -q "LANE $1 DONE" "runs/lane_$1.log" 2>/dev/null && ! grep -q "GAVE UP" "runs/lane_$1.log"; }

for pair in "${PAIRS[@]}"; do
  while :; do
    todo=(); for l in $pair; do clean $l || todo+=("$l"); done
    [ ${#todo[@]} -eq 0 ] && break
    [ "$(date +%s)" -gt $deadline ] && { echo "$(date) deadline reached"; exit 1; }
    until gemini_up; do echo "$(date '+%F %T') Gemini quota cooling down, waiting"; sleep 600; done
    echo "$(date '+%F %T') running: ${todo[*]}"
    for l in "${todo[@]}"; do bash scripts/rerun_failloc_errors.sh $l > runs/lane_$l.log 2>&1 & done
    wait
  done
  echo "$(date '+%F %T') done: $pair"
done
echo "ALL GEMINI LANES DONE"
