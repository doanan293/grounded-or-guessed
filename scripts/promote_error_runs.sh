#!/usr/bin/env bash
# Make the error-message reruns (2026-11-26) the FailLoc results the analysis scripts read.
#   bash scripts/promote_error_runs.sh
# 1. moves the names-only rankings they replace to data/rankings/names_only/ (kept, never deleted);
# 2. copies the reruns from runs/ to data/rankings/ under the same names (FailLoc on test/BugsInPy comes from the
#    2x2 runs direct_err_{test,bip}_gemini_r*); pav_* rankings are written later by scripts/pav_eval.py.
# Refuses to run unless every rerun is complete (3 repeats, every program).
set -eu
cd "$(dirname "$0")/.."
R=data/rankings
A=$R/names_only
PREFIXES="direct_tests_test_gemini direct_tests_bip_gemini direct_tests_dev_gemini direct_tests_renamed_gemini
direct_cov_test_gemini direct_cov_bip_gemini direct_cov_renamed_gemini
direct_tests_sub50_claude55 direct_tests_sub50_flashlite direct_tests_sub50_gptoss direct_tests_sub50_luna
direct_cov_sub50_claude55 direct_cov_sub50_flashlite direct_cov_sub50_gptoss direct_cov_sub50_luna pav_test_gemini"

src() {  # rerun file for <prefix> <repeat>
  case $1 in
    direct_tests_test_gemini) echo runs/direct_err_test_gemini_r$2.json ;;
    direct_tests_bip_gemini)  echo runs/direct_err_bip_gemini_r$2.json ;;
    *) echo runs/$1_r$2.json ;;
  esac
}

PYTHONPATH=src .venv/bin/python - $PREFIXES <<'EOF'
import json, sys
from pathlib import Path
want = {"test": 200, "bip": 31, "dev": 50, "renamed": 199, "sub50": 50}
bad = []
for pre in sys.argv[1:]:
    if pre.startswith("pav_"):
        continue
    n = want[pre.split("_")[2]]  # direct_<kind>_<split>_<model>
    for r in (1, 2, 3):
        name = {"direct_tests_test_gemini": "direct_err_test_gemini", "direct_tests_bip_gemini": "direct_err_bip_gemini"}.get(pre, pre)
        f = Path(f"runs/{name}_r{r}.json")
        got = len(json.loads(f.read_text())) if f.exists() else 0
        if got < n:
            bad.append(f"{f}: {got}/{n}")
if bad:
    sys.exit("incomplete reruns:\n  " + "\n  ".join(bad))
EOF

mkdir -p $A
for pre in $PREFIXES; do
  for f in $R/${pre}_r[0-9].json; do [ -f "$f" ] && mv "$f" $A/; done
  [[ $pre == pav_* ]] && continue
  for r in 1 2 3; do cp "$(src $pre $r)" $R/${pre}_r$r.json; done
done
echo "names-only rankings archived in $A; reruns promoted to $R"
