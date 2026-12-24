# Chuẩn bị bảo vệ – nhóm M9

Tài liệu ôn chung cho cả 7 thành viên, đi theo 5 việc mục 6 của thông báo cuối kỳ. Mọi số dưới đây lấy từ `Paper/generated/numbers.tex` (tập test, Gemini 3.8 Flash, trung bình 3 lần chạy). Ai trình bày phần nào thì nói kỹ phần mình làm, ghi trong `CONTRIBUTIONS.md`.

## 1. Đóng góp quan trọng nhất và khác biệt với công trình gần nhất

- **Câu một dòng:** độ chính xác hạng 1 của SemLoc đến từ dòng LLM tự đoán, không đến từ bằng chứng thực thi. Một prompt chỉ gồm chương trình và các kiểm thử thất bại (FailLoc) định vị tốt hơn SemLoc.
- **Số chính (Acc@1):**

  | Bộ nhãn | SemLoc | FailLoc |
  |---|---|---|
  | Gốc | 36,8% | 44,2% |
  | Đã sửa | 53,9% | 64,2% |
  | Đã rà soát | 83,0% | 95,8% |

- **Khác SemLoc (v1, v2):** nhóm tách được phần "đoán" và phần "bằng chứng" bằng Mệnh đề 3.1 và phân rã Shapley, kiểm lại nhãn bằng thực thi, và lặp ba lần có khoảng tin cậy. SemLoc v2 cũng thấy một prompt đủ đầu vào ngang SemLoc ở Acc@1, khớp với kết quả của nhóm.
- **Khác FlexFL, FuseFL, AutoFL:** các bài đó không đo phần độ chính xác đến từ bằng chứng thực thi, chạy mỗi cấu hình một lần và dùng nhãn có sẵn. Bảng đối chiếu ở Chương 2 của báo cáo và phụ lục "Comparison with the closest LLM-based localization work" của bài báo.

## 2. Phương pháp trọng tâm: Mệnh đề 3.1 (báo cáo Chương 3; bài báo Proposition 1)

- SemLoc tính điểm $c(s)=\sigma(s)+1{,}2\cdot\mathbb 1[s=g]$. Điểm phổ $\sigma$ là Ochiai (không quá 1) nhân trọng số (không quá 1), nên $\sigma\le1$.
- Vì vậy dòng đoán luôn có điểm từ 1,2 trở lên, lớn hơn mọi dòng khác: **đứng hạng 1 bất kể kiểm thử ra sao.** Nhật ký gốc của tác giả cho thấy đúng như vậy: dòng đoán đứng hạng 1 ở 250/250 chương trình.
- **Hệ quả 3.1:** ở Acc@1, giá trị Shapley của phổ bằng đúng một nửa độ chính xác phổ tự đạt.
  - Nhãn gốc: 2 × 7,0 = 14,0%. Nhãn đã sửa: 2 × 11,0 ≈ 21,9%.
  - Có test kiểm cả hai: `Code/tests/test_prior_dominance.py`.
- **Thiết kế thực nghiệm:**
  - Chọn tham số trên dev, báo cáo trên test.
  - So sánh cặp trên cùng chương trình: McNemar và Wilcoxon.
  - Bootstrap theo cụm khuôn mẫu (10 000 lần lấy mẫu); hiệu chỉnh Holm.
  - Điều kiện bác bỏ được viết trước khi chạy trên test.

## 3. Trình diễn và tái tạo một kết quả (chạy từ `Code/`)

Một lệnh chạy cả ba bước, không gọi LLM, chưa đến 1 phút: **`scripts/demo.sh`**. Kết quả phải thấy: bảng Acc@1 44.0 / 63.7 / 95.0, `3 passed`, `replayed rankings equal the published ones: 5/5`. Bảng dưới là từng bước, dùng khi muốn giải thích lần lượt.

| Bước | Lệnh | Kết quả phải thấy |
|---|---|---|
| Chấm lại xếp hạng của FailLoc | `.venv/bin/flx-score data/rankings/direct_tests_test_gemini_r1.json` | Acc@1 44.0 / 63.7 / 95.0 |
| Phát lại FailLoc không cần mạng | `FLX_LLM_OFFLINE=1 .venv/bin/python scripts/run_direct_cov.py --programs <5 chương trình> --model gemini-3.8-flash-high --run-id direct_err_test_gemini_r1 --no-coverage` | `5/5 programs, 0 failed` |
| Kiểm mệnh đề | `uv run pytest -q tests/test_prior_dominance.py` | `3 passed` |
| Sinh lại toàn bộ (nếu còn thời gian) | `scripts/verify_regen.sh` | `OK: 515 files` |

