# Reference: tài liệu tham khảo

Toàn bộ tài liệu nhóm M9 đã thu thập, đọc và trích dẫn (nội dung 1 trong thông báo của giảng viên).
Danh mục đầy đủ dạng BibTeX nằm trong `../Paper/references.bib`; cột "Khóa" dưới đây là khóa BibTeX trong tệp đó.

- `papers/`: bản PDF của mọi tài liệu có bản mở trên arXiv, đặt tên theo dạng `<khóa>_<mã arXiv>.pdf`.
- [`novelty-matrix.md`](novelty-matrix.md): **bảng đối chiếu tính mới** (Matrix of Novelty): kế thừa gì, giải quyết hạn chế nào, đóng góp mới ở đâu.
- [`notes/search-log.md`](notes/search-log.md): **chiến lược tìm kiếm** có thể lặp lại: chuỗi truy vấn từng nguồn (arXiv, OpenAlex), ngày tìm,
  số kết quả, tiêu chí chọn/loại, sơ đồ lọc (`notes/search-flow.csv`, `notes/search-counts.csv`; chạy lại bằng `Code/scripts/lit_search.py`).
- [`notes/keywords.md`](notes/keywords.md): bộ từ khóa song ngữ.
- [`notes/related-work.md`](notes/related-work.md): **bảng tổng hợp, phân tích và so sánh** các công trình liên quan.
- [`notes/semloc-versions.md`](notes/semloc-versions.md): đối chiếu SemLoc v1 (bài báo nhóm kiểm toán), artifact `c1db564`, log công bố và SemLoc v2.
- `notes/`: ghi chú của nhóm. Gồm bộ từ khóa (`keywords.md`), tổng quan nghiên cứu liên quan (`related-work.md`), ghi chú
  từng bài được giao (`notes-semloc.md`, `notes-effiholmes.md`, `notes-crash-report-llm.md`), bằng chứng thực tiễn
  (`practice-evidence.md`), ghi chú benchmark và BugsInPy, bảng kiểm đánh giá (`evaluation-checklist.md`).

## Ba bài báo được giao (đề tài 02-KH)

| Khóa | Bài báo | Tệp |
|---|---|---|
| yang2026semloc | SemLoc: Structured Grounding of Free-Form LLM Reasoning for Fault Localization (2026) | `papers/yang2026semloc_2603.29109.pdf` |
| yang2026effiholmes | EffiHolmes: Differential Profiling-Guided Repository Level Time Inefficiency Fix Localization (2026) | `papers/yang2026effiholmes_2608.03558.pdf` |
| medeiros2026crash | Integrating Crash Report Mining and LLMs for Bug Localization and Repair: An Industrial Report (2026) | `papers/medeiros2026crash_2609.04483.pdf` |

## Các bài khác có bản PDF trong `papers/`

| Khóa | Bài báo | Năm |
|---|---|---|
| desouza2016 | Spectrum-based Software Fault Localization: A Survey of Techniques, Advances, and Challenges | 2016 |
| wu2023llmfl | Large Language Models in Fault Localisation | 2023 |
| kang2024autofl | A Quantitative and Qualitative Evaluation of LLM-Based Explainable Fault Localization | 2023 |
| qin2025agentfl | AgentFL: Scaling LLM-based Fault Localization to Project-Level Context | 2024 |
| xu2025flexfl | FlexFL: Flexible and Effective Fault Localization with Open-Source Large Language Models | 2024 |
| xia2024agentless | Agentless: Demystifying LLM-based Software Engineering Agents | 2024 |
| sallou2024 | Breaking the Silence: the Threats of Using LLMs in Software Engineering | 2023 |
| ramos2024memorize | Are Large Language Models Memorizing Bug Benchmarks? | 2024 |
| xu2024contam | Benchmark Data Contamination of Large Language Models: A Survey | 2024 |
| northcutt2021labels | Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks | 2021 |
| xiao2024devgpt | DevGPT: Studying Developer-ChatGPT Conversations | 2024 |

## Các tài liệu chỉ có bản của nhà xuất bản

Kho không phát hành lại bản PDF của các tài liệu này vì lý do bản quyền. Mỗi tài liệu có đường dẫn DOI tới bản gốc.

