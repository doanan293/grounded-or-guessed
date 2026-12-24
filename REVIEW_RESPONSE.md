# Bảng giải trình tiếp thu nhận xét của giảng viên (nhóm M9)

Ba nguồn nhận xét:
- **[Đ1]** Đánh giá lần 1, ngày 07/12/2026. Nguyên văn ở Phần B của `docs/requirement/DanhGia_NhomM9_GroundedOrGuessed.md`.
- **[Đ2]** Đánh giá bản thảo hướng tới TMLR, ngày 11/12/2026 (`DanhGia_NhomM9_GroundedOrGuessed_TMLR.docx`).
- **[TB]** Thông báo hoàn thiện cuối kỳ, ngày 16/12/2026 (`docs/requirement/IT5440_Thong_bao_KH.pdf`).

Nhóm tự đánh giá theo 8 tiêu chí của thông báo cuối kỳ trong [`docs/requirement/DanhGia_NhomM9_CuoiKy.md`](docs/requirement/DanhGia_NhomM9_CuoiKy.md).

Trạng thái: **Đã sửa**; **Một phần** (làm được một phần, phần còn lại ghi lý do); **Chưa làm** (ghi lý do);
**Giữ nguyên** (nhóm không đồng ý hoặc không áp dụng, có giải thích).

## 1. Yêu cầu riêng cho nhóm M9 trong thông báo cuối kỳ [TB, mục 3]

| # | Yêu cầu | Nhóm đã làm | Ở đâu | Trạng thái |
|---|---|---|---|---|
| T1 | Phân tích kết quả theo trạng thái xác nhận nhãn | Chia tập test theo trạng thái nhãn (thực thi xác nhận / dời / chưa kiểm chứng) và theo nguồn nhãn rà soát. Mỗi tầng có Acc@1/3, chênh lệch FailLoc − SemLoc kèm CI theo cụm, kiểm định đồng nhất hoán vị, Holm trên 44 kiểm định. Phát hiện: lợi thế Acc@1 của FailLoc không đều (+24,3 / +11,9 / +0,4; p_Holm = 0,009). Trên 89 chương trình nhãn chưa kiểm chứng, cả hai phương pháp đều trượt các nhãn nhiều khả năng sai. Đọc trên nhãn rà soát, lợi thế trở lại (+9,0 [+2,1; +17,0]) và hết không đồng nhất | `Code/scripts/strata.py`, `Code/data/strata*.csv`; bài báo mục RQ4 và Bảng 3 (phụ lục); báo cáo chương 4, mục "Theo trạng thái xác nhận nhãn và nhóm chương trình"; `Evidence/claims.csv` E9 | Đã sửa (xếp là phân tích thăm dò) |
| T2 | Kiểm tra sự khác biệt giữa các nhóm chương trình | Cùng script: theo độ dài (ba phần), họ khuôn mẫu (riêng / chung), số kiểm thử thất bại, vị trí lỗi so với độ phủ. Sau Holm không có chênh lệch FailLoc − SemLoc nào khác nhau giữa các nhóm. Điểm thưởng LLM nặng hơn ở chương trình ngắn (p_Holm = 0,017). FailLoc thua ở Acc@1 chỉ trên 17 chương trình mà lỗi chỉ lộ qua độ phủ (CI chứa 0) | Như T1 | Đã sửa |
| T3 | Đối chiếu các phiên bản SemLoc | Phân biệt năm "phiên bản": bài v1, artifact `c1db564` (vẫn là commit mới nhất của kho gốc), log công bố, lần chạy lại của nhóm, bài v2. Bảng ba nguồn số trên cùng 50 chương trình dev. Đối chiếu từng phát hiện với v2: cơ chế ưu tiên dòng LLM vẫn còn và nay được mô tả trong phương pháp; đóng góp của bước phản thực tế nhỏ (khớp với nhóm); v2 có baseline một prompt ngang SemLoc ở Acc@1 (khớp RQ4). Ngày 24/12 đọc thêm mã xếp hạng v2 và phân rã lại trên kết quả công bố của 809 lỗi (`Code/scripts/semloc_v2_decompose.py`): ràng buộc không thêm gì ở Acc@1 khi đã có dòng LLM | `Reference/notes/semloc-versions.md`; bài báo Phụ lục "SemLoc versions" (Bảng 4); báo cáo Phụ lục "Các phiên bản SemLoc"; `Code/data/semloc_v2_reported.csv` | Đã làm (theo bài báo, mã và kết quả công bố của v2). Chạy v2 với lượt gọi mô hình mới và bộ SemBugs cần chi phí gọi mô hình, nhóm đã hết kinh phí, cần thầy hỗ trợ xin trường cấp |
| T4 | Xác lập tính mới | Matrix of Novelty: 14 chiều × 10 công trình gần nhất; với mỗi đóng góp C1–C6 ghi kế thừa gì, giải quyết hạn chế nào, mới ở đâu. Thêm phần giới hạn của tính mới, gồm chỗ chồng lấn với SemLoc v2, FuseFL và nghiên cứu đổi tên định danh | `Reference/novelty-matrix.md` | Đã sửa |

