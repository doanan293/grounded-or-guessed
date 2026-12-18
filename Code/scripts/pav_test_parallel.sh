#!/usr/bin/env bash
# The pav_test lane of rerun_failloc_errors.sh with its 3 repeats run side by side instead of one after another.
# Each repeat waits while the Gemini rate limit is cooling down and resumes its run id until every program is done.
#   bash scripts/pav_test_parallel.sh          (logs: runs/pav_test_r<r>.log)
set -u
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src
# From 30/11/2026 the model id gemini-3.8-flash-high is no longer offered; the same Gemini 3.8 Flash is listed as
# gemini-3.8-flash-tiered (provider-default thinking, as before). Repeats started earlier used the -high id.
G=${G:-gemini-3.8-flash-tiered}
W=${WORKERS:-4}
deadline=$(( $(date +%s) + 72 * 3600 ))

gemini_up() {
  FLX_LLM_CACHE=0 FLX_LLM_MAX_RETRIES=0 FLX_LLM_LOG=runs/ping_log.jsonl .venv/bin/python -c \
    "from flx.llm_gateway import chat; chat('$G', 'Reply OK', 'ping', temperature=0)" >/dev/null 2>&1
}

repeat() {  # <r>: a run exits 0 only when all 200 programs succeeded; rerunning the same id resumes it
  local r=$1
  until .venv/bin/python scripts/run_pav.py --programs test --stage1 runs/direct_err_test_gemini_r$r.json \
          --model $G --run-id pav_test_gemini_r$r --k 3 --attempts 2 --workers $W; do
    [ "$(date +%s)" -gt $deadline ] && { echo "$(date '+%F %T') r$r: deadline reached"; return 1; }
    until gemini_up; do echo "$(date '+%F %T') r$r: Gemini quota cooling down, waiting"; sleep 600; done
  done
  echo "$(date '+%F %T') r$r: DONE"
}

for r in 1 2 3; do repeat $r > runs/pav_test_r$r.log 2>&1 & done
wait
echo "ALL PAV_TEST REPEATS DONE"
