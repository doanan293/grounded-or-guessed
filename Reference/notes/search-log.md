# Literature search log

How the related work was found, so the search can be repeated. Every work cited is in `Paper/references.bib`;
`related-work.md` compares them.

## Sources and method

1. **Seed:** the three papers assigned for chapter 10 (SemLoc arXiv 2603.29109v1, EffiHolmes, the industrial
   crash-report study).
2. **Backward search:** the reference lists of the three seeds; kept the methods SemLoc compares with or builds on
   (SBFL, mutation, delta debugging, Daikon, AutoFL, AgentFL, FlexFL), the benchmarks (Defects4J, BugsInPy, QuixBugs).
3. **Forward and keyword search** on arXiv, ACM DL, IEEE Xplore and Google Scholar with the queries below.
4. **Reviewer-driven additions (8/12/2026):** the works the lecturer's evaluation named (FuseFL, LLMAO, ICST 2026
   localizability study, the 2026 empirical study, FaR-Loc, AutoCodeRover, LocAgent, SWE-Bench+, UTBoost,
   Easy over Hard, BetterBench, Arcuri and Briand) and the philosophy-of-science sources (Popper, Mayo, Shadish et al.,
   ACM badging). Bibliographic fields were checked against arXiv, Crossref, the ACL Anthology and the NeurIPS proceedings.

## Queries and result counts

Counted by `Code/scripts/lit_search.py` on **2026-12-08** (raw counts: `search-counts.csv`; flow: `search-flow.csv`).
arXiv: `export.arxiv.org/api/query`, abstract field. OpenAlex: `title_and_abstract.search`; OpenAlex indexes ACM,
IEEE and Springer venues as well as arXiv, so it stands in for counts on ACM DL and IEEE Xplore. DBLP (bot check) and
Semantic Scholar (rate limit without a key) refuse scripted queries and are not counted; Google Scholar has no API.

| # | Query | arXiv | OpenAlex |
|---|---|---|---|
| Q1 | `"fault localization"` | 359 | 6032 |
| Q2 | `"fault localization" AND ("large language model" OR LLM OR LLMs)` | 122 | 327 |
| Q3 | `"bug localization" AND ("large language model" OR LLM OR LLMs)` | 34 | 100 |
| Q4 | `"fault localization" AND (benchmark OR label OR reproducibility OR reproduction)` | 112 | 798 |
| Q5 | `"fault localization" AND semantic` | 46 | 213 |
| Q6 | `"plausible patch" OR "patch overfitting" OR "test overfitting"` | 54 | 144 |

## Inclusion and exclusion

- **Include:** fault or bug localization (statement, method or file level) with LLMs or with the classic families
  SemLoc compares against; benchmarks of real faults with triggering tests; work on evaluation validity (scoring,
  ties, label errors, contamination, weak tests, plausible patches); developer-practice evidence for the baseline.
- **Exclude:** localization without executable tests or code (e.g. log anomaly detection, hardware faults); defect
  *prediction* without localization; papers with no evaluation; duplicates and earlier preprints of a published version
  (the published version is cited).
- Screening was by title and abstract, then full text for the kept works.

## Flow

```
Q2 ∪ Q3 records: arXiv 156 + OpenAlex 427 = 583
  └─ de-duplicated (arXiv id, DOI, title) ──► 402 works
       └─ title/abstract screening, then full text ──► 12 of them cited
seeds (3) + backward search + Q1, Q4–Q6 (classic methods, evaluation validity) + reviewer-named additions
                                               ──► the other 38 cited works          total cited: 50
```

The 12 LLM-query works in the bibliography: haroon2026localizability, kang2024autofl, medeiros2026crash,
qin2025agentfl, shi2025farloc, widyasari2024fusefl, xiao2026empirical, xu2025flexfl, yang2024llmao, yang2026effiholmes,
yang2026semloc, zhang2024autocoderover. Wu et al. (2023) titles "localisation" and was found through SemLoc's references.
