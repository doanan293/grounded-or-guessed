# Related work — comparison table

All entries are in `Paper/references.bib` (BibTeX key in the first column), verified against
doi.org / arXiv on 2026-11-08.

| Key | Work | Year | Group | Signal | Granularity | Benchmark | Difference from our study |
|---|---|---|---|---|---|---|---|
| jones2002 | Tarantula — visualization of test information | 2002 | SBFL | coverage | statement | Siemens | classic coverage formula; baseline only |
| abreu2009 | Practical evaluation of SBFL (Ochiai) | 2009 | SBFL | coverage | block/statement | Siemens, SIR | Ochiai is the formula SemLoc reuses on violations |
| wong2014dstar | DStar | 2014 | SBFL | coverage | statement | SIR programs | stronger coverage formula; our second SBFL baseline |
| wong2016survey | Survey on software fault localization | 2016 | survey | all | — | — | taxonomy for our related-work chapter |
| desouza2016 | SBFL survey: techniques, advances, challenges | 2016 | survey | coverage | — | — | documents tie and omission-fault issues in SBFL evaluation |
| pearson2017 | Evaluating and improving fault localization | 2017 | evaluation | coverage, mutation | statement | Defects4J, artificial faults | real vs artificial faults; omission-fault and tie handling — basis for our evaluation audit |
| papadakis2015 | Metallaxis-FL | 2015 | MBFL | mutation | statement | Siemens | mutation instead of coverage; not evaluated |
| moon2014 | MUSE: ask the mutants | 2014 | MBFL | mutation | statement | SIR | mutation-based; not evaluated |
| zeller2002tse | Delta debugging: simplifying failure-inducing input | 2002 | reduction | input/program reduction | input | — | DD baseline in SemLoc's table |
| zeller2002chains | Cause-effect chains | 2002 | reduction | program state | state | — | causal view behind counterfactual verification |
| ernst2007daikon | Daikon likely invariants | 2007 | invariants | inferred invariants | program point | — | SemLoc's constraints are LLM-inferred invariants; Daikon infers them from traces |
| kang2024autofl | AutoFL — LLM explainable FL | 2023 | LLM FL | LLM + tool calls | method | Defects4J, BugsInPy | function level; SemLoc uses it as RQ3 backbone |
| qin2025agentfl | AgentFL — project-level LLM FL | 2024 | LLM FL | LLM agents | method | Defects4J | multi-agent, Java, function level |
| xu2025flexfl | FlexFL — open-source LLM FL | 2024 | LLM FL | LLM + SBFL hints | method | Defects4J, GHRB | combines SBFL output with LLMs — closest idea to CovGate, but at method level |
| yang2026semloc | SemLoc | 2026 | LLM FL | LLM constraints + execution | statement | SemFault-250, BugsInPy (7) | the method we reproduce and extend |
| yang2026effiholmes | EffiHolmes | 2026 | perf FL | differential profiling + LLM | file/function | RepoEffi-Bench (140) | performance faults; same "contrast two executions" idea |
| medeiros2026crash | Crash report mining + LLMs (industrial) | 2026 | LLM FL/APR | stack traces + rankings | file/method | 38 industrial Java crash bugs | industrial evidence that mined rankings help LLMs |
| just2014 | Defects4J | 2014 | benchmark | — | — | Java real faults | Java; we use Python benchmarks |
| widyasari2020 | BugsInPy | 2020 | benchmark | — | — | 493 Python real bugs | our real-bug source for RQ3(a) |
| lin2017quixbugs | QuixBugs | 2017 | benchmark | — | — | 40 programs (Python/Java) | optional extra benchmark |
| sallou2024 | Threats of using LLMs in SE | 2023 | LLM validity | — | — | — | contamination / reproducibility threats we address |
| ramos2024memorize | Are LLMs memorizing bug benchmarks? | 2024 | LLM validity | — | — | Defects4J, BugsInPy, … | evidence of benchmark memorization → our renamed variants (RQ3b) |
| xu2024contam | Benchmark data contamination survey | 2024 | LLM validity | — | — | — | mitigation strategies (rewriting/renaming) |

## Added 2026-12-08 (lecturer's evaluation; fields checked against arXiv, Crossref, ACL Anthology, NeurIPS proceedings)

| Key | Work | Year | Group | Signal | Granularity | Benchmark | Difference from our study |
|---|---|---|---|---|---|---|---|
| widyasari2024fusefl | FuseFL (SANER 2024) | 2024 | LLM FL | SBFL results + test outcomes + code description | statement | Refactory student programs | closest to FailLoc+Cov; compares input combinations, but on student code and without a guess/evidence split |
| yang2024llmao | LLMAO (ICSE 2024) | 2024 | LLM FL | code only (no tests), trained adapters | statement | Defects4J and others | test-free; our study is about what tests add |
| haroon2026localizability | Code changes vs. fault localizability (ICST 2026) | 2026 | LLM FL validity | semantic-preserving mutations | statement | 1,300+ Java/Python programs | same risk as our renaming study (RQ4b), at larger scale |
| xiao2026empirical | LLMs for FL: an empirical study (IJSEKE) | 2026 | LLM FL | code, bug reports, prompting styles | statement | Defects4J, HumanEval-Java | input-context study on Java; no execution-grounded method |
| shi2025farloc | FaR-Loc (arXiv) | 2025 | LLM FL | failing test + stack trace → retrieval over covered methods | method | Defects4J | method level, retrieval; preprint |
| zhang2024autocoderover | AutoCodeRover (ISSTA 2024) | 2024 | repo-level repair | AST search + SBFL | file/method | SWE-bench lite | repository-level; localization is a step of repair |
| chen2025locagent | LocAgent (ACL 2025) | 2025 | repo-level localization | code graph + agent search | file/function | SWE-bench based | repository-level; future work for us |
| aleithan2024swebenchplus | SWE-Bench+ (arXiv) | 2024 | benchmark validity | — | — | SWE-bench | solution leakage and weak tests inflate results |
| yu2025utboost | UTBoost (ACL 2025) | 2025 | benchmark validity | generated tests | — | SWE-bench Lite/Verified | weak tests accept wrong patches; same cause as our "tests suggest, not prove" |
| fu2017easy | Easy over Hard (ESEC/FSE 2017) | 2017 | methodology | — | — | — | simple baselines before expensive methods; basis of FailLoc as mandatory baseline |
| reuel2024betterbench | BetterBench (NeurIPS 2024 D&B) | 2024 | benchmark methodology | — | — | 24 AI benchmarks | benchmark quality practices; most lack significance testing |
| arcuri2011practical | Statistical tests for randomized algorithms in SE (ICSE 2011) | 2011 | methodology | — | — | — | guidance for repeats and tests |
| popper1959logic, mayo2018statistical, shadish2002experimental, acm2020badging | Philosophy of science and terminology | — | methodology | — | — | — | stance of the report's philosophy section |
