# Bài báo

| Nguồn | Bản chính thức | Nội dung |
|---|---|---|
| `paper-en/` | [`paper.pdf`](paper.pdf) | Bài báo tiếng Anh, khuôn TMLR (tùy chọn `preprint`, có tên tác giả). Phần chính khoảng 12 trang, phụ lục sau tài liệu tham khảo |

Mỗi sản phẩm chỉ có **một nguồn**. Từ 17/12/2026 bản IEEE và thư mục `tmlr/` sinh tự động đã bị bỏ, để không tồn tại hai bản
có số liệu khác nhau. Bản ẩn danh (dùng khi nộp OpenReview) dựng từ cùng nguồn `paper-en/`.

| Lệnh (từ thư mục gốc) | Kết quả |
|---|---|
| `make -C Paper paper` | `paper.pdf` |
| `make -C Paper paper-anon` | `paper-en/main-anon.pdf`; báo lỗi nếu bản PDF còn tên thành viên, tên tài khoản GitHub hoặc Zenodo |
| `make -C Paper vi` | báo cáo `Report/bao-cao.pdf` (nguồn trong `Report/`) |
| `make -C Paper check` | dựng cả hai bản; báo lỗi nếu còn trích dẫn hoặc tham chiếu chưa định nghĩa, hoặc còn số gõ tay |
| `make -C Paper arxiv` | gói nguồn cho arXiv (`make_arxiv.sh`). Chưa đăng khi chưa thống nhất với giảng viên |

Mọi con số là macro trong `generated/numbers.tex` (tiếng Anh) và `generated/numbers-vi.tex` (tiếng Việt), sinh từ `Code/data/`
bởi `Code/scripts/make_numbers.py`. Các bảng nằm trong `generated/` và `generated/vi/`, sinh bởi `Code/scripts/make_tables.py`.
`analysis/` chứa ghi chú đóng góp, phân tích thất bại và câu trả lời duyệt nhãn của từng thành viên.

Slide (bốn lần báo cáo tiến độ và bảo vệ) nằm trong `../Presentation/`.
