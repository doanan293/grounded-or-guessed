# Phân công và đóng góp thực tế (nhóm M9)

Đề tài 02-KH, *Grounded or Guessed: A Reproducibility Study of LLM-Based Semantic Fault Localization*.
Nhóm trưởng: **Doãn Văn An**, đầu mối liên hệ với giảng viên và người giữ kho mã.

Tệp này là nguồn duy nhất về phân công. `docs/phan-cong.md` chỉ trỏ về đây. Mục CRediT trong bài báo
(`Paper/paper-en/sections/availability.tex`) tóm tắt cùng nội dung theo thuật ngữ CRediT.

## 1. Đóng góp theo thành viên

Nhóm trưởng làm phần lớn khối lượng. Mỗi thành viên còn lại phụ trách chính một mảng. Sáu thành viên (trừ nhóm trưởng) duyệt nhãn.

| STT | Họ và tên | Phần việc |
|---|---|---|
| 1 | Doãn Văn An | • Nhóm trưởng: điều phối, liên hệ giảng viên, giữ kho mã<br>• Rà soát toàn bộ bài: duyệt mọi giải pháp, mã nguồn, thực nghiệm, số liệu và phần viết của các thành viên trước khi đưa vào báo cáo, bài báo và slide<br>• Hạ tầng gọi LLM và chạy thực nghiệm<br>• RQ1: tái hiện SemLoc, phát hiện điểm thưởng 1,2 cho dòng LLM đoán, kiểm tra bước vá thử và nhật ký chạy<br>• RQ4: phương pháp FailLoc, so sánh với SBFL, LLM-Direct và SemLoc, thí nghiệm loại bỏ tên test và thông báo lỗi<br>• RQ5: lỗi thật BugsInPy (31 lỗi), mã đổi tên định danh, sáu họ mô hình, CovGate, FailLoc+Verify<br>• Phân tích thất bại của SemLoc; đóng góp C1–C6; triết lý khoa học; mối đe dọa<br>• Viết báo cáo, bài báo arXiv; gói tái hiện<br>• Phân tích theo trạng thái nhãn và nhóm chương trình; đối chiếu các phiên bản SemLoc (12/2026)<br>• Thuyết trình slide 21–30: vì sao FailLoc thắng, RQ5, phân tích thất bại, đóng góp |
| 2 | Hoàng Trung Kiên | • Cùng làm chuẩn hóa nhãn bằng thực thi<br>• Cùng làm phương pháp FailLoc và các hướng bổ sung: FailLoc+Cov, FailLoc+Vote<br>• Thiết kế thực nghiệm: SemFault-250 (dev 50, test 200), các phương pháp so sánh, ba bộ nhãn, ba lần chạy<br>• Tổng hợp kết quả RQ1–RQ4: điểm thưởng của SemLoc, nhãn bị dời, phân rã Shapley, bảng so sánh<br>• Thuyết trình slide 11–20: chuẩn hóa nhãn, cải tiến, thực nghiệm, kết quả RQ1–RQ4 |
| 3 | Đỗ Xuân Tráng | • Bài toán định vị lỗi, độ đo Acc@k, ví dụ minh họa votes_apportion<br>• Phương pháp SBFL (Ochiai) và vì sao mọi dòng hòa điểm trên lỗi ngữ nghĩa<br>• Mô tả phương pháp SemLoc và phân rã Shapley<br>• Đặt năm câu hỏi nghiên cứu RQ1–RQ5<br>• Chỉ ra vấn đề của nhãn gốc: 56 nhãn nằm trên dòng trống, 65 chương trình không test fail nào chạy tới dòng nhãn<br>• Cùng làm tổng quan tài liệu<br>• Thuyết trình slide 1–10: cơ sở lý thuyết, câu hỏi nghiên cứu, vấn đề nhãn |
| 4 | Mai Văn Tùng | • Dựng slide bốn lần báo cáo tiến độ (lần 1–4) và slide bảo vệ 30 trang theo mẫu template-vi<br>• Chia nội dung từng lần báo cáo: lần 1 tái hiện SemLoc, lần 2 sửa nhãn và FailLoc, lần 3 so sánh chính, lần 4 độ bền và đóng góp<br>• Vẽ sơ đồ luồng phương pháp trên slide: SemLoc, SemLoc−Bonus, FailLoc, FailLoc+Cov, FailLoc+Vote, FailLoc+Verify<br>• Vẽ biểu đồ kết quả trên slide: bảng sáu phương pháp trên ba bộ nhãn, phân rã Shapley, BugsInPy, mã đổi tên, các họ mô hình<br>• Đối chiếu số liệu trên slide với dữ liệu thực nghiệm và báo cáo<br>• Viết ghi chú thuyết trình cho từng trang slide bảo vệ<br>• Cùng làm báo cáo, bài báo arXiv, gói tái hiện |
| 5 | Tạ Công Nam | • RQ2: kiểm chứng nhãn bằng thực thi (sửa nhỏ tại dòng nhãn rồi chạy lại test)<br>• Rà soát 250 nhãn gốc, phân loại nhãn bị dời: dòng trống, lệch một dòng, lỗi trải hai dòng<br>• Tổ chức vòng duyệt mù nhãn<br>• Phân tích kết quả trên ba bộ nhãn<br>• Cùng làm tái hiện SemLoc (RQ1) |
| 6 | Nguyễn Hoàng Hải | • Xây dựng bộ từ khóa tìm kiếm: định vị lỗi, SBFL, lỗi ngữ nghĩa<br>• Tổng quan tài liệu<br>• Phân tích ba bài báo được giao: SemLoc, EffiHolmes, sự cố + LLM |
| 7 | Nguyễn Đức Tùng | • Chạy ruff và pyrefly trên 250 chương trình, đối chiếu cảnh báo với dòng lỗi<br>• Kiểm tra số liệu trong báo cáo, bài báo và slide<br>• Cùng làm báo cáo, bài báo arXiv, gói tái hiện |

Giảng viên hướng dẫn: PGS.TS. Huỳnh Quyết Thắng. Mục CRediT trong bài báo ghi vai trò của từng người theo thuật ngữ CRediT.

## 2. Ghi chú cho người chấm

- Kho có một người commit (nhóm trưởng). Phần việc của các thành viên khác được gửi cho nhóm trưởng (tệp duyệt nhãn,
  kết quả chạy công cụ, slide) rồi đưa vào kho. Vì vậy lịch sử git không phản ánh phân công. Câu trả lời duyệt nhãn của từng người nằm ở
  `Paper/analysis/gt-review/duyet-lan-1-co-goi-y/` và `duyet-doc-lap/` (mỗi người một tệp).
- Thông báo cuối kỳ cho biết điểm cá nhân phụ thuộc mức đóng góp và khả năng giải trình phần việc mình làm. Mỗi thành viên
  chuẩn bị giải trình phần việc của mình và nắm được bài toán, phương pháp, kết quả chính và giới hạn.
