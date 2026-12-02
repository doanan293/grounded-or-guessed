#!/usr/bin/env bash
# Start the three rerun jobs detached from the terminal / Claude Code session (setsid + nohup), so closing the
# session does not stop them. Each job resumes where it stopped, so this is safe to run again.
#   bash scripts/launch_detached.sh        stop with: pkill -f pav_test_parallel; pkill -f rerun_failloc_errors; pkill -f finish_after_reruns
cd "$(dirname "$0")/.."
start() {  # <name> <log> <command...>
  local name=$1 log=$2; shift 2
  if pgrep -f "[${name:0:1}]${name:1}" >/dev/null; then echo "$name already running"; return; fi
  setsid nohup "$@" > "$log" 2>&1 < /dev/null &
  echo "started $name"
}
start pav_test_parallel.sh runs/pav_test_parallel.log bash scripts/pav_test_parallel.sh
start "rerun_failloc_errors.sh deepseek" runs/lane_deepseek.log bash scripts/rerun_failloc_errors.sh deepseek
start finish_after_reruns.sh runs/finish_after_reruns.log bash scripts/finish_after_reruns.sh
