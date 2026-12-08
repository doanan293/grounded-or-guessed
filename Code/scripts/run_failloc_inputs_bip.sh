#!/usr/bin/env bash
# FailLoc 2x2 on BugsInPy (31 bugs): names only, +Err, -Name, -Name+Err; 3 runs each (Gemini, no coverage).
set -u
cd /home/andv/personal/HUST/principle-technique-program-analysis/.claude/worktrees/failloc-err
set -a; . ./.env; set +a
export PYTHONPATH=src
M=gemini-3.8-flash-high
for r in 1 2 3; do
  for v in "names:--no-errors" "err:--errors" "anon:--anon-tests --no-errors" "anonerr:--errors --anon-tests"; do
    name=${v%%:*}; flags=${v#*:}
    for try in 1 2 3; do
      .venv/bin/python scripts/run_direct_cov_bip.py --model $M --no-coverage $flags \
        --run-id direct_${name}_bip_gemini_r$r && break
    done
  done
done
echo ALL DONE
