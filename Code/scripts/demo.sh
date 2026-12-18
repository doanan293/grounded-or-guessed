#!/usr/bin/env bash
# Defense demo: rebuild one main result from source data, no LLM call, under a minute.
#   1. score FailLoc's published rankings -> Acc@1 on three label sets (paper's main table)
#   2. check Proposition 1 / Corollary 1 on random scores and on the reported decomposition
#   3. replay FailLoc on five test programs from the answer cache (needs the Zenodo run archive) and compare
# Run from Code/:  scripts/demo.sh        (step 3 is skipped when the cache is absent)
set -euo pipefail
cd "$(dirname "$0")/.."
PY=.venv/bin/python
echo "== 1. Score FailLoc's rankings (test split, repeat 1) =="
.venv/bin/flx-score data/rankings/direct_tests_test_gemini_r1.json
echo
echo "== 2. Proposition 1 and Corollary 1 =="
$PY -m pytest -q tests/test_prior_dominance.py
echo
echo "== 3. Offline replay of FailLoc on five programs =="
RUN=direct_err_test_gemini_r1
OUT=runs/$RUN.json
if [ ! -d runs/llm_cache ] && [ ! -d runs/cache ] && [ ! -e "$OUT" ]; then
  echo "skipped: unpack the run archive from Zenodo first (Code/INSTALL.md, section 4)"; exit 0
fi
TMP=$(mktemp -d)
trap '[ -e "$TMP/$RUN.json" ] && mv "$TMP/$RUN.json" "$OUT"; rm -rf "$TMP"' EXIT
[ -e "$OUT" ] && mv "$OUT" "$TMP/$RUN.json"
$PY -c "import json;json.dump(json.load(open('data/split.json'))['test'][:5],open('$TMP/p5.json','w'))"
FLX_LLM_OFFLINE=1 $PY scripts/run_direct_cov.py --programs "$TMP/p5.json" --model gemini-3.8-flash-high \
  --run-id $RUN --no-coverage
$PY - "$OUT" <<'P'
import json, sys
got = json.load(open(sys.argv[1]))
ref = json.load(open("data/rankings/direct_tests_test_gemini_r1.json"))
same = sum(got[p] == ref[p] for p in got)
print(f"replayed rankings equal the published ones: {same}/{len(got)}")
sys.exit(0 if same == len(got) else 1)
P
rm -f "$OUT"
