# Đề xuất nghiên cứu tiếp theo (Research Blueprint), nhóm M9

## 1. Kết quả kế thừa
- Bộ phân tích tái lập: chấm điểm, bootstrap theo cụm, Holm, phân rã Shapley (`Code/`).
- Ba bộ nhãn SemFault-250 và quy trình kiểm chứng nhãn bằng thực thi.
- FailLoc làm mốc so sánh; bộ đệm phát lại các lượt gọi LLM (Zenodo).

## 2. Hạn chế cần giải quyết
- Ảnh hưởng của tên kiểm thử mới đo trên FailLoc; với SemLoc cần chạy lại mô hình (mục 5).
- Lỗi thật mới có ở một dự án; thêm dự án cần kinh phí API (mục 5).

## 3. Câu hỏi nghiên cứu tiếp theo
- Khi ẩn tên kiểm thử khỏi cả hai phương pháp, FailLoc còn hơn SemLoc không?
- FailLoc có hơn SemLoc v2 trên bộ SemBugs không? (Phân rã dòng LLM và ràng buộc đã lặp lại trên kết quả công bố của v2.)

## 4. Phương pháp dự kiến
- Chấm điểm theo tập dòng sửa được, thay cho một dòng nhãn duy nhất.

## 5. Thực nghiệm bổ sung (cần trường cấp kinh phí để gọi mô hình)
- Chạy SemLoc với tên kiểm thử bị ẩn.
- Thêm lỗi thật từ các dự án BugsInPy khác.
- Chạy FailLoc trên một mẫu SemBugs, so với SemLoc v2.

## 6. Nơi công bố dự kiến
- TMLR, theo gợi ý của thầy. Chỉ gửi bài sau khi thống nhất với thầy.

## 7. Kế hoạch
- Tháng 1–2/2027: các thực nghiệm ở mục 5, nếu được trường cấp kinh phí.
- Tháng 3/2027: hoàn thiện bài, trao đổi với thầy trước khi gửi.

Các thực nghiệm ở mục 5 chưa chạy vì nhóm đã hết kinh phí. Nhóm đã dùng hết kinh phí tự túc cho thực nghiệm: các lượt gọi mô hình đã chạy tương đương khoảng 225 USD theo giá API công khai (21 096 lượt gọi, xem `AI_USAGE.md`), và mỗi thực nghiệm thêm phải chạy lại mọi phương pháp ba lần. Phương pháp, mã và dữ liệu đã sẵn sàng. Nếu muốn tiếp tục các thực nghiệm này, nhóm kính mong thầy hỗ trợ xin trường cấp kinh phí.
