# Đánh giá tiểu luận nhóm M9 – Grounded or Guessed (đề tài 02-KH)

Tệp gồm hai phần. **Phần A** do nhóm viết: những gì nhóm đã sửa theo đánh giá lần 1. **Phần B** là đánh giá lần 1 của thầy (07/12/2026), chuyển từ `DanhGia_NhomM9_GroundedOrGuessed.docx` và giữ nguyên văn.

# Phần A. Nhóm đã sửa theo đánh giá lần 1 (cập nhật 18/12/2026)

## A1. Việc đã làm theo từng tiêu chí

Sau đánh giá ngày 07/12, nhóm đã làm theo các đề xuất của thầy (commit `fbc2cca`, `2d43268`, `ae1fdc2` và bản cập nhật ngày 08/12). Bảng sau tóm tắt việc đã làm theo từng
tiêu chí và điểm nhóm tự dự kiến.

| # | Tiêu chí | Điểm 07/12 | Đã làm theo đề xuất | Dự kiến hiện tại (18/12) |
|---|---|---|---|---|
| 1 | Tài liệu, từ khóa | 7,5 | Sửa cách trích Bảng 4 của SemLoc (prior được liệt kê trong ablation, độ lớn và việc không bị vượt qua thì không được mô tả) và nêu mâu thuẫn worst-case tie-breaking; nhật ký tìm kiếm chạy lại bằng script (`Code/scripts/lit_search.py`) trên hai nguồn arXiv và OpenAlex, có chuỗi truy vấn, ngày, số kết quả từng nguồn, sơ đồ lọc 583 bản ghi → 402 bài sau bỏ trùng → 12 bài được trích, và ghi rõ bài nào đến từ tìm ngược; thêm FuseFL, LLMAO, 2504.04372, 2510.20521, FaR-Loc, AutoCodeRover, LocAgent, SWE-Bench+, UTBoost, Fu và Menzies, BetterBench, Arcuri và Briand; một tệp `.bib` chung (báo cáo và bài báo cùng 50 tài liệu); bảng so sánh các công trình LLM-FL theo đơn vị, tín hiệu, việc tách đóng góp, số lần lặp thí nghiệm và cách kiểm nhãn | 9,5 (thêm bảng đối chiếu 7 công trình gần nhất vào bài báo; đối chiếu SemLoc v1 và v2) |
| 2 | RQ, cách làm, thử nghiệm | 8,5 | Sửa lỗi phá hòa số thực (dung sai 10⁻⁹, có test đơn vị), sinh lại mọi bảng; sửa C4 thành "ở Acc@1", thống nhất README với `numbers.tex`; chuyển sang 5 RQ theo đề xuất; khoảng tin cậy bootstrap theo cụm cho so sánh các họ mô hình; giải thích vì sao chạy lại SemLoc không khớp nhật ký (chạy lại bằng chính ràng buộc của tác giả, không gọi LLM: khoảng 14 trong 24 điểm Acc@3 chênh lệch có ngay với ràng buộc gốc; nhật ký công bố có 44 test fail mà mã phát hành cho pass); ablation ẩn tên test cho FailLoc; mốc không dùng LLM so khớp chữ giữa tên test và dòng mã (Acc@1 0%, Acc@3 5,8% so với 64,2% và 90,9% của FailLoc), cho thấy tên test không "lộ" dòng lỗi theo nghĩa đen; đoạn đường truy cập mô hình (mã mô hình, ngày, đường gọi); bỏ đường dẫn tuyệt đối; bảng chi phí gọi LLM | 9,5 (thêm phát biểu bài toán hình thức; phân tích theo tầng và phân tích độ nhạy theo khuôn mẫu) |
| 3 | Đóng góp, triết lý | 8,5 | Mục triết lý khoa học viết lại khoảng một trang, gọi tên lập trường và chỉ chỗ thể hiện trong thiết kế; 6 đóng góp C1–C6, tách C2 (bộ nhãn) khỏi C1; bỏ chữ "undocumented", nay viết "not described in its method", thêm đoạn "What SemLoc gets right"; phân rã Shapley đóng gói thành hàm dùng lại được | 9,5 (bộ nhãn và gói tái hiện có DOI, trích dẫn được; Mệnh đề 3.1 và Hệ quả 3.1 có chứng minh) |
| 4 | Mức công bố | 8,0 | Bản thảo v2 với số đã sửa; CRediT, khai báo dùng AI, Data availability, `.zenodo.json`, `CITATION.cff`; gói tái hiện kiểm tra từ bản sạch (mọi bảng sinh lại giống từng byte); lệnh chấm `flx-score`; `make arxiv` tạo gói nộp arXiv (đã thử biên dịch độc lập từ gói: 13 trang, không lỗi tham chiếu); thư gửi tác giả SemLoc đã soạn; **mã, dữ liệu và kết quả chạy đã lưu trên Zenodo, DOI [10.5281/zenodo.24969419](https://doi.org/10.5281/zenodo.24969419)** (08/12/2026; bản 1.2 ngày 09/12 có Docker chạy được) | 9,5 (dữ liệu đã có DOI; một bản chính khuôn TMLR kèm bản ẩn danh; chưa đăng arXiv vì chờ thống nhất với thầy) |
| | **Trung bình** | **≈ 8,1** | | **9,5** |

Dự kiến hiện tại: (9,5 + 9,5 + 9,5 + 9,5) / 4 = 9,5. Việc làm thêm sau ngày 14/12 nằm ở mục A5.

## A2. Cập nhật sau ngày 09/12

Sau bản ngày 09/12, nhóm tiếp tục sửa (không gọi thêm LLM):

- Chi phí LLM tính lại theo giá API công khai, kiểm trên trang chính thức của từng hãng ngày 12/12/2026 (gpt-oss-120b không có giá chính thức nên lấy khoảng giá trên OpenRouter); tổng khoảng 225–226 USD, chưa tính các lượt Claude Fable 5.1 rà soát nhãn.
- Bỏ mọi chỗ nêu nơi gọi mô hình trong báo cáo và bài báo, chỉ giữ tên mô hình.
- Thêm kết quả trên tập con nhãn đã kiểm chứng bằng bản sửa nhỏ (101 chương trình của tập test) và hiệu chỉnh Holm cho 8 so sánh chính FailLoc–SemLoc (`Code/scripts/holm_main.py`).
- Thu hẹp các khẳng định vượt bằng chứng ("none of the four additions we tried", "on the reviewed labels", "a baseline we recommend"); ghi rõ người duyệt nhãn đều là tác giả và đa số phân tích dùng một mô hình chính.
- Ghi nhóm đánh giá SemLoc bản 1 (31/03/2026); bản 2 (27/10/2026) dùng bộ dữ liệu khác.
- Độ đo dung sai chuyển sang phụ lục bài báo; rút gọn caption và câu lặp trong báo cáo.

## A3. Docker và gói tái hiện trên Zenodo

nhận xét "Docker offline" trong đánh giá bên dưới vẫn đúng với bản hiện tại.
Khi kiểm lại, nhóm thấy `Code/Dockerfile` bản lúc nộp không chạy được (ảnh chỉ có `Code/`, thiếu các tệp
mã đọc và ghi bên ngoài nó), nên đã làm lại: ảnh build từ thư mục gốc (`docker build -f Code/Dockerfile .`), chứa
`Code/`, `Paper/generated`, `Paper/analysis` và tệp bảng kiểm tra, ghim đúng phiên bản thư viện (`requirements-lock.txt`),
không gọi LLM (trả lời lấy từ bộ đệm). Trong ảnh, 225 kiểm thử chạy qua, và với gói kết quả tải từ Zenodo,
`scripts/verify_regen.sh` sinh lại 508 tệp CSV, JSON, bảng và macro số liệu trùng từng byte. Chạy bằng `uv venv` trên máy
cho cùng kết quả. Trên Zenodo, gói code bản 1.0 thiếu bản SemLoc kèm theo, bản 1.1 bổ sung; bản 1.2 (09/12/2026) có Dockerfile mới, `requirements-lock.txt` và `scripts/verify_regen.sh`. Bản 1.3 (12/12/2026) là bản DOI chung trỏ tới hiện nay: mã sinh từ commit mới nhất, nhật ký lượt gọi chỉ giữ tên lớp lỗi.

## A4. Thực nghiệm chưa chạy vì nhóm đã hết kinh phí

ablation ẩn tên test cho SemLoc (FailLoc đã làm), thêm 2–3 dự án
BugsInPy, chạy lại trên SemLoc v2 và bộ SemBugs, định vị cấp dự án. Quy theo giá API công khai, toàn bộ thực nghiệm đã chạy
tương đương khoảng 225–226 USD cho 21.096 lượt gọi LLM (báo cáo Bảng 3.3); riêng phần SemLoc ẩn tên test ước khoảng 26 USD.
Các hạn chế này được nêu trong mục Hạn chế của báo cáo (kèm lý do chi phí), trang Hướng phát triển của slide bảo vệ, và Threats to validity của bài báo.
Nhóm đã dùng hết kinh phí tự túc cho thực nghiệm: các lượt gọi mô hình đã chạy tương đương khoảng 225 USD theo giá API công khai (21 096 lượt gọi, xem `AI_USAGE.md`), và mỗi thực nghiệm thêm phải chạy lại mọi phương pháp ba lần. Phương pháp, mã và dữ liệu đã sẵn sàng. Nếu muốn tiếp tục các thực nghiệm này, nhóm kính mong thầy hỗ trợ xin trường cấp kinh phí.

## A5. Cập nhật ngày 16–18/12 (theo thông báo cuối kỳ, không gọi thêm LLM)

- **Mô hình toán và tính đúng.** Mệnh đề 3.1: vì điểm phổ không quá 1 và điểm thưởng là 1,2, dòng LLM đoán luôn đứng hạng 1 bất kể kiểm thử; kèm đặc trưng hóa Acc@k. Hệ quả 3.1: ở Acc@1, phần Shapley của phổ bằng đúng một nửa độ chính xác phổ tự đạt (2 × 7,0 = 14,0%; 2 × 11,0 ≈ 21,9%). Cả hai có chứng minh trong báo cáo và phụ lục bài báo, và có test (`Code/tests/test_prior_dominance.py`).
- **Phát biểu bài toán hình thức** ở Chương 1 của báo cáo.
- **Phân tích theo trạng thái nhãn và nhóm chương trình**, có kiểm định hoán vị và Holm (`Code/data/strata.csv`). Thêm phân tích độ nhạy: bỏ 21 chương trình test chung cụm khuôn mẫu với dev, FailLoc vẫn dẫn SemLoc ở Acc@1 +7,6 / +11,1 / +13,4 điểm (nhãn gốc / đã sửa / đã rà soát), khoảng tin cậy đều trên 0.
- **Đối chiếu SemLoc v1 và v2** (`Reference/notes/semloc-versions.md`, phụ lục báo cáo và bài báo).
- **Bài báo:** một bản chính khuôn TMLR (12 trang phần chính), bản ẩn danh dựng từ cùng nguồn, thêm bảng đối chiếu với 7 công trình gần nhất.
- **Kho theo cấu trúc thầy yêu cầu:** `Report/`, `Paper/`, `Code/` (INSTALL, REPRODUCE, SHA-256), `Evidence/`, `Research/`, `REVIEW_RESPONSE.md`, `CONTRIBUTIONS.md`, `AI_USAGE.md`.
- **Kiểm chứng:** 296 test qua; `verify_regen.sh` sinh lại 514 tệp giống từng byte; 0 số gõ tay; 19 khẳng định trong `Evidence/` đều khớp.
- **Chuẩn bị bảo vệ:** `Presentation/chuan-bi-bao-ve.md`.

# Phần B. Đánh giá lần 1 của thầy (07/12/2026, nguyên văn)

Nhóm ghi nhận toàn bộ nhận xét dưới đây; việc sửa theo từng điểm nằm ở Phần A.

Ngày đánh giá: 07/12/2026

## Tổng quan và bảng điểm

**Đề tài:** 02-KH – Chương 10 (phát hiện lỗi và định vị lỗi), hướng nghiên cứu khoa học. Tên bài: *Bằng chứng hay phỏng đoán: tái hiện và đánh giá việc định vị lỗi ngữ nghĩa trong mã nguồn bằng mô hình ngôn ngữ lớn* (bản tiếng Anh: *Grounded or Guessed: A Reproducibility Study of LLM-Based Semantic Fault Localization*). Nhóm M9, 7 học viên: Doãn Văn An (nhóm trưởng), Tạ Công Nam, Nguyễn Hoàng Hải, Đỗ Xuân Tráng, Hoàng Trung Kiên, Mai Văn Tùng, Nguyễn Đức Tùng. Chấm theo bộ 4 tiêu chí hướng nghiên cứu (KH); đề tài không có và không yêu cầu phần triển khai tại công ty Z, nên không trừ điểm vì thiếu phần đó.

**Nguồn đánh giá:** toàn bộ zip `grounded-or-guessed-main` (8.605 tệp, khoảng 102 MB khi giải nén): báo cáo tiểu luận PDF 45 trang (`Paper/bao-cao.pdf`, LaTeX trong `Paper/vi/`), bài báo tiếng Anh khuôn IEEE 11 trang (`Paper/paper.pdf`, 34 tài liệu tham khảo), thư mục phân tích (`contributions.md`, `failure-analysis.md`, `self-review.md`, `outline.md`), mã nguồn `Code/src/flx` và 55 tệp test, dữ liệu dẫn xuất `Code/data` (53 tệp: bảng kết quả, 52 tệp xếp hạng của từng lượt chạy, điểm từng dòng của SemLoc, ba bộ nhãn, phân chia dev/test, cụm khuôn mẫu), bản sao artifact SemLoc kèm log gốc của tác giả, 14 PDF tài liệu, ghi chú tài liệu, 4 bộ slide và kế hoạch làm việc.

**Cách kiểm tra:** đọc toàn văn báo cáo và bài báo; đối chiếu các số trích từ SemLoc với bản gốc (arXiv 2603.29109) có trong zip; viết script riêng (không chạy mã của nhóm, không gọi LLM) để (1) đếm lại nhãn nằm trên dòng trống, (2) tính lại toàn bộ Bảng III (Acc@1/3/5 của 4 phương pháp trên 3 bộ nhãn, trung bình 3 lần chạy), (3) tính lại khoảng tin cậy bootstrap theo cụm khuôn mẫu cho các chênh lệch chính, (4) tính lại bảng RQ1 từ log gốc của tác giả SemLoc, (5) kiểm tra mã chấm điểm của SemLoc và của nhóm.

**Quan hệ với các bài đã chấm:** không trùng. Bài M10 (gofl) cùng cụm ba bài chương 10 nhưng làm crash và hiệu năng cho Go, có nhắc SemLoc chỉ như tài liệu chưa dùng. Zip M9 là đề tài, nhóm và nội dung khác; không có tệp trùng.

**Kết luận chung:** đây là bài nghiên cứu thực nghiệm chặt chẽ nhất trong các nhóm đã chấm, và gần như đã là một bài báo. Nhóm không chỉ chạy lại SemLoc mà kiểm toán cả cách chấm, nhãn của bộ dữ liệu và từng thành phần của phương pháp, rồi đặt một mốc đơn giản (một prompt có kiểm thử thất bại) mà mọi quy trình phức tạp phải thắng. Tôi tính lại từ dữ liệu thô: **mọi số của bảng kết quả chính khớp đến 0,1 điểm**, 56/250 nhãn nằm trên dòng trống là đúng, và dòng LLM tự đoán đứng hạng 1 ở 250/250 chương trình trong log gốc. Ba điểm kéo điểm xuống:

1.  **Một lỗi tính toán có thật trong chính phần “cách chấm”:** khi bỏ điểm thưởng 1,2 bằng phép trừ số thực rồi so sánh bằng `==`, sai số dấu phẩy động phá các nhóm hòa điểm. Vì vậy mọi số “SemLoc bỏ điểm thưởng” và phần phổ vi phạm trong phân rã Shapley ở Acc@1 bị thổi lên gần gấp đôi (ví dụ 43,2% thay vì 21,9% trên nhãn đã sửa). Lỗi này làm *yếu* kết luận của chính nhóm (thực tế điểm thưởng còn quan trọng hơn nhóm nói), nhưng phải sửa trước khi công bố.
2.  **Khẳng định “điểm thưởng không được mô tả trong bài báo” nói quá:** Bảng 4 của SemLoc có dòng “Fault-line prior only … Acc@1 = 42,8%” và gọi hệ đầy đủ là “All regions + prior”. Điều bài gốc không nói là *độ lớn* của prior và việc nó *không bao giờ bị phổ vi phạm vượt qua*. Cần sửa cách diễn đạt.
3.  **Một số khẳng định vượt dữ liệu:** C4 nói FailLoc “không thua SemLoc ở cả năm họ mô hình” trong khi với GPT-6 luna Acc@3 của FailLoc thấp hơn (77,8% so với 85,4%); README còn số cũ khác bài báo; một mô hình chính, 31 lỗi thật từ một dự án.

## Phần I. Đánh giá theo 4 tiêu chí

### Tiêu chí 1. Nghiên cứu tài liệu, từ khóa, tìm thêm tài liệu — 7,5/10

**Điểm mạnh**

- **Bài trung tâm được đọc tới tận mã nguồn.** Mọi số trích từ SemLoc tôi đối chiếu với bản arXiv đều khớp: 250 chương trình, 42,8/68,0/76,8 (Acc@1/3/5, Claude Sonnet 4.6, T = 0,8), SBFL-Ochiai 6,4/13,2, SemLoc không có bước phản thực tế 30,8/59,6/68,8, SemLoc không có chỉ mục ngữ nghĩa 35,2/41,2/41,2, delta debugging 0,0 nhưng “38% tập tối thiểu chứa dòng lỗi”, 7 lỗi BugsInPy có kết quả cấp dòng. Nhóm còn tìm ra trong mã điểm thưởng 1,2 (`spectrum.apply_fault_line_prior`), cách chấm DD là “hạng 1”, và hai lỗi của bộ chạy BugsInPy.
- **Có bảng từ khóa song ngữ** 16 cặp (báo cáo Bảng 2.1, `Reference/notes/keywords.md`), nêu cơ sở dữ liệu đã tìm (arXiv, ACM DL, IEEE Xplore, Google Scholar) và cách tìm ngược/xuôi từ ba bài được giao.
- **Tài liệu chia mảng hợp lý** (bài báo 34 tài liệu): SBFL và đột biến (Tarantula, Ochiai, DStar, Metallaxis, MUSE), gỡ lỗi chia đôi và chuỗi nhân quả (Zeller), bất biến động (Daikon), định vị lỗi bằng LLM (AutoFL, AgentFL, FlexFL, Wu et al.), bộ dữ liệu và tính hợp lệ (Defects4J, BugsInPy, QuixBugs, Pearson et al. ICSE 2017), rủi ro khi dùng LLM (Sallou et al., nhiễm dữ liệu, ghi nhớ bộ dữ liệu lỗi), nhãn sai (Northcutt et al.), và bản vá hợp lý nhưng sai (Qi 2015, Smith 2015). Việc nối kết quả “bản sửa nhỏ làm mọi kiểm thử đạt ở dòng không lỗi” với vấn đề plausible patch trong APR là một liên kết tài liệu có giá trị.
- **Có bằng chứng thực tiễn** về việc lập trình viên dán lỗi cho trợ lý AI (khảo sát Stack Overflow 2025, JetBrains 2025, DevGPT), làm nền cho lựa chọn mốc so sánh. Ba bài được giao đặt cạnh nhau trong Bảng 2.2.

**Thiếu sót**

- **Bỏ sót chính Bảng 4 của bài SemLoc.** Bảng ablation vùng ngữ nghĩa có dòng “Fault-line prior only — LLM prediction, no constraints — Acc@1 = 42,8%, Acc@3 = 42,8%”, và hệ đầy đủ được gọi là “All regions + prior”. Nghĩa là bài gốc *có* nhắc tới prior và thậm chí cho thấy Acc@1 của prior đơn lẻ bằng đúng Acc@1 của SemLoc. Báo cáo và bài báo của nhóm lặp lại nhiều lần rằng điểm thưởng “không có trong bài báo” (Hình 1.1, 2.2, C1, Bảng I). Cách nói đúng là: bài gốc liệt kê prior trong ablation nhưng không mô tả nó trong phần phương pháp, không nêu độ lớn 1,2 và không nói rằng nó lớn hơn mọi điểm phổ nên luôn chiếm hạng 1. Docstring trong mã còn viết “a clearly-firing constraint at another line can still override it”, điều mà phép tính cho thấy không thể xảy ra. Đây vừa là lỗi đọc tài liệu vừa là rủi ro phản biện lớn nhất của bài.
- **Một mâu thuẫn khác giữa bài gốc và mã mà nhóm chưa nêu rõ:** SemLoc viết “We use worst-case tie-breaking throughout”, còn mã chấm sắp xếp ổn định theo thứ tự dòng (hòa thì dòng trước thắng). Nhóm có mô tả cách chấm của mã nhưng không chỉ ra rằng nó trái với điều bài báo tuyên bố; đây là bằng chứng mạnh cho checklist “phá hòa”.
- **Chưa có quy trình tìm có thể lặp lại:** không có chuỗi truy vấn, ngày tìm, số kết quả mỗi nguồn, tiêu chí chọn/loại và sơ đồ lọc. Báo cáo tiếng Việt chỉ có 22 tài liệu, ít hơn bài báo (34).
- **Thiếu một số công trình gần nhất mà phản biện sẽ hỏi:** FuseFL (Widyasari et al., arXiv 2403.10507: đưa kết quả SBFL, kết quả kiểm thử và mô tả mã vào prompt, gần nhất với FailLoc+Cov); LLMAO (Yang et al., ICSE 2024, định vị không cần kiểm thử); *Assessing the Impact of Code Changes on the Fault Localizability of LLMs* (arXiv 2504.04372, ICST 2026, trực tiếp về biến đổi giữ ngữ nghĩa như thí nghiệm đổi tên RQ4b); *Large Language Models for Fault Localization: An Empirical Study* (arXiv 2510.20521); FaR-Loc (arXiv 2509.20552); các nghiên cứu định vị cấp kho mã (AutoCodeRover, LocAgent, Agentless đã có). Mảng “kiểm thử yếu làm hỏng benchmark” nên thêm SWE-Bench+ và UTBoost, và mảng “mốc đơn giản thắng phương pháp phức tạp” nên thêm Fu và Menzies, *Easy over Hard* (FSE 2017).
- Một chỗ trích không chuẩn: báo cáo viết bài báo sự cố công nghiệp “định vị được 71/100”, đúng ra là 71% (27/38 lỗi).

**Đề xuất:** làm Kịch bản 1 ở Phần II: sửa cách trích SemLoc theo Bảng 4, thêm nhật ký tìm kiếm và sơ đồ lọc, bổ sung khoảng 8–10 công trình trên và đồng bộ danh mục giữa báo cáo và bài báo.

### Tiêu chí 2. RQs, tài liệu tham khảo, cách thực hiện, cấu trúc theo RQs, thử nghiệm công cụ — 8,5/10

**Điểm mạnh**

- **Bốn RQ có thứ tự lập luận rõ:** tái hiện và kiểm toán (RQ1) → so sánh với mốc đơn giản (RQ2) → vì sao (RQ3) → độ bền (RQ4). Ba giả thuyết H1–H3 có điều kiện bác bỏ viết trước. Mỗi RQ có một mục kết quả và câu trả lời có số, có khoảng tin cậy.
- **Thiết kế thực nghiệm rất tốt cho mức tiểu luận:** phân chia dev/test 50/200 phân tầng, chọn tham số chỉ trên dev; nhóm chương trình theo cụm khuôn mẫu (Jaccard 4-gram ≥ 0,8, 162 cụm trên tập test) và bootstrap theo cụm, tránh coi các chương trình gần như sao chép là độc lập; 3 lần lặp mỗi cấu hình có LLM; mẫu số cố định; phá hòa theo hạng trung bình; báo cả McNemar và rank-biserial.
- **Ba bộ nhãn** với vai trò khác nhau: gốc; đã sửa bằng thực thi (LLM chỉ đề xuất bản sửa, kiểm thử quyết định); đã rà soát (LLM rà trước, người duyệt) và **một vòng duyệt mù** có mẫu và phân công cố định trong mã trước khi có câu trả lời, có quy tắc loại câu trả lời không mù. Nhóm tự nêu rủi ro vòng tròn của nhãn LLM gợi ý và chỉ dùng bộ đó làm kiểm tra độ nhạy.
- **Thí nghiệm loại bỏ có ý nghĩa:** LLM-Direct → FailLoc tách hiệu ứng của kiểm thử thất bại; FailLoc → FailLoc+Cov tách hiệu ứng của độ phủ. Các bổ sung (CovGate, propose-and-verify với lưới 32 điểm chọn trên dev, biểu quyết, ruff/pyrefly) đều được thử và báo cáo kết quả âm tính.
- **Công cụ và hạ tầng thuần thục:** gateway LLM có log và bộ đệm phát lại, kiểm tra sức khỏe từng lượt chạy (`runs.csv`: 71/71 lượt khỏe), Docker chạy offline, mọi số trong bài là macro sinh từ dữ liệu, 55 tệp test pytest. ruff, pyrefly, coverage, BugsInPy được dùng đúng vai trò.

**Thiếu sót**

- **Lỗi phá hòa bằng số thực** (chi tiết ở mục Kiểm tra tính trung thực): `covgate_scores` và `decompose.component_scores` bỏ điểm thưởng bằng `score − 1.2`, còn `ranking._rank_one` so sánh hòa bằng `==`. Sai số cỡ 10⁻¹⁶ khiến dòng LLM đoán không còn hòa với các dòng cùng điểm phổ, nên nhận hạng 1 thay vì hạng trung bình. Ảnh hưởng: cột SemLoc−Bonus của Bảng III/Hình 2, Bảng VI (Shapley), Bảng VIII (đổi tên), Bảng IX (năm mô hình), con số “−10,7 điểm” trong C1 và Thảo luận, và (nhẹ hơn) hai dòng “without LLM-guess bonus” của Bảng I.
- **C4 vượt dữ liệu:** “does not lose to SemLoc with any of five models” chỉ đúng ở Acc@1. Với GPT-6 luna, FailLoc có Acc@3 77,8% so với 85,4% của SemLoc (nhãn đã sửa) và 54,0% so với 65,3% (nhãn gốc). Bài có giải thích (luna trả ít hơn 5 dòng), nhưng câu đóng góp phải ghi rõ “ở Acc@1”.
- **Phiên bản số chưa thống nhất:** README (ghi 2026-11-09) còn +10,2 \[+5,3; +16,0\], Acc@3 +14,5, “179 test programs”, +27,2, +2,1, −5,4, CovGate +3,9; bài báo ghi +10,3 \[+5,6; +15,7\], +14,6, n = 190, +25,6, +1,9, −5,6, +3,7. Trong bài báo, câu “LLM-Direct ΔAcc@3 11.1 \[−17.9, −4.6\]” thiếu dấu trừ. Số người duyệt: bài viết “6 thành viên duyệt 111 nhãn” và “nhóm trưởng sửa 5 ca”, còn tệp nhãn có 107 nhãn nguồn “human” và 5 “override” (112).
- **Phạm vi khái quát còn hẹp:** RQ2, RQ3, phân rã và đổi tên chỉ dùng một mô hình chính; so sánh năm mô hình trên 48 chương trình không có khoảng tin cậy; lỗi thật chỉ 31 lỗi youtube-dl và khoảng tin cậy chứa 0; chưa có thí nghiệm ẩn tên kiểm thử dù nhóm tự nhận đây là mối đe dọa lớn nhất với FailLoc (tên kiểm thử của SemFault-250 nói thẳng ý định).
- **Tái thực thi SemLoc với chính mô hình của bài gốc không khớp log** (Acc@3 44,0% so với 68,0% trên 50 chương trình dev) và chưa rõ nguyên nhân. Nhóm báo trung thực, nhưng đây là một kết quả tái hiện âm tính cần được điều tra thêm hoặc nêu nổi bật hơn.
- **Đường truy cập mô hình:** `MODELS.md` cho thấy LLM được gọi qua một proxy dùng nhiều tài khoản miễn phí xoay vòng (Codex, Antigravity), mô hình chính trả về tên upstream `gemini-3.8-flash-n`. Bộ đệm phát lại giải quyết phần tái tạo số, nhưng người khác không gọi lại được theo cùng đường, và cần kiểm tra điều khoản của nhà cung cấp trước khi công bố.

**Đề xuất:** làm Kịch bản 2 ở Phần II: sửa phá hòa, sinh lại toàn bộ bảng, sửa C4 và README, thêm ablation ẩn tên kiểm thử và khoảng tin cậy cho so sánh nhiều mô hình.

### Tiêu chí 3. Đóng góp khoa học, triết lý khoa học — 8,5/10

**Điểm mạnh**

- **Bốn đóng góp C1–C4 gắn một-một với RQ** (cộng C5: bảng kiểm bảy mục và gói tái hiện), mỗi đóng góp trong `contributions.md` có khẳng định, điều kiện bác bỏ, số liệu kèm tên macro và tệp bằng chứng. Đây là cách viết đóng góp chuẩn mực.
- **Có mục triết lý khoa học** (báo cáo 5.2, `contributions.md` §2) với năm nguyên tắc: kiểm thử là trọng tài khi đủ chặt; đo đóng góp thay cho một con số tổng; mốc đơn giản là bắt buộc; chịu bác bỏ, báo cả kết quả âm tính; bộ dữ liệu cũng là giả thuyết. Các nguyên tắc này thể hiện thật trong cách làm (H1–H3 có điều kiện bác bỏ, ablation, ba bộ nhãn), không chỉ trên giấy.
- **Tự phản biện và tự hạ mức khẳng định khi dữ liệu không ủng hộ:** phân tích thất bại cho thấy dòng đoán thường đúng về ngữ nghĩa nhưng lệch một dòng, nên nhóm rút kết luận “bỏ điểm thưởng thì tốt hơn” và thay bằng “công cụ tự nhận là grounded phải nói rõ dòng đầu là của mô hình”. Đã có `self-review.md` đọc bài như người phản biện.
- Kết quả cơ chế “bản sửa nhỏ làm mọi kiểm thử đạt ở 23,3% lần thử tại dòng không lỗi so với 42,5% tại dòng lỗi” là một phát hiện có tính khái quát, nối định vị lỗi với vấn đề plausible patch.

**Thiếu sót**

- **Mục triết lý còn ngắn (một đoạn) và chưa gọi tên lập trường.** Năm nguyên tắc trên tương ứng với chủ nghĩa duy lý phê phán (Popper: khẳng định phải bác bỏ được), kiểm định nghiêm ngặt (Mayo, *severe testing*: một phép thử chỉ có giá trị nếu nó có khả năng cao bác bỏ khẳng định khi khẳng định sai), nguyên tắc tiết kiệm (Occam, “easy over hard”) và lý thuyết đo lường/tính hợp lệ cấu trúc (Shadish, Cook và Campbell). Nên phân biệt rõ tái hiện (cùng artifact, cùng dữ liệu), tái lập (mô hình mới, nhãn mới) và nhân rộng (lỗi thật, mã đổi tên) theo thuật ngữ ACM.
- **C1 gộp quá nhiều:** điểm thưởng, bước phản thực tế, script chấm DD, hai lỗi bộ chạy BugsInPy, tái thực thi không khớp, kiểm toán 112 nhãn và hai bộ nhãn mới. Bộ nhãn là một đóng góp tài nguyên độc lập, nên tách riêng.
- **Phân rã Shapley là đóng góp phương pháp nhưng chưa được trình bày như vậy:** với một điểm thưởng lớn hơn mọi điểm phổ, Shapley ở Acc@1 gần như là hệ quả của thiết kế (nhóm tự thừa nhận). Giá trị thật nằm ở Acc@3/Acc@5 và ở việc áp dụng cho các hệ “LLM đoán + bằng chứng” khác. Sau khi sửa lỗi phá hòa, phần spectrum ở Acc@1 chỉ còn khoảng 11 điểm.
- Chữ “overclaim” và “undocumented” mang sắc thái quy lỗi; trong một bài phê bình công trình của nhóm khác cần giọng văn xây dựng và có trao đổi với tác giả.

**Đề xuất:** làm Kịch bản 3 ở Phần II: viết lại mục triết lý khoảng một trang, tách đóng góp tài nguyên, trình bày phân rã như một phương pháp dùng lại được.

### Tiêu chí 4. Công bố khoa học đủ đăng hội nghị, tạp chí hoặc arXiv — 8,0/10

**Điểm mạnh**

- **Đã có bản thảo tiếng Anh LaTeX khuôn IEEE (11 trang)** đủ cấu trúc: Tóm tắt có số, Giới thiệu có động lực thực tiễn, Related work, Background, Approach, Evaluation theo RQ, Phân tích thất bại, Thảo luận và đe dọa tính hợp lệ, Kết luận, Data availability. Báo cáo tiếng Việt 45 trang có cam kết trung thực, khai báo công cụ AI, danh mục thuật ngữ.
- **Câu chuyện rõ và đúng thời điểm:** SemLoc là bài 2026, bộ SemFault-250 đang được dùng làm thước đo; thông điệp “một prompt có kiểm thử thất bại thắng quy trình nhiều bước với 1/7 chi phí” và “kiểm thử gợi ý được vị trí lỗi nhưng không chứng minh được” đều đáng công bố.
- **Gói tái hiện ở mức hiếm thấy:** mọi số là macro sinh từ dữ liệu, `REPRODUCE.md` có bốn mức tái hiện và bản đồ bảng → script, Docker offline, bộ đệm LLM phát lại, mọi câu trả lời của người duyệt nhãn được công bố. Đủ điều kiện xin badge artifact (Available, Functional, Reusable).
- Đe dọa tính hợp lệ được viết thẳng thắn (vòng tròn nhãn, tên kiểm thử, một hàm, một mô hình chính, 31 lỗi một dự án).

**Thiếu sót**

- Lỗi phá hòa số thực làm sai một nhóm số (xem trên); nếu phản biện phát hiện ra trong một bài *kiểm toán cách chấm*, độ tin của cả bài bị ảnh hưởng.
- Khẳng định “undocumented” cần sửa theo Bảng 4 của SemLoc, và phần mở đầu/tóm tắt cần giọng văn xây dựng; nên liên hệ tác giả SemLoc trước khi đăng (hỏi về điểm thưởng, cấu hình của lượt w/o-CF và vì sao tái thực thi không khớp).
- Bộ dữ liệu bão hòa: với nhãn đã rà soát, FailLoc đạt 100% Acc@3, nên đóng góp so sánh phương pháp dựa nhiều vào nhãn gốc và nhãn đã sửa; phản biện sẽ đòi thêm lỗi thật ở nhiều dự án.
- Tên mô hình (Gemini 3.8 Flash, GPT-6 luna, Claude Sonnet 5.5, Claude Fable 5.1) cần mã định danh chính xác, ngày truy cập và đường gọi; dùng API chính thức cho các lượt chạy chính.
- Phân công: `phan-cong.md` ghi nhóm trưởng đảm nhận phần lớn khối lượng. Không ảnh hưởng điểm bài, nhưng giảng viên có thể muốn đối chiếu khi chấm cá nhân; nên thêm mục CRediT khi nộp bài báo.

**Đề xuất:** làm Kịch bản 4 ở Phần II: sửa số, sửa giọng văn, thêm lỗi thật và ablation tên kiểm thử, đưa lên arXiv kèm DOI Zenodo rồi nộp track tái hiện/kết quả âm tính hoặc hội nghị kiểm thử.

### Kiểm tra tính trung thực của số liệu

**Kết luận: không phát hiện bịa số liệu.** Mọi số chính tính lại từ dữ liệu thô đều khớp. Phát hiện một lỗi kỹ thuật (phá hòa bằng số thực) làm sai một nhóm số phụ theo hướng *bất lợi* cho luận điểm của chính nhóm, và một số chênh lệch giữa README và bài báo.

**Số liệu đã kiểm và khớp**

| **Nội dung**                                                           | **Trong bài**                                                      | **Tính lại từ dữ liệu thô**                                        | **Kết quả**                        |
|------------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|------------------------------------|
| Số công bố của SemLoc                                                  | 42,8/68,0/76,8; SBFL 6,4/13,2; w/o CF 30,8/59,6/68,8; DD 0,0       | Bản arXiv 2603.29109 trong zip                                     | Khớp                               |
| RQ1, chấm công bằng từ log gốc (Claude / Gemini T = 0,8)               | Acc@1 42,8 / 39,6; Acc@3 65,6 / 64,4                               | 42,8 / 39,6; 65,6 / 64,4                                           | Khớp                               |
| Dòng LLM đoán luôn đứng hạng 1                                         | “always ranks first”                                               | 250/250 (Claude), 249/249 (Gemini)                                 | Khớp                               |
| Riêng dòng đoán = SemLoc ở Acc@1 (log gốc)                             | 42,8 = 42,8                                                        | 42,8 = 42,8                                                        | Khớp (cũng khớp Bảng 4 của SemLoc) |
| Nhãn gốc nằm trên dòng trống                                           | 56/250                                                             | 56/250                                                             | Khớp                               |
| Kết quả bộ nhãn đã sửa                                                 | 71 xác nhận, 54 dời, 114 chưa kiểm chứng, 11 loại                  | 71 / 54 / 114 / 11                                                 | Khớp                               |
| Bảng III, nhãn gốc (n = 200): SemLoc, LLM-Direct, FailLoc, FailLoc+Cov | 36,8/60,3/75,0; 40,0/43,0/43,2; 44,5/67,5/70,3; 40,2/68,2/70,0     | Giống hệt                                                          | Khớp                               |
| Bảng III, nhãn đã sửa (n = 190)                                        | 53,9/76,0/82,8; 58,8/64,9/65,1; 64,2/90,5/92,5; 58,6/92,5/94,0     | Giống hệt                                                          | Khớp                               |
| Bảng III, nhãn đã rà soát (n = 200)                                    | 83,0/90,0/91,8; 87,3/90,8/91,0; 95,5/100/100; 92,2/100/100         | Giống hệt                                                          | Khớp                               |
| FailLoc − SemLoc, Acc@1, CI cụm                                        | +7,7 \[+3,5; +12,4\]; +10,3 \[+5,6; +15,7\]; +12,5 \[+8,0; +17,5\] | +7,7 \[+3,5; +12,3\]; +10,4 \[+5,6; +15,7\]; +12,5 \[+8,1; +17,6\] | Khớp (lệch làm tròn 0,1)           |
| FailLoc − SemLoc, Acc@3, nhãn đã sửa                                   | +14,6 \[+8,9; +20,5\]                                              | +14,6 \[+8,9; +20,5\]                                              | Khớp                               |
| Thêm độ phủ (FailLoc+Cov − FailLoc), nhãn đã sửa                       | Acc@1 −5,6 \[−9,4; −2,3\]; Acc@3 +1,9 \[−0,2; +4,7\]               | −5,6 \[−9,5; −2,3\]; +1,9 \[−0,2; +4,8\]                           | Khớp                               |
| Thêm kiểm thử thất bại (FailLoc − LLM-Direct), Acc@3, nhãn đã sửa      | +25,6 \[+17,4; +34,8\]                                             | +25,6 \[+17,4; +34,9\]                                             | Khớp                               |
| Chi phí token mỗi chương trình                                         | 14,0k so với 2,0k                                                  | 14,0k (13,4–14,4k) so với 1,95k                                    | Khớp                               |

Bootstrap của tôi dùng 10.000 lần, hạt giống khác, nên lệch 0,1 ở biên là bình thường.

**Lỗi phá hòa bằng số thực (cần sửa)**

`spectrum.apply_fault_line_prior` cộng 1,2 vào điểm dòng đoán. Để có “SemLoc bỏ điểm thưởng” và người chơi “spectrum” trong phân rã, mã của nhóm lấy `score − 1.2`, rồi `ranking._rank_one` xét hòa bằng `v == s`. Ví dụ `1.608248 − 1.2 = 0.40824799999999994 ≠ 0.408248`, nên dòng đoán thoát khỏi nhóm hòa. Với phá hòa theo hạng trung bình (như nhóm tuyên bố), một nhóm hòa từ hai dòng trở lên không bao giờ được tính trúng ở Acc@1; sai số làm dòng đoán nhiều lần được hạng 1. Tôi kiểm bằng hai cách: dùng cột `spectrum` (điểm trước khi cộng thưởng) trong `semloc_line_scores.csv`, và dùng `score − bonus` với so sánh có dung sai 10⁻⁹. Hai cách cho cùng kết quả; dùng `==` thì tái tạo lại đúng số của nhóm.

| **Số liệu**                                                               | **Nhóm báo cáo**   | **Tính lại, phá hòa đúng**             |
|---------------------------------------------------------------------------|--------------------|----------------------------------------|
| SemLoc−Bonus Acc@1, nhãn gốc / đã sửa / đã rà soát (tập test, Gemini 3.8) | 29,2 / 43,2 / 56,8 | 14,0 / 21,9 / 27,8                     |
| SemLoc−Bonus Acc@3, ba bộ nhãn                                            | 57,7 / 71,4 / 83,5 | 57,8 / 71,2 / 83,7 (gần như không đổi) |
| Bỏ điểm thưởng thay đổi Acc@1 (nhãn đã sửa)                               | −10,7              | khoảng −32,0 (53,9 → 21,9)             |
| Shapley Acc@1 nhãn đã sửa: dòng đoán / phổ                                | 32,3 / 21,6        | khoảng 43,0 / 11,0                     |
| RQ1 log gốc, không thưởng, Acc@1 (Claude / Gemini)                        | 30,0 / 27,2        | 28,0 / 26,0                            |

Hệ quả: kết luận “hạng 1 của SemLoc là dòng đoán” còn *mạnh hơn* nhóm viết; nhưng câu “the lesson is not that the bonus should go (removing it changes Acc@1 by −10.7 points)” và mọi cột SemLoc−Bonus ở Bảng VIII, IX phải sinh lại. Cách sửa: tính điểm phổ trực tiếp từ các thành phần (không cộng rồi trừ), hoặc làm tròn/so sánh có dung sai trong `_rank_one`; thêm một test đơn vị cho trường hợp này.

**Các điểm không nhất quán khác:** README cũ so với bài báo (liệt kê ở Tiêu chí 2); C4 “không thua ở cả năm mô hình” sai ở Acc@3 với GPT-6 luna; thiếu dấu trừ ở “ΔAcc@3 11.1”; 111 so với 112 nhãn có người duyệt; “71/100” trong báo cáo.

**Liêm chính và an toàn:** không thấy khóa API trong zip. Một số tệp dữ liệu (`bugsinpy_status.csv`, `static/ruff_default.json`, ma trận độ phủ) và log gốc của SemLoc chứa đường dẫn tuyệt đối của máy chạy (`/home/...`); nên làm sạch trước khi công bố. Bảy liên kết tượng trưng trong `third_party/semloc/results` trỏ ra ngoài thư mục; tôi không giải nén chúng thành liên kết. Có khai báo dùng Claude Code và các LLM là đối tượng thực nghiệm.

### Đánh giá khả năng thành bài báo và công cụ

**Bài báo: khả năng cao.** Đây là bài “reproducibility + evaluation audit” có kết quả âm tính rõ, đúng thời điểm, phương pháp chặt và gói tái hiện tốt. Ba thông điệp đủ làm xương sống: (1) ở hạng 1, độ chính xác của SemLoc là của dòng LLM đoán theo cấu tạo, và nhãn của SemFault-250 sai gần một nửa; (2) một prompt có kiểm thử thất bại là mốc bắt buộc và đang thắng; (3) kiểm thử đủ để gợi ý vị trí lỗi nhưng không đủ làm trọng tài, vì bản sửa nhỏ qua mọi kiểm thử ở nhiều dòng không lỗi. Thể loại phù hợp: track Reproducibility Studies and Negative Results (RENE) của SANER hoặc ICPC, hội nghị thực nghiệm (ESEM), hội nghị kiểm thử (ICST, ISSTA), hoặc tạp chí EMSE/TOSEM khi mở rộng lỗi thật. Rủi ro khi phản biện: khẳng định “undocumented” (đã nêu), lỗi phá hòa, bộ dữ liệu bão hòa và tên kiểm thử “nói hộ” lỗi, một mô hình chính, lỗi thật ít.

**Công cụ và tài nguyên: tiềm năng tốt.** Ba thứ dùng lại được ngay: (a) SemFault-250-repaired và SemFault-250-reviewed kèm câu trả lời duyệt mù; (b) bộ công cụ chấm định vị lỗi có phá hòa tường minh (`first/average/worst`), mẫu số cố định, bootstrap theo cụm và phân rã Shapley theo từng chương trình; (c) FailLoc như một mốc chuẩn có prompt cố định. Cần: lệnh demo vài phút trên 10 chương trình, DOI Zenodo, tài liệu tiếng Anh cho từng mô-đun, và gói pip nhỏ cho phần chấm điểm.

## Phần II. Kế hoạch hoàn thiện chi tiết theo 4 kịch bản

Mức ưu tiên: **P0** = bắt buộc trước khi nộp; **P1** = nên có; **P2** = điểm cộng.

### Kịch bản 1. Tài liệu, từ khóa và tìm thêm tài liệu

| **Mức** | **Việc**                                                                                                                                                                                                                                                                | **Đầu ra**                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| P0      | Đọc lại Bảng 4 và mục Metrics của SemLoc; sửa mọi câu “không có trong bài báo” thành “được liệt kê như prior trong ablation, nhưng độ lớn và việc không thể bị vượt qua không được mô tả”; nêu mâu thuẫn worst-case tie-breaking trong bài so với thứ tự dòng trong mã  | Mục 2.2, Bảng I, Hình 1, C1 sửa            |
| P0      | Nhật ký tìm kiếm: chuỗi truy vấn cho từng nguồn (ví dụ `("fault localization" OR "bug localization") AND ("large language model" OR LLM)`, `"fault localization" AND (benchmark OR "label error" OR reproducib*)`), ngày tìm, số kết quả, tiêu chí chọn/loại, sơ đồ lọc | Phụ lục A, `Reference/notes/search-log.md` |
| P0      | Bổ sung tài liệu gần nhất: FuseFL (2403.10507), LLMAO (ICSE 2024), 2504.04372 (ICST 2026), 2510.20521, FaR-Loc (2509.20552), AutoCodeRover, LocAgent; SWE-Bench+, UTBoost; Fu và Menzies 2017                                                                           | Related work có thêm khoảng 10 mục         |
| P1      | Đồng bộ danh mục báo cáo (22) với bài báo (34); sửa “71/100” thành 71% (27/38)                                                                                                                                                                                          | Một tệp `.bib` dùng chung                  |
| P1      | Bảng so sánh các công trình LLM-FL theo trục: đơn vị định vị, tín hiệu đầu vào, có tách đóng góp tín hiệu không, có kiểm nhãn không, số lần lặp                                                                                                                         | Bảng 2.x mới                               |
| P2      | Mảng phương pháp luận benchmark: BetterBench (NeurIPS 2024), hướng dẫn kiểm định thống kê trong SE (Arcuri và Briand)                                                                                                                                                   | Đoạn định vị đóng góp C2                   |

Bộ từ khóa nên bổ sung: *fault-line prior / LLM guess*, *tie-breaking*, *Shapley attribution / ablation*, *construct validity*, *test adequacy / weak oracle*, *project-level fault localization*, *semantic-preserving transformation*.

### Kịch bản 2. RQs, cách thực hiện, cấu trúc và thử nghiệm

**Bộ RQ đề xuất (viết lại, 5 câu, giữ dữ liệu hiện có):**

- **RQ1 – Tái hiện và minh bạch.** Kết quả công bố của SemLoc có tính lại được từ artifact không, và những lựa chọn cài đặt nào chưa được mô tả đầy đủ quyết định các con số đó (prior, phá hòa, mẫu số, cách chấm DD)?
- **RQ2 – Tính hợp lệ của nhãn.** Nhãn dòng lỗi của SemFault-250 đáng tin đến đâu, và sai nhãn thay đổi thứ hạng các phương pháp ra sao?
- **RQ3 – Bằng chứng hay phỏng đoán.** Ở mỗi k, bao nhiêu phần độ chính xác của SemLoc đến từ bằng chứng thực thi và bao nhiêu từ dòng LLM tự đoán?
- **RQ4 – Mốc đơn giản và tín hiệu.** Một prompt có kiểm thử thất bại có ít nhất bằng SemLoc không, với chi phí bao nhiêu, và tín hiệu nào (kiểm thử thất bại, tên kiểm thử, độ phủ) tạo ra khác biệt?
- **RQ5 – Kiểm thử như trọng tài và độ bền.** Bản sửa qua kiểm thử có xác nhận được vị trí lỗi không, và các kết luận có giữ trên lỗi thật, mã đổi tên, nhiều họ mô hình không?

Tách nhãn thành RQ2 riêng làm rõ một đóng góp độc lập; đưa “tên kiểm thử” vào RQ4 trả lời mối đe dọa lớn nhất.

| **Mức** | **Việc**                                                                                                                                                                                                 | **Đầu ra**                              |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| P0      | Sửa phá hòa số thực (`_rank_one` có dung sai hoặc tính điểm phổ trực tiếp), thêm test đơn vị, chạy lại `regenerate_all.sh`; cập nhật Bảng I, III (cột SemLoc−Bonus), VI, VIII, IX, Hình 2, C1, Thảo luận | Bảng mới, ghi chú thay đổi              |
| P0      | Sửa C4 thành “ở Acc@1”; sửa dấu “ΔAcc@3 −11,1”; thống nhất 111/112; cập nhật README theo `numbers.tex`                                                                                                   | Bài báo, báo cáo, README cùng một bộ số |
| P0      | Ablation ẩn tên kiểm thử: thay tên kiểm thử bằng `test_1…test_n` và thông báo lỗi tối thiểu, chạy FailLoc và SemLoc 3 lần trên tập test                                                                  | Bảng RQ4 mới, trả lời mối đe dọa chính  |
| P1      | Khoảng tin cậy cho so sánh năm mô hình (bootstrap theo cụm trên 48 chương trình) và chạy mô hình thứ hai trên toàn tập test cho RQ2                                                                      | Bảng IX có CI                           |
| P1      | Mở rộng lỗi thật: thêm 2–3 dự án BugsInPy (ví dụ thefuck, black, pandas) để n ≥ 80; nếu có thể, một bộ Java nhỏ (Defects4J)                                                                              | RQ5 có CI không chứa 0 hoặc kết luận rõ |
| P1      | Điều tra tái thực thi SemLoc không khớp log (Acc@3 44,0 so với 68,0): so sánh ràng buộc sinh ra, prompt, phiên bản mã; hỏi tác giả                                                                       | Đoạn giải thích hoặc phụ lục            |
| P1      | Chạy các lượt chính qua API chính thức với mã mô hình cụ thể, hoặc ghi rõ đường truy cập và lý do; làm sạch đường dẫn tuyệt đối                                                                          | Data availability đầy đủ                |
| P2      | Định vị cấp dự án: hai bước (thu hẹp tới hàm rồi dòng) trên BugsInPy, so FailLoc với Agentless-localize                                                                                                  | Hướng mở rộng cho bản tạp chí           |

### Kịch bản 3. Đóng góp khoa học và triết lý khoa học

**Bộ đóng góp đề xuất:**

- **C1 – Kiểm toán tái hiện SemLoc:** 13 cấu hình tính lại chính xác; ở hạng 1 SemLoc là dòng LLM đoán theo cấu tạo (prior 1,2 \> mọi điểm phổ, 250/250 chương trình); bước phản thực tế không đổi thứ hạng nào nhưng tốn 42% lượt gọi; cách chấm của mã trái với cách chấm tuyên bố.
- **C2 – Tài nguyên nhãn:** SemFault-250-repaired (kiểm thử quyết định) và SemFault-250-reviewed (có duyệt mù), cùng phân tích các mẫu sai nhãn (dòng trống, lệch một dòng, cặp điều kiện–câu lệnh).
- **C3 – Phương pháp phân rã “grounded vs guessed”:** Shapley theo từng chương trình, bootstrap theo cụm, áp dụng được cho mọi hệ “LLM đề xuất + bằng chứng thực thi”.
- **C4 – Mốc đơn giản và ablation tín hiệu:** FailLoc thắng SemLoc ở Acc@1 trên cả ba bộ nhãn với khoảng 1/7 chi phí; kiểm thử thất bại mang tín hiệu, độ phủ thì không.
- **C5 – Kết quả âm tính có cơ chế:** kiểm thử không làm trọng tài vị trí được vì bản sửa nhỏ qua mọi kiểm thử ở 23,3% lần thử tại dòng không lỗi; propose-and-verify, biểu quyết, phân tích tĩnh không giúp.
- **C6 – Bảng kiểm bảy mục và gói tái hiện** có bộ đệm LLM.

**Triết lý khoa học (viết lại khoảng một trang, gợi ý nội dung):**

- *Chủ nghĩa duy lý phê phán (Popper):* mọi khẳng định viết thành dự đoán có thể sai (H1–H3 kèm điều kiện bác bỏ), và nhóm báo cáo đúng những chỗ giả thuyết bị bác (H3: độ phủ không giúp).
- *Kiểm định nghiêm ngặt (Mayo):* một con số tổng chỉ là bằng chứng cho “grounding” nếu phép thử có khả năng phát hiện khi grounding vắng mặt; ablation, phân rã và bộ nhãn kiểm bằng thực thi là các phép thử như vậy.
- *Nguyên tắc tiết kiệm (Occam, “easy over hard”):* một quy trình nhiều bước chỉ được chấp nhận khi thắng mốc đơn giản nhất mà người làm nghề dùng.
- *Lý thuyết đo lường và tính hợp lệ cấu trúc (Shadish, Cook, Campbell):* Acc@k chỉ đo được “định vị” nếu nhãn và cách phá hòa đúng; bộ dữ liệu là một giả thuyết đo lường cần kiểm.
- *Phân loại tái hiện của ACM:* tái hiện (log và artifact gốc), tái lập (mô hình mới, nhãn mới), nhân rộng (lỗi thật, mã đổi tên, năm họ mô hình).

| **Mức** | **Việc**                                                                                                                                                                         | **Đầu ra**                                      |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| P0      | Viết lại mục triết lý theo năm ý trên, mỗi ý chỉ ra chỗ thể hiện trong thiết kế                                                                                                  | Mục 5.2 khoảng 1 trang; đoạn ngắn trong bài báo |
| P0      | Tách C2 (tài nguyên nhãn) khỏi C1; sửa C1 theo cách diễn đạt mới về prior; số trong đóng góp sinh lại sau khi sửa phá hòa                                                        | Danh sách đóng góp mới                          |
| P1      | Thay “overclaim/undocumented” bằng “under-specified/not described in the method section”; thêm đoạn “What SemLoc gets right” (ràng buộc có giải thích, phổ vi phạm giúp ở Acc@3) | Giọng văn xây dựng                              |
| P2      | Đóng gói phân rã Shapley thành hàm dùng lại, minh họa trên một hệ khác (ví dụ AutoFL hoặc FlexFL nếu có log)                                                                     | Bằng chứng khái quát cho C3                     |

### Kịch bản 4. Bài báo đủ đăng hội nghị, tạp chí hoặc arXiv

**Dàn ý bài (giữ khuôn IEEE 10–12 trang):**

1.  Introduction: thực tiễn dán lỗi cho LLM; SemLoc và lời hứa grounding; 5 RQ; đóng góp C1–C6.
2.  Background and related work: SBFL, LLM-FL (thêm FuseFL, LLMAO, 2504.04372, 2510.20521), tính hợp lệ benchmark, plausible patch.
3.  SemLoc and its evaluation as released: pipeline, prior (theo Bảng 4 của bài gốc), cách chấm tuyên bố so với cài đặt.
4.  Study design: dữ liệu, phân chia, cụm khuôn mẫu, ba bộ nhãn và duyệt mù, phân rã, phương pháp so sánh, thống kê.
5.  Results RQ1–RQ5.
6.  Discussion: đọc “guessed” cho đúng; kiểm thử như trọng tài; bão hòa benchmark; khuyến nghị cho người làm công cụ và benchmark (bảng kiểm).
7.  Threats to validity (thêm: tên kiểm thử, đường truy cập mô hình, lỗi phá hòa đã sửa).
8.  Conclusion; Data availability (DOI); CRediT; khai báo dùng AI.

**Nơi nộp gợi ý (kiểm tra hạn trên trang hội nghị):** arXiv cs.SE trước; sau đó RENE track của SANER hoặc ICPC (vừa khuôn khổ tái hiện và kết quả âm tính), ICST hoặc ISSTA (kiểm thử và định vị lỗi), ESEM (nghiên cứu thực nghiệm); bản mở rộng có lỗi thật nhiều dự án và định vị cấp dự án: EMSE hoặc TOSEM.

| **Mức** | **Việc**                                                                           | **Đầu ra**                       |
|---------|------------------------------------------------------------------------------------|----------------------------------|
| P0      | Sửa lỗi phá hòa và sinh lại toàn bộ bảng, hình, tóm tắt                            | Bản thảo v2                      |
| P0      | Sửa khẳng định “undocumented”, C4, README; thống nhất báo cáo, bài báo, slide      | Một bộ số duy nhất               |
| P0      | Liên hệ tác giả SemLoc, gửi bản thảo và câu hỏi (prior, lượt w/o-CF, tái thực thi) | Thư trao đổi, ghi nhận trong bài |
| P0      | Ablation ẩn tên kiểm thử                                                           | Mục RQ4                          |
| P0      | Zenodo DOI cho mã, dữ liệu, bộ đệm LLM; làm sạch đường dẫn tuyệt đối               | Data availability                |
| P1      | Thêm lỗi thật nhiều dự án, CI cho năm mô hình, mô hình thứ hai trên toàn tập       | Mục độ bền mạnh hơn              |
| P1      | Mã mô hình chính xác, ngày truy cập, API chính thức                                | Mục Setup                        |
| P2      | Định vị cấp dự án; gói pip cho bộ chấm; badge artifact                             | Bản tạp chí                      |

### Lộ trình đề xuất (8 tuần)

| **Tuần** | **Việc**                                                                    | **Đầu ra**          |
|----------|-----------------------------------------------------------------------------|---------------------|
| 1        | Sửa phá hòa, test, sinh lại bảng; sửa C4, README, các lỗi nhỏ               | Bộ số v2            |
| 2        | Sửa cách trích SemLoc (Bảng 4, tie-breaking); viết lại triết lý và đóng góp | Tiểu luận v2        |
| 3        | Nhật ký tìm kiếm, sơ đồ lọc, bổ sung tài liệu                               | Related work mới    |
| 4        | Ablation ẩn tên kiểm thử (FailLoc, SemLoc, 3 lần)                           | Bảng RQ4            |
| 5        | Lỗi thật thêm dự án; CI năm mô hình                                         | Bảng RQ5            |
| 6        | Viết lại bài báo theo dàn ý 5 RQ; gửi tác giả SemLoc                        | Bản thảo v3         |
| 7        | Rà soát nội bộ, giảng viên đọc; Zenodo DOI; làm sạch artifact               | Bản thảo cuối + DOI |
| 8        | Nộp arXiv; chọn hội nghị theo hạn gần nhất                                  | arXiv ID            |

### Checklist trước khi nộp

- [ ] Lỗi phá hòa số thực đã sửa và có test; mọi cột SemLoc−Bonus, Shapley, “−10,7” đã sinh lại
- [ ] Không còn câu “không có trong bài báo”; đã dẫn Bảng 4 của SemLoc và mâu thuẫn worst-case tie-breaking
- [ ] C4 ghi “ở Acc@1”; README, báo cáo, bài báo, slide dùng cùng một bộ số
- [ ] Ablation ẩn tên kiểm thử đã chạy, hoặc nêu rõ vì sao không
- [ ] Nhật ký tìm kiếm, sơ đồ lọc; bổ sung FuseFL, LLMAO, 2504.04372, 2510.20521
- [ ] Mục triết lý một trang, gọi tên lập trường; đóng góp tài nguyên nhãn tách riêng
- [ ] Mã mô hình chính xác, ngày truy cập, đường gọi; API chính thức cho lượt chính
- [ ] Đã liên hệ tác giả SemLoc; giọng văn xây dựng
- [ ] DOI Zenodo; xóa đường dẫn tuyệt đối; giữ liên kết tượng trưng an toàn
- [ ] Khai báo công cụ AI, CRediT; giảng viên đồng ý đứng tên

### Phụ lục: cách tôi tính lại

Ba script riêng (không nằm trong zip của nhóm), đọc dữ liệu bằng Python ở chế độ cô lập:

- Bảng III và khoảng tin cậy: đọc `rankings/direct_*_test_gemini_r{1,2,3}.json` (FailLoc, FailLoc+Cov, LLM-Direct), `semloc_line_scores.csv` (SemLoc), ba bộ nhãn, `split.json`, `semfault_templates.csv`; xếp hạng SemLoc theo hạng trung bình; mỗi chương trình lấy trung bình ba lần chạy; bootstrap 10.000 lần theo cụm khuôn mẫu (162 cụm).
- RQ1: đọc `third_party/semloc/results/RQ1/*/scores/*.json` (log gốc của tác giả), chấm công bằng với mẫu số 250, bỏ prior bằng hai cách (so sánh `==` và so sánh có dung sai) để chỉ ra nguồn chênh lệch.
- Nhãn: đếm nhãn gốc nằm trên dòng trống từ `benchmark/programs/*.py` và `ground_truth.json`.

Tài liệu tra cứu thêm: [SemLoc, arXiv 2603.29109](https://arxiv.org/abs/2603.29109); [FuseFL, arXiv 2403.10507](https://arxiv.org/abs/2403.10507); [Fault localizability under code changes, arXiv 2504.04372](https://arxiv.org/abs/2504.04372); [LLMs for Fault Localization: An Empirical Study, arXiv 2510.20521](https://arxiv.org/abs/2510.20521); [FaR-Loc, arXiv 2509.20552](https://arxiv.org/abs/2509.20552).
