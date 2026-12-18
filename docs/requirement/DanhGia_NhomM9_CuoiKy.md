# Tự đánh giá cuối kỳ – nhóm M9, Grounded or Guessed (đề tài 02-KH)

Nhóm tự đánh giá theo thang 8 tiêu chí trong thông báo cuối kỳ (`IT5440_Thong_bao_KH.pdf`, mục 5), cập nhật ngày 18/12/2026, cho bản nộp lần 3 (tag `IT5440-R3-20261220`). Điểm trong tệp là điểm nhóm *dự kiến*; điểm chính thức do thầy chấm. Phần giải trình theo từng góp ý của thầy nằm ở `REVIEW_RESPONSE.md`.

## 1. Bảng điểm dự kiến

| # | Tiêu chí (thông báo cuối kỳ) | Tối đa | Dự kiến | Căn cứ chính |
|---|---|---|---|---|
| 1 | Tổng quan, khoảng trống nghiên cứu và tính mới | 1,0 | 0,9 | Nhật ký tìm kiếm (từ khóa, chuỗi truy vấn arXiv và OpenAlex, tiêu chí chọn); 50 tài liệu tham khảo; ma trận tính mới C1–C6 (`Reference/novelty-matrix.md`); bảng đối chiếu với 7 công trình gần nhất (báo cáo Chương 2, bài báo Phụ lục "Comparison…"); đối chiếu SemLoc v1 và v2 |
| 2 | Phát biểu bài toán và câu hỏi nghiên cứu | 1,0 | 0,95 | Mục "Phát biểu bài toán" có định nghĩa hình thức (bộ định vị, hạng, Acc@k, chênh lệch cặp); 5 RQ; giả thuyết H1–H3 có điều kiện bác bỏ viết trước khi chạy trên tập test |
| 3 | Phương pháp, mô hình toán học, thuật toán và tính đúng | 2,5 | 2,35 | Mệnh đề 3.1 (dòng đoán luôn đứng hạng 1, đặc trưng hóa Acc@k) và Hệ quả 3.1 (dạng đóng của phân rã Shapley), có chứng minh và test; phân rã Shapley theo chương trình kèm độ phức tạp; FailLoc, CovGate, FailLoc+Verify định nghĩa bằng công thức; lỗi phá hòa số thực đã sửa và có test |
| 4 | Thiết kế thực nghiệm, phân tích và kiểm định khoa học | 1,5 | 1,4 | Chia dev/test; lặp 3 lần; McNemar, Wilcoxon, bootstrap theo cụm khuôn mẫu, Holm; phân tích theo trạng thái nhãn và nhóm chương trình (kiểm định hoán vị); phân tích độ nhạy bỏ 21 chương trình test chung cụm với dev; ablation tín hiệu, đổi tên, lỗi thật, sáu họ mô hình |
| 5 | Chất lượng công cụ và khả năng tái lập | 1,5 | 1,5 | `Code/INSTALL.md`, `Code/REPRODUCE.md`; chế độ Replay/Live; Docker; 296 test; `verify_regen.sh` sinh lại 514 tệp giống từng byte; gói dữ liệu trên Zenodo (DOI 10.5281/zenodo.24969419) có SHA-256 |
| 6 | Chất lượng bài báo khoa học | 1,0 | 0,95 | Một bản chính theo khuôn TMLR: 12 trang phần chính, 24 trang tổng; bản ẩn danh dựng từ cùng nguồn; Broader Impact, Data availability, khai báo dùng AI, CRediT |
| 7 | Tính toàn vẹn và khả năng truy xuất bằng chứng | 0,5 | 0,5 | Mọi số trong bài và báo cáo là macro sinh từ `Code/data`; `lint_numbers.py` (0 số gõ tay); `Evidence/claims.csv` và `CLAIMS.md` (19 khẳng định, kiểm tự động); `check_claims.py` |
| 8 | Năng lực bảo vệ và giải trình khoa học của cá nhân | 1,0 | 0,95 | Slide bảo vệ 33 trang có trang phân tích theo tầng, đối chiếu SemLoc v2 và trang trình diễn (`scripts/demo.sh`); tài liệu ôn chung `Presentation/chuan-bi-bao-ve.md` theo 5 việc mục 6; phân công chi tiết theo người trong `CONTRIBUTIONS.md`; điểm từng người do thầy đánh giá khi bảo vệ |
| | **Tổng** | **10,0** | **9,5** | |

## 2. Việc đã làm theo từng tiêu chí

