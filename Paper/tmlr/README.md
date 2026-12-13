# Bản nộp TMLR (tiếng Anh, ẩn danh)

Ba bản báo cáo của nhóm M9, mỗi bản một thư mục:

| Bản | Thư mục | Ngôn ngữ | Tên tác giả | Dùng để |
|---|---|---|---|---|
| arXiv | `Paper/paper-en` | Anh | Có | Đăng arXiv (cs.SE) |
| Báo cáo | `Paper/vi` | Việt | Có | Nộp thầy (môn học) |
| TMLR | `Paper/tmlr` (thư mục này) | Anh | **Không** (ẩn danh) | Nộp TMLR qua OpenReview |

TMLR không thu phí. Nhóm không nộp ICMLSC và không nộp song song nơi nào có kỷ yếu.

Trạng thái (12/12/2026): **đã có khuôn TMLR và bản dựng ẩn danh chạy được** (`make -C Paper tmlr`, 21 trang, không lỗi tham chiếu).
**Phần chính nằm trong 12 trang** (tài liệu tham khảo bắt đầu ở trang 12). Để đạt mức đó, `make_sections.py` chuyển sang phụ lục
các bảng và hình phụ (danh sách `APPENDIX`, gồm 13 bảng và hình) và đặt Data Availability, Models, Use of AI Tools sau tài liệu tham khảo.
Đã làm theo file thầy (không gọi LLM): thu hẹp khẳng định (mục 5), thêm kết quả trên nhãn đã kiểm chứng (`verified_strict`, 101 chương trình của tập test) và hiệu chỉnh Holm (`Code/scripts/holm_main.py`), ghi "tất cả người duyệt là tác giả", thêm Broader Impact (`broader.tex`). Chưa làm: đổi khung Mục I/II cho người đọc học máy, độ đo dung sai sang phụ lục, SemLoc v2, thư cho tác giả SemLoc, hồ sơ OpenReview.

- `main.tex`: khuôn TMLR (`tmlr.sty`, `tmlr.bst` tải từ https://github.com/JmlrOrg/tmlr-style-file, giấy phép Apache-2.0, xem `LICENSE-tmlr-style`).
- `make_sections.py`: sinh `sections/*.tex` từ `Paper/paper-en/sections`, chỉ bỏ phần lộ danh tính (nhận xét "first author",
  đường dẫn GitHub và DOI Zenodo, mục CRediT) và dừng nếu còn sót tên hay URL. Chỉ sửa nội dung ở `paper-en/sections`, rồi chạy lại.
- Khi được nhận, đổi `\usepackage{tmlr}` thành `\usepackage[accepted]{tmlr}`; để đăng arXiv có tên, dùng `[preprint]`.

## Việc không tốn chi phí (không gọi LLM)

1. Đổi khung Mục I, tóm tắt, Mục II cho người đọc học máy (mục 4 của file thầy).
2. Thu hẹp các khẳng định vượt bằng chứng (mục 5): "none of the four additions we tried closes the gap",
   "on the reviewed labels", "we recommend … as a baseline", "is designed to apply".
3. Báo thêm kết quả trên tập 125 nhãn đã kiểm chứng (tính lại từ bộ đệm, không gọi mô hình).
4. Hiệu chỉnh Holm cho các so sánh chính (Bảng IV, VI).
5. Chuyển độ đo dung sai vào phụ lục.
6. Đọc SemLoc v2, thêm đoạn và bảng đối chiếu trong phụ lục; gửi bản thảo cho tác giả SemLoc.
7. Chuyển sang khuôn TMLR; phần chính khoảng 12 trang, phần còn lại vào phụ lục sau tài liệu tham khảo.
8. Ẩn danh: bỏ tên, đơn vị, GitHub, Zenodo, CRediT; dùng kho mã ẩn danh; bỏ tên tài khoản trong khai báo AI.
9. Thêm Broader Impact Statement; viết lại khai báo dùng LLM không nêu tên người.
10. Tạo hồ sơ OpenReview cho cả tám tác giả; đề xuất action editor.
11. Ghi trong Threats rằng người duyệt nhãn đều là tác giả.

## Không làm (tốn chi phí gọi LLM)

Chạy lại cấu hình chính qua API, chạy toàn tập test bằng gpt-oss-120b, minh họa phân rã trên hệ khác. Với điểm
"một mô hình chính", ghi giới hạn này trong tóm tắt.

## Quy tắc TMLR cần nhớ

- Bản nộp không được trỏ tới bản arXiv có tên tác giả; phản biện được dặn không tìm preprint.
- Đăng arXiv lúc nào cũng được.
- Tệp bổ sung: PDF hoặc ZIP tối đa 100 MB, phải ẩn danh.
- Mốc dự kiến theo thầy: nộp khoảng 10/01/2027.