| Khóa | Tài liệu | Năm | DOI |
|---|---|---|---|
| jones2002 | Visualization of test information to assist fault localization (Tarantula) | 2002 | [10.1145/581396.581397](https://doi.org/10.1145/581396.581397) |
| abreu2009 | A practical evaluation of spectrum-based fault localization (Ochiai) | 2009 | [10.1016/j.jss.2009.06.035](https://doi.org/10.1016/j.jss.2009.06.035) |
| wong2014dstar | The DStar Method for Effective Software Fault Localization | 2014 | [10.1109/TR.2013.2285319](https://doi.org/10.1109/TR.2013.2285319) |
| wong2016survey | A Survey on Software Fault Localization | 2016 | [10.1109/TSE.2016.2521368](https://doi.org/10.1109/TSE.2016.2521368) |
| papadakis2015 | Metallaxis-FL: mutation-based fault localization | 2013 | [10.1002/stvr.1509](https://doi.org/10.1002/stvr.1509) |
| moon2014 | Ask the Mutants: Mutating Faulty Programs for Fault Localization | 2014 | [10.1109/ICST.2014.28](https://doi.org/10.1109/ICST.2014.28) |
| zeller2002tse | Simplifying and isolating failure-inducing input | 2002 | [10.1109/32.988498](https://doi.org/10.1109/32.988498) |
| zeller2002chains | Isolating cause-effect chains from computer programs | 2002 | [10.1145/605466.605468](https://doi.org/10.1145/605466.605468) |
| just2014 | Defects4J: a database of existing faults to enable controlled testing studies for Java programs | 2014 | [10.1145/2610384.2628055](https://doi.org/10.1145/2610384.2628055) |
| widyasari2020 | BugsInPy: a database of existing bugs in Python programs | 2020 | [10.1145/3368089.3417943](https://doi.org/10.1145/3368089.3417943) |
| lin2017quixbugs | QuixBugs: a multi-lingual program repair benchmark set | 2017 | [10.1145/3135932.3135941](https://doi.org/10.1145/3135932.3135941) |
| ernst2007daikon | The Daikon system for dynamic detection of likely invariants | 2007 | [10.1016/j.scico.2007.01.015](https://doi.org/10.1016/j.scico.2007.01.015) |
| pearson2017 | Evaluating and Improving Fault Localization | 2017 | [10.1109/ICSE.2017.62](https://doi.org/10.1109/ICSE.2017.62) |
| qi2015kali | An Analysis of Patch Plausibility and Correctness for Generate-and-Validate Patch Generation Systems | 2015 | [10.1145/2771783.2771791](https://doi.org/10.1145/2771783.2771791) |
| smith2015cure | Is the Cure Worse Than the Disease? Overfitting in Automated Program Repair | 2015 | [10.1145/2786805.2786825](https://doi.org/10.1145/2786805.2786825) |
| parnin2011 | Are Automated Debugging Techniques Actually Helping Programmers? | 2011 | [10.1145/2001420.2001445](https://doi.org/10.1145/2001420.2001445) |
| kochhar2016 | Practitioners' Expectations on Automated Fault Localization | 2016 | [10.1145/2931037.2931051](https://doi.org/10.1145/2931037.2931051) |
| beck2003tdd | Test-Driven Development: By Example (sách, Addison-Wesley) | 2003 | — |
| stackoverflow2025 | Stack Overflow 2025 Developer Survey | 2025 | [survey.stackoverflow.co/2025](https://survey.stackoverflow.co/2025/) |
| jetbrains2025 | JetBrains, The State of Developer Ecosystem 2025 | 2025 | [blog.jetbrains.com](https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/) |

## Các công trình bổ sung sau đánh giá lần 1 (07/12/2026)

Thông tin thư mục đã kiểm trên arXiv, Crossref, ACL Anthology và kỷ yếu NeurIPS ngày 08/12/2026. Bản PDF không lưu trong kho (tôn trọng quyền
sử dụng); mỗi mục có DOI hoặc đường dẫn kiểm chứng được.

| Khóa | Tài liệu | Năm | DOI / đường dẫn |
|---|---|---|---|
| widyasari2024fusefl | Demystifying Faulty Code: Step-by-Step Reasoning for Explainable Fault Localization (FuseFL, SANER) | 2024 | [10.1109/SANER60148.2024.00064](https://doi.org/10.1109/SANER60148.2024.00064) |
| yang2024llmao | Large Language Models for Test-Free Fault Localization (LLMAO, ICSE) | 2024 | [10.1145/3597503.3623342](https://doi.org/10.1145/3597503.3623342) |
| haroon2026localizability | Assessing the Impact of Code Changes on the Fault Localizability of LLMs (ICST) | 2026 | [10.1109/ICST69053.2026.00045](https://doi.org/10.1109/ICST69053.2026.00045) |
| xiao2026empirical | Large Language Models for Fault Localization: An Empirical Study (IJSEKE) | 2026 | [10.1142/S021819402650052X](https://doi.org/10.1142/S021819402650052X) |
| shi2025farloc | FaR-Loc: functionality-aware retrieval-augmented generation for LLM-based fault localization | 2025 | [arXiv:2509.20552](https://arxiv.org/abs/2509.20552) |
| zhang2024autocoderover | AutoCodeRover: Autonomous Program Improvement (ISSTA) | 2024 | [10.1145/3650212.3680384](https://doi.org/10.1145/3650212.3680384) |
| chen2025locagent | LocAgent: Graph-Guided LLM Agents for Code Localization (ACL) | 2025 | [10.18653/v1/2025.acl-long.426](https://doi.org/10.18653/v1/2025.acl-long.426) |
| aleithan2024swebenchplus | SWE-Bench+: Enhanced Coding Benchmark for LLMs | 2024 | [arXiv:2410.06992](https://arxiv.org/abs/2410.06992) |
| yu2025utboost | UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench (ACL) | 2025 | [10.18653/v1/2025.acl-long.189](https://doi.org/10.18653/v1/2025.acl-long.189) |
| fu2017easy | Easy over Hard: A Case Study on Deep Learning (ESEC/FSE) | 2017 | [10.1145/3106237.3106256](https://doi.org/10.1145/3106237.3106256) |
| reuel2024betterbench | BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices (NeurIPS D&B) | 2024 | [arXiv:2411.12990](https://arxiv.org/abs/2411.12990) |
| arcuri2011practical | A Practical Guide for Using Statistical Tests to Assess Randomized Algorithms in SE (ICSE) | 2011 | [10.1145/1985793.1985795](https://doi.org/10.1145/1985793.1985795) |
| popper1959logic | The Logic of Scientific Discovery (sách, Hutchinson) | 1959 | — |
| mayo2018statistical | Statistical Inference as Severe Testing (sách, Cambridge University Press) | 2018 | [10.1017/9781107286184](https://doi.org/10.1017/9781107286184) |
| shadish2002experimental | Experimental and Quasi-Experimental Designs for Generalized Causal Inference (sách, Houghton Mifflin) | 2002 | — |
| acm2020badging | ACM Artifact Review and Badging, phiên bản hiện hành | 2020 | [acm.org](https://www.acm.org/publications/policies/artifact-review-and-badging-current) |