## 2. Yêu cầu chung của thông báo cuối kỳ [TB, mục 2 và 4]

| Yêu cầu | Nhóm đã làm | Ở đâu |
|---|---|---|
| Một bài báo chính thức, tránh nhiều bản có số mâu thuẫn | Bỏ khuôn IEEE và thư mục TMLR sinh tự động. Còn **một nguồn** `Paper/paper-en/`, khuôn TMLR (bản có tên, dùng cho thầy và arXiv). Bản ẩn danh cho OpenReview dựng từ cùng nguồn bằng `make -C Paper paper-anon`. Phần chính khoảng 12 trang, phụ lục sau tài liệu tham khảo. Sửa luôn lỗi phụ lục "Tolerant scoring" bị mất ở bản TMLR cũ | `Paper/paper.pdf`, `Paper/Makefile`, `Paper/make_arxiv.sh` |
| Báo cáo chi tiết hơn bài báo | Thêm mục phân tầng; đưa phụ lục (phiên bản SemLoc, nguyên văn prompt, quy trình duyệt nhãn) vào bản dựng (trước đây có tệp nhưng chưa được đưa vào); phần hướng dẫn tái hiện chuyển hẳn sang `Code/INSTALL.md` và `Code/REPRODUCE.md` | `Report/bao-cao.pdf`, `Report/` |
| Hồ sơ kiểm chứng (Evidence) | Bảng 19 khẳng định theo mẫu sáu cột, kiểm tự động bằng `check_evidence.py`; năm trạng thái; rà sáu điểm (cỡ mẫu, tách dữ liệu, nhãn, dữ liệu thiếu, thống kê, thống nhất số liệu) | `Evidence/` |
| Tài liệu tham khảo: chiến lược tìm, bảng so sánh, DOI | Đã có từ lần 2; bổ sung DOI hoặc arXiv cho các tài liệu thêm sau 07/12 (kiểm trên Crossref ngày 17/12/2026); sửa hai cảnh báo BibTeX | `Reference/README.md`, `Paper/references.bib` |
| INSTALL, REPRODUCE, Live/Replay | Tách `Code/INSTALL.md` (cấu hình, phiên bản, các bước, kiểm cài trên máy khác); `REPRODUCE.md` có chạy thử ví dụ nhỏ, tính lại từ dữ liệu đã lưu, chạy lại toàn bộ | `Code/INSTALL.md`, `Code/REPRODUCE.md` |
| Khai báo LLM: mô hình, cấu hình, prompt, số lượt gọi, chi phí | Bảng theo mô hình: vai trò, cấu hình, lượt gọi, token, chi phí; ghi rõ chi phí rà nhãn bằng Claude Fable 5.1 chưa tính | `AI_USAGE.md`, `Code/data/llm_spend.csv` |
| CONTRIBUTIONS, AI_USAGE, REVIEW_RESPONSE, Research | Tạo mới ở thư mục gốc | `CONTRIBUTIONS.md`, `AI_USAGE.md`, tệp này, `Research/BLUEPRINT.md` |
| README có đường dẫn trực tiếp tới từng sản phẩm | Cập nhật | `README.md` |

