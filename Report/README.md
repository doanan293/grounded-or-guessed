# Báo cáo tiểu luận (Report)

- **Bản PDF:** [`bao-cao.pdf`](bao-cao.pdf)
- **Bản nguồn (XeLaTeX):** `main.tex`, các chương trong `chapters/`, phần đầu trong `frontmatter/`, hình vẽ TikZ trong `figures/`
- **Dựng lại:** `make -C Report` (hoặc `make -C Paper vi`)

Bảng, hình và số liệu dùng chung với bài báo, lấy từ `../Paper/generated/` (sinh từ `Code/data/`). Tài liệu tham khảo cũng dùng chung,
lấy từ `../Paper/references.bib`. Nhờ vậy báo cáo và bài báo không thể lệch số.

| Nội dung (mục 2.3 của thông báo) | Ở đâu |
|---|---|
| Quá trình hình thành ý tưởng, lựa chọn phương pháp | Chương 1, Chương 3 |
| Cơ sở lý thuyết, định nghĩa, mô hình toán học, thuật toán | Chương 2 |
| Tổ chức thực nghiệm, xây dựng công cụ | Chương 3, Chương 4, Phụ lục |
| Kết quả, kết quả âm, giả thuyết bị bác bỏ | Chương 4, Chương 5 |
| Phân công, đóng góp | [`../CONTRIBUTIONS.md`](../CONTRIBUTIONS.md) |
| Sử dụng công cụ AI | Trang "Cam kết về tính trung thực", [`../AI_USAGE.md`](../AI_USAGE.md) |
