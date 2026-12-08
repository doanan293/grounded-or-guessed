#!/usr/bin/env bash
# Rerun every experiment built on FailLoc with the error messages in the prompt (2026-11-26).
#   bash scripts/rerun_failloc_errors.sh <lane>     lanes: dev_pav pav_test cov semfault_renamed claude55 flashlite gptoss luna deepseek
# Writes runs/<run_id>.json under the run ids the analysis scripts read (direct_tests_*, direct_cov_*, pav_*);
# the names-only results they replace are archived in data/rankings/names_only/. Resumable: rerun a lane to finish it.
set -u
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
export PYTHONPATH=src
G=gemini-3.8-flash-high
W=${WORKERS:-3}

retry() {  # a run exits 1 while any program failed; rerunning the same id resumes it
  for _ in 1 2 3 4; do "$@" && return 0; done
  echo "GAVE UP: $*" >&2
}

semfault() {  # <model> <programs> <tag> [bench]   FailLoc and FailLoc with per-line coverage, 3 repeats
  local model=$1 progs=$2 tag=$3 bench=${4:-}
  for r in 1 2 3; do
    retry .venv/bin/python scripts/run_direct_cov.py --programs "$progs" --model "$model" --workers $W \
      ${bench:+--bench "$bench"} --no-coverage --run-id direct_tests_${tag}_r$r
    retry .venv/bin/python scripts/run_direct_cov.py --programs "$progs" --model "$model" --workers $W \
      ${bench:+--bench "$bench"} --run-id direct_cov_${tag}_r$r
  done
}

case $1 in
  dev_pav)  # FailLoc on dev, then propose-and-verify stage 2 on it (knobs are selected on dev)
    for r in 1 2 3; do
      retry .venv/bin/python scripts/run_direct_cov.py --programs dev --model $G --workers $W --no-coverage \
        --run-id direct_tests_dev_gemini_r$r
    done
    for r in 1 2 3; do
      retry .venv/bin/python scripts/run_pav.py --programs dev --stage1 runs/direct_tests_dev_gemini_r$r.json \
        --model $G --run-id pav_dev_gemini_r$r --k 3 --attempts 2 --workers $W
    done ;;
  pav_test)  # stage 1 = the FailLoc test runs with error messages (run ids direct_err_test_gemini_r*)
    for r in 1 2 3; do
      retry .venv/bin/python scripts/run_pav.py --programs test --stage1 runs/direct_err_test_gemini_r$r.json \
        --model $G --run-id pav_test_gemini_r$r --k 3 --attempts 2 --workers $W
    done ;;
  cov)  # FailLoc with per-line coverage on the test split and on BugsInPy (FailLoc itself is direct_err_*)
    for r in 1 2 3; do
      retry .venv/bin/python scripts/run_direct_cov.py --programs test --model $G --workers $W \
        --run-id direct_cov_test_gemini_r$r
      retry .venv/bin/python scripts/run_direct_cov_bip.py --model $G --workers $W --run-id direct_cov_bip_gemini_r$r
    done ;;
  semfault_renamed) semfault $G data/semfault_renamed/test_programs.json renamed_gemini data/semfault_renamed ;;
  claude55)  semfault claude-sonnet-5-5 subset50 sub50_claude55 ;;
  flashlite) semfault gemini-3.5-flash-lite subset50 sub50_flashlite ;;
  gptoss)    semfault gpt-oss-120b-medium subset50 sub50_gptoss ;;
  luna)      semfault gpt-6-luna subset50 sub50_luna ;;
  deepseek)  # DeepSeek V4.1 Flash (oneaiapikey free tier via the proxy alias, added 2/12/2026): SemLoc too.
    # The free lane takes one request at a time (429 otherwise) and the router may answer with another model:
    # one worker, and FLX_REQUIRE_SERVED makes the gateway refuse any answer not served by a deepseek model.
    export FLX_REQUIRE_SERVED=deepseek WORKERS=1; W=1
    semfault deepseek-v4.1-flash subset50 sub50_deepseek
    bash scripts/run_matrix.sh semloc_sub50_deepseek deepseek-v4.1-flash subset50 3 ;;
  luna_api)  # the same model on the OpenAI API (OPENAI_KEY in .env), when the Codex quota is spent; the API
             # accepts only the default temperature, which is what the Codex proxy used anyway
    FLX_LLM_BASE_URL=https://api.openai.com/v1 FLX_LLM_API_KEY=$OPENAI_KEY FLX_OMIT_TEMPERATURE=1 \
      semfault gpt-6-luna subset50 sub50_luna ;;
  *) echo "unknown lane $1" >&2; exit 2 ;;
esac
echo "LANE $1 DONE"