### Tiêu chí 1. Tổng quan, khoảng trống và tính mới (0,9/1,0)
- Báo cáo Chương 2 có bộ từ khóa, chuỗi truy vấn và số kết quả trên arXiv và OpenAlex (08/12/2026), cùng tiêu chí chọn tài liệu.
- Bảng đối chiếu AutoFL, FlexFL, FuseFL, Wu và cộng sự, LLMAO, FaR-Loc, SemLoc và nhóm M9 theo 5 trục: đơn vị, tín hiệu, tách đóng góp, số lần lặp, kiểm tra nhãn. Bảng có trong báo cáo, và từ ngày 18/12 có thêm trong phụ lục bài báo.
- Ba khoảng trống nêu rõ:
  - chưa có công trình nào đo phần độ chính xác đến từ bằng chứng thực thi;
  - kết quả SemLoc đến từ một lần chạy, chấm lạc quan, trên nhãn chưa kiểm tra;
  - chưa ai so với cách làm đơn giản là một prompt có kiểm thử thất bại.
- `Reference/novelty-matrix.md` đặt mỗi đóng góp C1–C6 cạnh công trình gần nhất. `Reference/notes/semloc-versions.md` đối chiếu SemLoc v1 với v2.
- **Rủi ro trừ điểm:** SemLoc v2 cũng thấy một prompt đủ đầu vào ngang SemLoc ở Acc@1, nên phần tính mới của C4 chồng một phần với v2. Nhóm đã ghi rõ điều này.

### Tiêu chí 2. Bài toán và câu hỏi nghiên cứu (0,95/1,0)
- Mục mới "Phát biểu bài toán" (báo cáo, Chương 1) định nghĩa:
  - bộ định vị $M$, hạng $\mathrm{rank}_p(M)$ với hạng trung bình khi hòa, Acc@k trên tập chương trình cố định;
  - ba phần của bài toán: đo lại, phân rã, so sánh cặp.
- RQ1–RQ5 gắn với từng phần. H1–H3 có điều kiện bác bỏ viết trước khi chạy trên tập test, và nhóm báo cáo cả giả thuyết bị bác (H3).

### Tiêu chí 3. Phương pháp, mô hình toán học và tính đúng (2,35/2,5)
- **Mệnh đề 3.1** (báo cáo Chương 3; bài báo Proposition 1, chứng minh ở phụ lục):
  - mọi điểm phổ của SemLoc nằm trong $[0,1]$, nên với điểm thưởng $\beta=1{,}2$ dòng LLM đoán luôn đứng hạng 1, chặt, bất kể kiểm thử;
  - SemLoc trúng ở Acc@k khi và chỉ khi dòng nhãn là dòng đoán, hoặc nằm trong $k-1$ dòng có điểm phổ cao nhất còn lại.
- **Hệ quả 3.1:** ở Acc@1, $\phi_{\text{phổ}}=\tfrac12 v(\{\text{phổ}\})$. Kiểm trên dữ liệu: $2\times7{,}0=14{,}0\%$ (nhãn gốc) và $2\times11{,}0\approx21{,}9\%$ (nhãn đã sửa).
- **Kiểm chứng bằng máy:** `Code/tests/test_prior_dominance.py` thử trên 2 000 vectơ điểm ngẫu nhiên và trên mọi dòng của `rq_decomposition.csv`.
- **Phân rã Shapley:** chính xác, theo từng chương trình, nên có khoảng tin cậy bootstrap. Độ phức tạp $O(2^n L\log L)$ cho mỗi chương trình, $n\le4$.
- **FailLoc, FailLoc+Cov, CovGate (có công thức), FailLoc+Verify:** định nghĩa rõ; tham số chọn trên dev.
- **Tính đúng của cách chấm:**
  - lỗi phá hòa số thực do thầy chỉ ra đã sửa (dung sai $10^{-9}$, có test), và mọi bảng đã sinh lại;
  - phá hòa trong mã SemLoc trái với bài báo, đã ghi rõ.
- **Rủi ro trừ điểm:** FailLoc là phương pháp đơn giản, nên phần mới về thuật toán ít. Nhóm coi đó là chủ đích: đây là mốc mà mọi quy trình phức tạp phải thắng.

### Tiêu chí 4. Thiết kế thực nghiệm và kiểm định (1,4/1,5)
- **Thiết kế:**
  - dev 50 / test 200 chương trình; tham số chỉ chọn trên dev;
  - ba lần chạy cho mỗi cấu hình; so sánh cặp trên cùng chương trình;
  - ba bộ nhãn (gốc, đã sửa, đã rà soát), cộng tập con nhãn kiểm chứng chặt.
- **Kiểm định:**
  - McNemar (bản chính xác khi số ca bất đồng nhỏ), Wilcoxon kèm $r_{rb}$;
  - bootstrap theo cụm khuôn mẫu, 10 000 lần lấy mẫu;
  - Holm cho các so sánh chính và cho họ 44 kiểm định đồng nhất.
