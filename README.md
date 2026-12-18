# Grounded or Guessed

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24969419.svg)](https://doi.org/10.5281/zenodo.24969419)

**Replication package for _"Grounded or Guessed: A Reproducibility Study of LLM-Based Semantic Fault Localization"_** (Hanoi University of Science and Technology, course IT5440, 2026).

When tests fail, developers increasingly hand the failure to an LLM and ask where the bug is. Research tools propose far more elaborate pipelines that claim to ground the model's reasoning in execution. We test that claim on SemLoc (Yang et al., arXiv:2603.29109) and compare it with the everyday practice:

- **Reproduction and transparency (RQ1).** We recompute every published configuration from the authors' logs, score it the authors' way and a fair way, ablate details found only in the code, and trace why a re-execution does not match the logs.
- **Label validity (RQ2).** We check the benchmark's labels by execution, then by an LLM pre-review, a team review and a blind round, and release two label sets.
- **Grounded or guessed (RQ3).** A per-program Shapley decomposition splits SemLoc's accuracy into the LLM's guess and the execution evidence.
- **Simple baseline and signals (RQ4).** One prompt with the failing tests vs. the pipeline, what each costs, and which signal matters (failing tests, test names, error messages, per-line coverage).
- **Tests as arbiter, and robustness (RQ5).** Propose-and-verify with test-passing patches, voting, CovGate, static analysis; real bugs (BugsInPy), identifier-renamed programs, six model families.

## Course deliverables (IT5440, group M9)

Topic 02-KH. Team: Doãn Văn An (lead), Hoàng Trung Kiên, Đỗ Xuân Tráng, Mai Văn Tùng, Tạ Công Nam, Nguyễn Hoàng Hải,
Nguyễn Đức Tùng. Supervisor: Assoc. Prof. Huỳnh Quyết Thắng.

| Deliverable | Official version | Source |
|---|---|---|
| Paper (English, TMLR style) | [Paper/paper.pdf](Paper/paper.pdf) | [Paper/paper-en/](Paper/paper-en/) |
| Report (Vietnamese) | [Report/bao-cao.pdf](Report/bao-cao.pdf) | [Report/](Report/) (`main.tex`, `chapters/`) |
| Code, installation, reproduction | [Code/INSTALL.md](Code/INSTALL.md), [Code/REPRODUCE.md](Code/REPRODUCE.md) | [Code/](Code/) |
| Evidence (claim → table → data → script → status) | [Evidence/CLAIMS.md](Evidence/CLAIMS.md), [Evidence/README.md](Evidence/README.md) | [Evidence/claims.csv](Evidence/claims.csv) |
| References, search strategy, novelty matrix | [Reference/README.md](Reference/README.md), [Reference/novelty-matrix.md](Reference/novelty-matrix.md) | [Paper/references.bib](Paper/references.bib) |
| Defence slides | [Presentation/slide-bao-ve.pdf](Presentation/slide-bao-ve.pdf) | [Presentation/slide-bao-ve.pptx](Presentation/slide-bao-ve.pptx), progress talks in [Presentation/](Presentation/) |
| Research blueprint | [Research/BLUEPRINT.md](Research/BLUEPRINT.md) | |
| Response to reviews | [REVIEW_RESPONSE.md](REVIEW_RESPONSE.md) | |
| Contributions | [CONTRIBUTIONS.md](CONTRIBUTIONS.md) | |
| AI usage, LLM calls and cost | [AI_USAGE.md](AI_USAGE.md) | |
| Replication package (runs, LLM log and cache) | [doi:10.5281/zenodo.24969419](https://doi.org/10.5281/zenodo.24969419) | |

## Findings

Acc@k (%) on SemFault-250's test split, 3 repeats, Gemini 3.8 Flash at provider-default reasoning, average-rank ties (scores equal within 1e-9 tie) and a fixed denominator, on the execution-repaired labels (190 test programs) unless noted. Δ are percentage points with 95% template-cluster bootstrap CIs. FailLoc is one prompt with the source, the failing tests' names and each failing test's first error line. Every number is a macro in `Paper/generated/numbers.tex`.

| Finding | Evidence |
|---|---|
| All 13 published configurations reproduce exactly from the released logs. SemLoc's top-1 is the LLM's own guess by construction: a +1.2 bonus, listed in the paper's ablation table ("fault-line prior") but not described in its method, always ranks the guess first (SemLoc Acc@1 53.9 = the guess's; spectrum alone 21.9). The counterfactual step never changes a ranking yet costs 42% of the LLM calls | `Code/data/rq1_audit.csv`, `Code/data/rq_decomposition.csv` |
| 112 of 250 original labels move under review (56 on blank lines); SemLoc's Acc@3 lead over LLM direct (60.3 vs 43.0 on original labels) vanishes on the LLM-suggested reviewed labels (90.0 vs 90.8) | `Code/data/label_audit.csv`, `Code/data/semfault_reviewed_gt.json` |
| FailLoc beats SemLoc at Acc@1 on all three label sets: +7.3 (original), +10.3 [+5.6, +15.9] (repaired), +12.8 (reviewed); Acc@3 +14.9 [+9.5, +20.7] (repaired); 2.0k vs 14.0k tokens per program | `Code/data/rq2_ours.csv`, `Code/data/llm_cost.csv` |
| By label status (exploratory): FailLoc's Acc@1 lead over SemLoc is +24.3 [+14.6, +34.5] on the 59 labels confirmed by execution and +0.4 [−6.6, +7.6] on the 89 labels execution could not check (heterogeneity across statuses p_Holm 0.009, 44 tests, 9999 permutations each). Scored on the reviewed labels, the same 89 programs give +9.0 [+2.1, +17.0] and the heterogeneity disappears (p_Holm 1.000). No difference in FailLoc's lead between program groups (length, template family, number of failing tests) survives Holm; the guess bonus weighs more on short programs | `Code/data/strata.csv`, `Code/data/strata_heterogeneity.csv` |
| Failing tests carry the signal (Acc@3 +26.0 over LLM direct); per-line coverage does not (Acc@3 +1.9 [−0.6, +4.8], Acc@1 −3.7 [−6.8, −1.1]). Hiding the failing tests' names costs little on SemFault-250 when the error line is kept; on BugsInPy the error line carries the signal | `Code/data/ablation_coverage.csv`, `Code/data/failloc_inputs.csv` |
| Nothing more elaborate closes the gap: CovGate (an Ochiai tie-breaker) gives SemLoc +3.7 Acc@3; propose-and-verify and voting do not improve FailLoc; ruff and pyrefly almost never flag the faulty line | `Code/data/pav_test.csv`, `Code/data/vote_test.csv`, `Code/data/static_tools.csv` |
| On 31 real youtube-dl bugs FailLoc reaches Acc@1 69.9 / Acc@3 88.2 vs SemLoc's 46.2 / 53.8 (Acc@3 Δ +34.4, CI lower bound +18.3) | `Code/data/rq3_bugsinpy.csv` |
| Renaming identifiers cuts the constraint-based ranking (spectrum-only Acc@3 71.1 → 56.3) but not the guess or FailLoc | `Code/data/rq3_renamed.csv` |
| Across six models on a 50-program subset (48 with repaired labels), removing the bonus drops SemLoc's Acc@1 by 21–35 points on every model (cluster-bootstrap CI excludes 0 on all six); FailLoc beats SemLoc at Acc@1 on four models (CI excludes 0) and ties it on GPT-6 luna and DeepSeek V4.1 Flash | `Code/data/rq3_families.csv`, `Code/data/rq3_families_ci.csv` |
| The released BugsInPy runner ranks the LLM's guess instead of the fixed lines, and leaves stale bytecode after its counterfactual patch | `Code/src/flx/bip_score.py`, `Code/src/flx/bip_run.py` |

Contributions, scientific stance and threats to validity: `Paper/analysis/contributions.md`.

`Code/scripts/regenerate_all.sh` rebuilds every table and figure from the runs; `Code/data/runs.csv` lists every run and its health.

## Layout

The repository follows the course's folder layout:

```
Reference/          the papers we collected and cite: PDFs of every open-access one (papers/), notes and keywords (notes/)
Code/               everything that runs; run commands from this folder
  src/flx/          our code: LLM gateway, coverage matrices, SBFL, CovGate, ranking, statistics, BugsInPy probe
  scripts/          experiment drivers (run_semloc.sh, run_matrix.sh, rq1_audit.py, covgate_eval.py, …)
  tests/            pytest suite (TDD; run with .venv/bin/pytest)
  data/             derived data: labels, dev/test split, coverage matrices, result tables
  third_party/semloc/  SemLoc artifact @ c1db564 (Apache-2.0), with one patch routing LLM calls through our gateway
Paper/              the paper (paper.pdf, TMLR-style LaTeX in paper-en/), generated tables, figures and number macros
                    (shared with the report), references.bib, analysis notes (analysis/: contributions, failure analysis)
Report/             the report (bao-cao.pdf) and its XeLaTeX source
Evidence/           claims table: each claim with its table, data, script and verification status
Research/           research blueprint for continuing the work
Presentation/       the slides of the four progress talks and the defence (pptx + pdf); build scripts in build/
docs/               course material (requirement/)
```

## Reproducing

Full instructions, four reproduction levels and a result-to-script map: **[Code/REPRODUCE.md](Code/REPRODUCE.md)**. Run outputs, the LLM call log and the replayable LLM response cache are archived on Zenodo, [doi:10.5281/zenodo.24969419](https://doi.org/10.5281/zenodo.24969419) (built by `Code/scripts/export_artifact.py`). With that archive unpacked in `Code/`, `Code/scripts/regenerate_all.sh` rebuilds every CSV, table and number macro byte-identically, offline; `docker build -f Code/Dockerfile -t grounded-or-guessed .` runs the same check in Docker.

### Quick start

Requirements: Linux, Python ≥ 3.10, [uv](https://github.com/astral-sh/uv), Docker (optional offline check), TeX Live (report/paper).

```bash
cd Code
uv venv && uv pip install -e ".[dev]" -e third_party/semloc
.venv/bin/pytest -q                                   # unit tests

# Offline (no LLM): RQ1 audit and CovGate on the published SemLoc logs
.venv/bin/python scripts/rq1_audit.py
.venv/bin/python scripts/covgate_eval.py

# LLM runs: set the provider's base URL and API key in .env (from .env.example), then e.g.
scripts/run_matrix.sh <new config name> <model id> test 3
```

Each repeat is one run id and one working directory; `python -m flx.run_health` must report a healthy run before its numbers are used. LLM calls are cached and logged per run id.

## Citing

See `CITATION.cff`.

## Credits and licences

- Project code and documents (`Code/` except `Code/third_party/`, `Paper/`, `Presentation/build/`, `Reference/notes/`, `docs/`): MIT, see `LICENSE`.
- `Reference/papers/`: arXiv preprints, copyright of their authors; kept for study and citation in this course.
- `Code/third_party/semloc/`: SemLoc by Zhaorui Yang, Haichao Zhu, Qian Zhang, Rajiv Gupta, Ashish Kundu — Apache-2.0 (`Code/third_party/semloc/LICENSE.txt`), including the SemFault-250 benchmark and published results. We thank the authors for releasing their complete artifact; this study would not be possible otherwise.
- Slides use a Slidesgo template (credits slide kept).