## 3. Đánh giá lần 1 [Đ1, checklist trước khi nộp]

| # | Nhận xét của thầy | Nhóm đã làm | Trạng thái |
|---|---|---|---|
| 1 | Lỗi phá hòa số thực (`score − 1.2` rồi so `==`) làm thổi phồng mọi số SemLoc−Bonus và phần phổ trong Shapley | So sánh hòa với dung sai 10⁻⁹, thêm test `test_float_noise_does_not_break_a_tie`, sinh lại mọi bảng. SemLoc−Bonus Acc@1 trên nhãn đã sửa nay 21,9 (khớp số thầy tính lại); câu "−10,7 điểm" được bỏ | Đã sửa |
| 2 | "Không có trong bài báo" nói quá; bài gốc có dòng "Fault-line prior only" ở Bảng 4 | Viết lại thành "liệt kê trong ablation, không mô tả trong phần phương pháp, không nêu độ lớn và việc không thể bị vượt"; bỏ chữ "undocumented"; nêu mâu thuẫn worst-case tie-breaking với mã | Đã sửa |
| 3 | C4 vượt dữ liệu (GPT-6 luna thua ở Acc@3) | C4 ghi "ở Acc@1"; bảng họ mô hình có CI; Evidence E17 ghi rõ GPT-6 luna | Đã sửa |
| 4 | README cũ khác bài báo; thiếu dấu trừ; 111 so với 112 nhãn; "71/100" | Mọi số là macro; README cập nhật theo `numbers.tex`; sửa dấu và cách trích 71% (27/38) | Đã sửa |
| 5 | Ablation ẩn tên kiểm thử | Làm cho FailLoc (ma trận 2×2 tên test × thông báo lỗi) và mốc không dùng LLM so khớp chữ giữa tên test và dòng mã | Đã làm cho FailLoc. Với SemLoc cần gọi mô hình lại (khoảng 26 USD), nhóm đã hết kinh phí, cần thầy hỗ trợ xin trường cấp; ghi trong Threats |
| 6 | Nhật ký tìm kiếm, sơ đồ lọc; thêm FuseFL, LLMAO, 2504.04372, 2510.20521, … | `Reference/notes/search-log.md` (583 → 402 → 12 bài), chạy lại bằng `lit_search.py`; thêm các công trình được gợi ý; một tệp `.bib` chung | Đã sửa |
| 7 | Mục triết lý khoảng một trang, gọi tên lập trường; tách đóng góp tài nguyên nhãn | Báo cáo mục 5.2 (Popper, Mayo, Occam/Easy over Hard, Shadish–Cook–Campbell, phân loại tái hiện của ACM); C2 tách riêng | Đã sửa |
| 8 | Mã mô hình chính xác, ngày truy cập, đường gọi | Bài báo, báo cáo và `AI_USAGE.md` ghi tên mô hình, thời gian chạy, cấu hình, số lượt gọi, chi phí. Mọi số tính lại được offline từ bộ đệm phát lại công khai | Đã sửa |
| 9 | Liên hệ tác giả SemLoc; giọng văn xây dựng | Thêm đoạn "What SemLoc gets right"; thay "overclaim/undocumented". Chưa liên hệ tác giả SemLoc | Một phần |
| 10 | DOI Zenodo; xóa đường dẫn tuyệt đối | DOI 10.5281/zenodo.24969419; không còn đường dẫn `/home/...` trong dữ liệu đã đưa lên git | Đã sửa |
| 11 | Khai báo AI, CRediT | `AI_USAGE.md`; CRediT trong bài báo; `CONTRIBUTIONS.md` | Đã sửa |
| 12 | Tái thực thi SemLoc không khớp log (Acc@3 44 so với 68) | Phát lại ràng buộc của tác giả không gọi LLM: 14/24 điểm chênh lệch đến từ bộ thực thi; log có 44 kiểm thử fail mà mã phát hành cho pass | Một phần: 10 điểm còn lại quy cho lần gọi LLM mới (Evidence E5) |

