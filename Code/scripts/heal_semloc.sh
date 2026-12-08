#!/usr/bin/env bash
# SemLoc skips programs whose output exists, so a counterfactual file written with status "Error" (LLM 503/429)
# is never retried. Delete those files between the retries of deepseek_rest.sh so the next pass recalls them.
cd "$(dirname "$0")/.."
export PYTHONPATH=src
while true; do
  for wd in runs/semloc_sub50_deepseek_r*; do
    [ -d "$wd" ] || continue
    for p in $(.venv/bin/python -c "
import sys; from pathlib import Path
from flx.run_health import cf_error_programs
print(*cf_error_programs(Path('$wd')))"); do rm -f "$wd/refined_base_cf/$p.json"; done
  done
  sleep 240
done
