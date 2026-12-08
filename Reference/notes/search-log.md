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

arXiv counts come from the arXiv API (`export.arxiv.org/api/query`, field `abs:` = abstract), run on **2026-12-08**.
ACM DL, IEEE Xplore and Google Scholar were searched with the same strings; their result counts were not recorded at the
time of the earlier searches (8–18/11/2026), so they are not reported here.

| # | Query (arXiv API syntax) | Hits on 2026-12-08 |
|---|---|---|
| Q1 | `abs:"fault localization"` | 359 |
| Q2 | `abs:"fault localization" AND (abs:"large language model" OR abs:LLM OR abs:LLMs)` | 122 |
| Q3 | `abs:"bug localization" AND (abs:"large language model" OR abs:LLM OR abs:LLMs)` | 34 |
| Q4 | `abs:"fault localization" AND (abs:benchmark OR abs:"label" OR abs:reproducibility OR abs:reproduction)` | 112 |
| Q5 | `abs:"fault localization" AND abs:semantic` | 46 |
| Q6 | `abs:"plausible patch" OR abs:"patch overfitting" OR abs:"test overfitting"` | 54 |

Generic form for the other libraries: `("fault localization" OR "bug localization") AND ("large language model" OR LLM)`;
`"fault localization" AND (benchmark OR "label error" OR reproducib*)`.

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
seeds (3) ──► backward search ──┐
keyword/forward search (Q1–Q6, 3 libraries) ──► title/abstract screening ──► full text ──► cited: 50 works
reviewer-named additions (16) ──┘
```
