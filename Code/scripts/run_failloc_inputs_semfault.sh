#!/usr/bin/env bash
# FailLoc 2x2 on the SemFault test split: +Err, -Name, -Name+Err; 3 runs each (Gemini, no coverage).
set -u
cd /home/andv/personal/HUST/principle-technique-program-analysis/.claude/worktrees/failloc-err
set -a; . ./.env; set +a
export PYTHONPATH=src
M=gemini-3.8-flash-high
for r in 1 2 3; do
  for v in "err:--errors" "anon:--anon-tests --no-errors" "anonerr:--errors --anon-tests"; do
    name=${v%%:*}; flags=${v#*:}
    # resumable: rerun the same id until every program has an answer (max 3 tries)
    for try in 1 2 3; do
      .venv/bin/python scripts/run_direct_cov.py --programs test --model $M --no-coverage $flags \
        --run-id direct_${name}_test_gemini_r$r && break
    done
  done
done
echo ALL DONE