Trước buổi bảo vệ: chạy thử `scripts/demo.sh` trên máy sẽ dùng, giải nén sẵn gói runs từ Zenodo (`Code/INSTALL.md` mục 4) và quay sẵn màn hình một lượt chạy để dự phòng.

## 4. Kết quả bất lợi và hạn chế (nói thẳng)

- **H3 bị bác:** thêm độ phủ không giúp FailLoc (FailLoc+Cov 60,5% so với FailLoc 64,2%, nhãn đã sửa).
- **FailLoc+Verify** và các bổ sung khác không vượt FailLoc.
- **Nhóm FailLoc thua:** các chương trình mà dòng lỗi chỉ lộ qua độ phủ (17 chương trình, khoảng tin cậy chứa 0).
- **Cách dùng ba bộ nhãn** (nếu thầy hỏi): kết luận chính đọc trên nhãn gốc và nhãn đã sửa (kiểm thử quyết định); nhãn rà soát chỉ dùng kiểm tra độ nhạy.
- **Trùng khuôn mẫu dev/test:** 21 chương trình test chung cụm với dev. Bỏ 21 chương trình này, FailLoc vẫn dẫn 11,1 điểm, khoảng tin cậy [5,9; 16,8] (nhãn đã sửa).
- **Tên kiểm thử:** đã ẩn tên khỏi FailLoc (giảm ít); thực nghiệm ẩn tên khỏi SemLoc cần gọi lại mô hình (khoảng 26 USD), đã lên kế hoạch; nhóm đã hết kinh phí. Một mô hình chính; sáu họ mô hình chỉ chạy trên 50 chương trình. Lỗi thật lấy từ một dự án.

## 5. Phương án phát triển sau học phần

`Research/BLUEPRINT.md`:
- ẩn tên kiểm thử cho cả hai phương pháp;
- thêm lỗi thật từ các dự án BugsInPy khác;
- chạy lại trên SemLoc v2 và bộ SemBugs;
- chấm điểm theo tập dòng sửa được.

Nhóm đã dùng hết kinh phí tự túc (khoảng 225 USD tiền gọi mô hình). Nếu muốn tiếp tục các thực nghiệm này, nhóm xin thầy hỗ trợ đề nghị trường cấp kinh phí. Nơi công bố dự kiến là TMLR, chỉ gửi sau khi thống nhất với thầy.

## 6. Câu hỏi thầy có thể hỏi

| Câu hỏi | Trả lời ngắn |
|---|---|
| SemLoc v2 còn dựa vào dòng LLM đoán không? | Còn. Nhóm đọc mã v2 và tính lại từ kết quả tác giả công bố (809 lỗi, 12 lượt chạy): riêng dòng LLM 80,8% Acc@1, thêm ràng buộc vẫn 80,8%. Nhóm chưa chạy v2 với lượt gọi LLM mới. |
| Tên kiểm thử có "lộ" dòng lỗi không? | So khớp chữ giữa tên test và dòng mã chỉ đạt Acc@1 0%, Acc@3 5,8%; ẩn tên khỏi FailLoc thì giảm ít. |
| FailLoc có nhớ benchmark không? | Đổi tên định danh (RQ5) không làm đổi kết luận. |
| Vì sao chạy lại SemLoc không khớp nhật ký? | Khoảng 14/24 điểm Acc@3 chênh có ngay khi dùng chính ràng buộc của tác giả; nhật ký có 44 test thất bại mà mã phát hành cho qua. |
| Điểm thưởng 1,2 có sai không? | Là một lựa chọn thiết kế. Chỗ vượt bằng chứng là gọi thứ hạng đó là "neo vào bằng chứng thực thi". |
| Chi phí? | 21 096 lượt gọi, khoảng 225 USD theo giá API công khai (`AI_USAGE.md`). |
| Dùng AI thế nào? | Claude Code hỗ trợ viết mã và văn bản; mọi số sinh tự động và có kiểm tra (`AI_USAGE.md`). |
