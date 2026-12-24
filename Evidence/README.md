# Hồ sơ kiểm chứng kết quả khoa học (Evidence)

Thư mục này trả lời mục 2.5 của thông báo cuối kỳ. Nó gồm ba tệp:

| Tệp | Nội dung |
|---|---|
| [`CLAIMS.md`](CLAIMS.md) | Bảng đối chiếu theo mẫu của thầy: mỗi khẳng định chính của bài báo, kèm bảng/hình (số bảng và số trang trong `Paper/paper.pdf`), dữ liệu nguồn, chương trình tái lập, trạng thái kiểm chứng và giá trị sinh từ dữ liệu. Sinh tự động, không sửa tay |
| [`claims.csv`](claims.csv) | Nguồn của bảng trên: khẳng định, tên macro số liệu, nhãn bảng/hình, tệp dữ liệu, script |
| `README.md` (tệp này) | Cách đọc trạng thái, cách tự kiểm lại, và phần rà soát các điểm thầy yêu cầu |

Dữ liệu nằm trong `Code/data/` (đã đưa lên git). Đầu ra các lượt chạy, nhật ký gọi LLM và bộ đệm phát lại nằm trên Zenodo,
[doi:10.5281/zenodo.24969419](https://doi.org/10.5281/zenodo.24969419), kèm mã SHA-256 từng tệp (xem `Code/REPRODUCE.md`).

## 1. Tự kiểm lại

```bash
cd Code
.venv/bin/python scripts/check_evidence.py    # mọi macro, bảng/hình, tệp dữ liệu, script của claims.csv có thật; ghi CLAIMS.md
scripts/verify_regen.sh                       # (cần gói Zenodo giải nén trong Code/) sinh lại mọi CSV, bảng, macro, so từng byte
make -C ../Paper check                        # dựng báo cáo và bài báo; lỗi nếu còn tham chiếu thiếu hoặc số gõ tay
```

Mọi con số trong bài báo và báo cáo là macro sinh từ `Code/data/` (`Code/scripts/make_numbers.py`). `lint_numbers.py`
báo lỗi nếu có số thập phân hay phần trăm gõ tay. Vì vậy bài báo, báo cáo và bảng này luôn dùng cùng một bộ số.

## 2. Năm trạng thái

Thông báo yêu cầu phân biệt kết quả đã thực hiện, đã tái kiểm chứng, thăm dò, giả thuyết và công việc dự kiến. Nhóm dùng:

| Trạng thái | Nghĩa | Ví dụ |
|---|---|---|
| **Đã kiểm chứng** | Chạy thật; số sinh lại từng byte từ dữ liệu đã lưu (`verify_regen.sh`); kiểm định và điều kiện bác bỏ viết trước khi xem kết quả test | E1–E4, E6–E8, E10–E18 |
| **Kiểm chứng một phần** | Số tái lập được, nhưng một phần nguyên nhân hoặc một phần nguồn chưa kiểm | E5 (10/24 điểm chênh lệch còn lại cần chạy lại SemLoc bằng Claude Sonnet 4.6 mới tách được nguyên nhân, cần kinh phí API), E19 (đã đọc mã xếp hạng v2 và dựng lại thứ hạng từ kết quả công bố; chưa chạy v2 với lượt gọi LLM mới) |
| **Thăm dò (đã tái lập)** | Chạy thật, tái lập được, nhưng phân tích đặt ra **sau** khi có kết quả nên không dùng để khẳng định | E9 (phân tầng theo trạng thái nhãn và nhóm chương trình, thêm ngày 17/12/2026); độ đo dung sai (phụ lục bài báo) |
| **Giả thuyết** | Lời giải thích chưa được kiểm bằng thực nghiệm riêng | Nhật ký công bố của SemLoc được tạo trên một phiên bản benchmark cũ hơn (dựa trên 44 kiểm thử fail khác nhau, chưa có xác nhận của tác giả) |
| **Dự kiến** | Cần gọi thêm mô hình; nhóm đã hết kinh phí, cần thầy hỗ trợ xin trường cấp; ghi ở `Research/BLUEPRINT.md` | Ẩn tên kiểm thử cho SemLoc; thêm lỗi thật từ các dự án BugsInPy khác |

Giá trị của nhóm có thầy tính lại độc lập ngày 07/12/2026 (bản đánh giá lần 1, mục "Kiểm tra tính trung thực"): Bảng III
trên ba bộ nhãn, các chênh lệch FailLoc − SemLoc và khoảng tin cậy, chi phí token, số nhãn trên dòng trống, bảng RQ1 từ log
gốc. Tất cả khớp đến 0,1 điểm, trừ một lỗi phá hòa số thực mà thầy phát hiện. Nhóm đã sửa lỗi đó, thêm test đơn vị
(`Code/tests/test_ranking.py::test_float_noise_does_not_break_a_tie`) và sinh lại mọi bảng liên quan.

## 3. Rà soát theo các điểm thầy yêu cầu

### 3.1. Kích thước mẫu và đơn vị quan sát độc lập

- **SemFault-250:** 250 chương trình, chia cố định 50 dev / 200 test, phân tầng theo nhãn lỗi, seed 20261108 (`Code/src/flx/split.py`, `Code/data/split.json`). Bộ nhãn đã sửa giữ 190 chương trình test (bỏ chương trình không kiểm chứng được và nhãn trên dòng trống).
- **Đơn vị quan sát là chương trình,** không phải lượt chạy. Ba lần lặp mỗi cấu hình được lấy trung bình theo chương trình *trước* khi lấy mẫu lại (`flx.stats.paired_diff_ci`; có test chứng minh nhân bản một lần lặp không làm hẹp khoảng tin cậy).
- **Chương trình không độc lập hoàn toàn:** nhiều chương trình sinh từ cùng khuôn mẫu. Nhóm gom cụm theo Jaccard 4-gram ≥ 0,8 (`Code/data/semfault_templates.csv`; 162 cụm trên 200 chương trình test) và mọi khoảng tin cậy bootstrap lấy mẫu lại **cả cụm**.
- **Lỗi thật:** 31 lỗi youtube-dl (BugsInPy), một dự án. **So sánh nhiều họ mô hình:** tập con 50 chương trình (48 chương trình có nhãn đã sửa). Cả hai mẫu nhỏ, đã ghi trong Threats.

### 3.2. Phân tách dữ liệu phát triển, hiệu chỉnh và kiểm tra

- Mọi tham số được chọn trên dev: lưới CovGate (`Code/data/rq_gt_sensitivity.csv`) và lưới 32 điểm của propose-and-verify (`Code/data/pav_dev_grid.csv`, `pav_params.json`). Số báo cáo là trên test.
- SemLoc và FailLoc không có tham số được hiệu chỉnh trên test.
- **Điểm yếu tự phát hiện:** phép chia theo chương trình, không theo cụm. 6 cụm khuôn mẫu có mặt ở cả dev và test, gồm 21 chương trình test và 7 chương trình dev. Rò rỉ này chỉ có thể *có lợi* cho các phương pháp hiệu chỉnh trên dev (CovGate, propose-and-verify, biểu quyết). Các phương pháp đó vẫn không vượt FailLoc, nên kết luận âm tính không bị ảnh hưởng. Nếu chia lại theo cụm, cần chạy lại phần hiệu chỉnh; việc này ghi trong `Research/BLUEPRINT.md`.

### 3.3. Tính hợp lệ và tính độc lập của nhãn tham chiếu

| Bộ nhãn | Ai tạo | Độc lập với phương pháp được đánh giá? |
|---|---|---|
| Gốc (SemFault-250) | Tác giả SemLoc | Độc lập với nhóm; 112/250 nhãn bị dời khi rà soát |
| Đã sửa (*repaired*) | LLM đề xuất bản sửa nhỏ, **kiểm thử quyết định** | Không dùng câu trả lời của phương pháp nào. Nhưng phụ thuộc bộ kiểm thử, mà FailLoc cũng đọc kiểm thử thất bại |
| Đã rà soát (*reviewed*) | LLM rà trước cả 250 nhãn, 6 thành viên duyệt có xem gợi ý | **Không độc lập:** LLM gợi ý nhãn, người duyệt là tác giả. Chỉ dùng làm kiểm tra độ nhạy |
| Duyệt mù (60 chương trình) | 2 thành viên chưa từng xem ca đó, không có gợi ý LLM | Độc lập với gợi ý LLM; nhưng người duyệt vẫn là tác giả |

Kết quả chính được báo trên bộ gốc và bộ đã sửa. Phân tích mới E9 cho thấy kết luận phụ thuộc trạng thái nhãn: trên 89 chương
trình có nhãn chưa kiểm chứng, lợi thế Acc@1 của FailLoc gần 0 vì cả hai phương pháp đều trượt các nhãn nhiều khả năng sai. Vì
vậy nhóm báo thêm kết quả trên tập con 101 nhãn được thực thi xác nhận hoặc dời (`verified_strict`).

### 3.4. Dữ liệu thiếu, timeout, lỗi hạ tầng và trường hợp bị loại

- **Lỗi gọi LLM:** SemLoc gốc nuốt lỗi gọi LLM rồi chạy tiếp. Nhóm thêm `flx.run_health`: một lượt chạy chỉ được dùng khi mọi lượt gọi kết thúc thành công và không có bản vá phản thực tế nào ở trạng thái lỗi. Cả 101/101 lượt chạy trong `Code/data/runs.csv` đều hoàn tất và khỏe. Lượt gọi lỗi được chạy lại có ghi nhật ký (`Code/scripts/rerun_failloc_errors.sh`, `apply_error_reruns.sh`).
- **Mẫu số cố định:** chương trình không có kết quả được tính là trượt, không bị loại khỏi mẫu số. Cách chấm gốc của SemLoc bỏ chương trình không chạy được khỏi mẫu số. Ví dụ, cấu hình Gemini không có bước phản thực tế trong log công bố chỉ có 214/250 chương trình; nhóm báo cả hai cách chấm (Bảng RQ1).
- **Trường hợp bị loại, có quy tắc viết trước:** 11 chương trình không kiểm chứng được nhãn (bộ đã sửa); nhãn đã sửa rơi vào dòng trống; 36/120 câu trả lời duyệt mù dẫn lại tệp duyệt cũ (quy tắc loại nằm trong `Code/scripts/blind_review.py` trước khi có câu trả lời).
- **Timeout thực thi:** khi đo độ phủ, mã SemLoc gốc biến timeout 30 giây thành "kiểm thử fail, không phủ dòng nào". Nhóm chạy lại một lần cho trường hợp đó để tải máy không làm đổi kết quả, và ghi số kiểm thử vẫn rỗng sau lần thử lại (`n_empty_coverage`, `Code/src/flx/coverage.py`). Khi kiểm chứng nhãn, mỗi lần chạy kiểm thử có giới hạn 120 giây; quá giờ thì bản sửa bị coi là không qua (`Code/src/flx/verify_gt.py`). Bộ chạy BugsInPy có giới hạn 3 600 giây mỗi lỗi; nhóm đã sửa hai lỗi của bộ chạy gốc (`Code/src/flx/bip_score.py`, `bip_run.py`).

### 3.5. Khoảng tin cậy, độ lớn hiệu ứng, lấy mẫu lại, độ phân giải và hiệu chỉnh đa so sánh

| Kiểm định | Cấu hình | Độ phân giải | Hiệu chỉnh đa so sánh |
|---|---|---|---|
| Bootstrap theo cụm (CI 95%) | 10 000 lần lấy mẫu, seed 20261108, percentile | Biên CI xác định tới 1/10 000 phân vị; thầy chạy lại với seed khác thì biên lệch tối đa 0,1 điểm | CI để báo độ lớn, không dùng làm kiểm định |
| McNemar cặp | Nhị thức chính xác khi b + c < 25 | Chính xác, không giới hạn bởi số lần lấy mẫu | Holm trên 8 so sánh chính FailLoc–SemLoc (`Code/data/holm_main.csv`); dùng p lớn nhất trong 3 lần lặp |
| Wilcoxon cặp trên nghịch đảo hạng | `scipy.stats.wilcoxon`, kèm độ lớn hiệu ứng rank-biserial | Theo mặc định của scipy (chính xác với mẫu nhỏ không có hạng trùng, còn lại xấp xỉ chuẩn) | Báo kèm, không dùng để kết luận |
| Hoán vị đồng nhất (E9) | 9 999 hoán vị, theo cụm khi nhóm trùng cụm | p nhỏ nhất đạt được = 10⁻⁴ | Holm trên cả 44 kiểm định của `strata_heterogeneity.csv` |

Độ lớn hiệu ứng được báo bằng chênh lệch điểm phần trăm kèm CI theo cụm (bảng chính) và rank-biserial (`rq2_ours.csv`).

### 3.6. Sự thống nhất số liệu giữa các phiên bản tài liệu

- Một nguồn số duy nhất: `Paper/generated/numbers.tex` (tiếng Anh) và `numbers-vi.tex` (tiếng Việt, cùng tên macro). Bài báo, báo cáo, tệp đóng góp (`Paper/analysis/contributions.md`, kiểm bằng `check_claims.py`) và bảng này đều đọc từ đó.
- **Một bài báo chính thức:** `Paper/paper.pdf` (khuôn TMLR, bản có tên). Bản IEEE trước đây đã bỏ. Bản ẩn danh `make -C Paper paper-anon` dựng từ cùng nguồn.
- Các chỗ không thống nhất thầy đã chỉ ra (README cũ, C4, dấu trừ, 111/112 nhãn) đã sửa; chi tiết ở `REVIEW_RESPONSE.md`.
- Slide bảo vệ đọc số từ `numbers-vi.tex` khi dựng (`Presentation/build/build_deck.py`).