- **Phân tích theo tầng** (yêu cầu riêng của M9): theo trạng thái nhãn, nguồn nhãn rà soát, vị trí dòng lỗi so với độ phủ, họ khuôn mẫu, số kiểm thử thất bại, độ dài chương trình (`Code/data/strata.csv`, `strata_heterogeneity.csv`).
- **Mới (18/12): độ nhạy theo trùng khuôn mẫu.** Bỏ 21 chương trình test chung cụm với dev, FailLoc vẫn dẫn SemLoc ở Acc@1:

  | Bộ nhãn | Số chương trình còn lại | FailLoc − SemLoc (điểm) | Khoảng tin cậy |
  |---|---|---|---|
  | Gốc | 179 | +7,6 | [3,2; 12,7] |
  | Đã sửa | 169 | +11,1 | [5,9; 16,8] |
  | Đã rà soát | 179 | +13,4 | [8,5; 18,8] |

- **Độ bền:** ablation tên test và thông báo lỗi; mốc so khớp chữ (Acc@1 0%); đổi tên định danh; 31 lỗi thật BugsInPy; sáu họ mô hình trên tập con 50 chương trình.
- **Rủi ro trừ điểm:** một mô hình chính; tập con nhiều họ mô hình nhỏ; thực nghiệm ẩn tên kiểm thử cho SemLoc là thực nghiệm mới cần gọi lại mô hình, đã lên kế hoạch; nhóm đã hết kinh phí, cần thầy hỗ trợ xin trường cấp.

### Tiêu chí 5. Công cụ và tái lập (1,5/1,5)
- **Hướng dẫn và gói chạy:**
  - `Code/INSTALL.md`: yêu cầu, cài đặt, ba bước kiểm tra nhanh, SHA-256 của hai gói Zenodo;
  - `Code/REPRODUCE.md`: cách sinh lại từng RQ.
- **Chế độ chạy:** Replay (`FLX_LLM_OFFLINE=1`, không gọi mạng) và Live; Docker chạy được trên máy sạch.
- **Kiểm chứng (chạy lại ngày 18/12/2026):**
  - 296 test qua;
  - `verify_regen.sh` sinh lại 514 tệp CSV, JSON, bảng và macro giống từng byte.

### Tiêu chí 6. Bài báo (0,95/1,0)
- **Một bản chính:** `Paper/paper.pdf`, khuôn TMLR `[preprint]`, 12 trang phần chính, 24 trang tổng. Bản ẩn danh (`make -C Paper paper-anon`) dựng từ cùng nguồn và có kiểm tra không lộ tên.
- **Nội dung mới:** mệnh đề và hệ quả, phụ lục chứng minh, bảng đối chiếu công trình liên quan, phân tích độ nhạy theo khuôn mẫu.
- **Phần đi kèm:** Broader Impact, Data availability, khai báo dùng AI, CRediT.
- **Rủi ro trừ điểm:** phần mở đầu chưa viết lại hoàn toàn theo khung TMLR như góp ý ngày 11/12.

### Tiêu chí 7. Toàn vẹn và truy xuất bằng chứng (0,5/0,5)
- Không có số gõ tay trong bài báo và báo cáo: `lint_numbers.py` báo 0.
- `Evidence/claims.csv` nối mỗi khẳng định với tệp dữ liệu và macro. `check_evidence.py` kiểm 19 khẳng định, `check_claims.py` kiểm 79 khẳng định; tất cả khớp.
- `AI_USAGE.md` khai báo mô hình, số lượt gọi và chi phí. `CONTRIBUTIONS.md` ghi phân công.

### Tiêu chí 8. Bảo vệ và giải trình cá nhân (0,95/1,0)
- `Presentation/chuan-bi-bao-ve.md` đi theo đúng 5 việc mục 6:
  - đóng góp chính và khác biệt với công trình gần nhất;
  - Mệnh đề 3.1 và thiết kế thực nghiệm;
  - các lệnh trình diễn và tái tạo kết quả;
  - kết quả bất lợi;
  - phương án phát triển.

  Kèm bảng câu hỏi thầy có thể hỏi.
- Mỗi thành viên giải trình phần việc của mình theo `CONTRIBUTIONS.md`.

## 3. Việc chưa thực hiện được và lý do

- **Các thực nghiệm cần gọi thêm mô hình chưa chạy vì nhóm đã hết kinh phí:**
  - ẩn tên kiểm thử khi chạy SemLoc;
  - thêm lỗi thật từ dự án khác;
  - chạy lại trên SemLoc v2 và bộ SemBugs.

  Nhóm đã dùng hết kinh phí tự túc cho thực nghiệm: các lượt gọi mô hình đã chạy tương đương khoảng 225 USD theo giá API công khai (21 096 lượt gọi, xem `AI_USAGE.md`), và mỗi thực nghiệm thêm phải chạy lại mọi phương pháp ba lần. Phương pháp, mã và dữ liệu đã sẵn sàng. Nếu muốn tiếp tục các thực nghiệm này, nhóm kính mong thầy hỗ trợ xin trường cấp kinh phí.
- **Gửi bài:** nhóm chưa đăng arXiv và chưa nộp TMLR. Theo thông báo, nhóm chờ thống nhất với thầy.