## 4. Đánh giá bản thảo TMLR [Đ2]

| Nhận xét | Nhóm đã làm | Trạng thái |
|---|---|---|
| Đổi khung cho người đọc học máy (năm bài học chung) | Bản nộp học phần giữ khung hiện tại để vừa 12 trang theo thông báo cuối kỳ. Việc đổi khung Mục I và tóm tắt theo năm bài học sẽ làm khi chuẩn bị gửi TMLR, sau khi thống nhất với thầy | Để vào bản gửi TMLR |
| Thu hẹp khẳng định ("none of the four additions we tried", "on the reviewed labels", "we recommend … as a baseline", "is designed to apply") | Đã sửa trong bài báo và báo cáo | Đã sửa |
| Kết quả trên tập nhãn đã kiểm chứng; Holm cho so sánh chính | `verified_strict` (101 chương trình test); `holm_main.csv` (8 so sánh); thêm phân tầng T1 | Đã sửa |
| Độ đo dung sai chuyển vào phụ lục | Phụ lục "Tolerant scoring" | Đã sửa |
| Chuyển khuôn TMLR, ẩn danh, phần chính khoảng 12 trang, Broader Impact | Khuôn TMLR một nguồn; bản ẩn danh tự kiểm không còn tên tác giả, tên tài khoản GitHub, Zenodo; có Broader Impact Statement | Đã sửa |
| SemLoc v2: đoạn và bảng đối chiếu | Như T3 | Đã sửa |
| Chạy gpt-oss-120b trên toàn tập test | gpt-oss-120b đã chạy trên tập con 50 chương trình, cùng mức với các mô hình phụ khác (Claude Sonnet 5.5, GPT-6 luna, …). Nhóm giữ vai trò mô hình phụ cho nó. Kết luận chính được giới hạn là "đo trên Gemini 3.8 Flash, kiểm độ bền trên sáu họ mô hình ở 48–50 chương trình" (ghi trong phần Threats; tóm tắt ghi phần lớn phân tích dùng một mô hình chính). Mọi số tính lại được từ bộ đệm phát lại mà không cần gọi mô hình | Giữ nguyên, có giải thích |
| Người duyệt nhãn đều là tác giả; mời người ngoài duyệt mù | Ghi rõ trong Threats và `Evidence/README.md` mục 3.3 | Một phần: cần người ngoài nhóm duyệt mù; nhóm sẽ mời khi chuẩn bị gửi TMLR |
| Hồ sơ OpenReview, đề xuất action editor | Chưa làm; theo thông báo, nhóm chưa nộp nơi nào khi chưa thống nhất với thầy | Chưa làm (chờ thầy) |

## 5. Việc còn thiếu tại thời điểm nộp lần 3

Các thực nghiệm cần gọi thêm mô hình chưa chạy vì nhóm đã hết kinh phí: ẩn tên kiểm thử khi chạy SemLoc, thêm lỗi thật từ dự án khác, chạy lại trên SemLoc v2 và SemBugs (`Research/BLUEPRINT.md`). Nhóm đã dùng hết kinh phí tự túc cho thực nghiệm: các lượt gọi mô hình đã chạy tương đương khoảng 225 USD theo giá API công khai (21 096 lượt gọi, xem `AI_USAGE.md`), và mỗi thực nghiệm thêm phải chạy lại mọi phương pháp ba lần. Phương pháp, mã và dữ liệu đã sẵn sàng. Nếu muốn tiếp tục các thực nghiệm này, nhóm kính mong thầy hỗ trợ xin trường cấp kinh phí.
