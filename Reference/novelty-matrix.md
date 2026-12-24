# Bảng đối chiếu tính mới (Matrix of Novelty)

Bảng trả lời mục 2.1 của thông báo cuối kỳ: đề xuất của nhóm **kế thừa** gì, **giải quyết hạn chế** nào của công trình trước,
và **đóng góp mới** ở đâu. Khóa trong ngoặc là khóa BibTeX trong `Paper/references.bib`. Tra cứu và cách chọn tài liệu:
`notes/search-log.md`, `notes/keywords.md`, bảng so sánh đầy đủ: `notes/related-work.md`.

## 1. Ma trận: công trình gần nhất × các chiều của nghiên cứu

✓ = có; ◐ = có một phần; — = không có; ? = nhóm chưa kiểm điểm này trong bài đó (không suy đoán). Cột cuối là nghiên cứu này.
Các ô về công trình khác lấy từ ghi chú đọc bài của nhóm (`notes/related-work.md`, `notes/notes-semloc.md`, `notes/semloc-versions.md`).

| Chiều | SemLoc v1 (yang2026semloc) | SemLoc v2 (cùng arXiv, 27/10/2026) | FuseFL (widyasari2024fusefl) | AutoFL (kang2024autofl) | FlexFL (xu2025flexfl) | Agentless (xia2024agentless) | Localizability (haroon2026localizability) | LLM-FL empirical (xiao2026empirical) | Pearson et al. (pearson2017) | Label errors (northcutt2021labels) | **Nhóm M9** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Định vị cấp dòng | ✓ | ✓ | ✓ | — (hàm) | — (hàm) | ◐ (dòng sau khi thu hẹp) | ✓ | ✓ | ✓ | — | ✓ |
| Dùng thực thi (kiểm thử, độ phủ, vi phạm ràng buộc) | ✓ | ✓ | ✓ (kết quả SBFL, kết quả kiểm thử) | ✓ (gọi công cụ) | ✓ (gợi ý SBFL) | ◐ (tái hiện lỗi) | ? | — | ✓ | — | ✓ |
| Tính lại số công bố từ artifact của người khác | — | — | — | — | — | — | — | — | — | — | **✓ (13 cấu hình)** |
| Tách đóng góp "LLM tự đoán" khỏi "bằng chứng thực thi" | ◐ (ablation tổng) | ◐ (hàng "candidate lines") | — | — | — | — | — | — | — | — | **✓ (Shapley theo chương trình, CI theo cụm)** |
| Mốc một prompt có kiểm thử thất bại, so chi phí | — | ◐ (một prompt có mọi đầu vào, không so chi phí) | ◐ (so tổ hợp đầu vào, không so pipeline) | — | — | ✓ (tinh thần "đơn giản trước") | — | ◐ (so kiểu prompt) | — | — | **✓ (FailLoc, token/chương trình)** |
| Ablation từng tín hiệu (tên kiểm thử, thông báo lỗi, độ phủ) | ◐ (theo vùng ràng buộc) | ◐ | ✓ | — | — | — | — | ✓ (ngữ cảnh) | — | — | ✓ |
| Kiểm tra nhãn của benchmark bằng thực thi | — | — | — | — | — | — | — | — | — | ◐ (ML, xác nhận bằng người, không bằng thực thi) | **✓ (oracle thực thi + duyệt mù)** |
| Kiểm cách chấm (phá hòa, mẫu số, cách tính DD) | ◐ (nêu quy tắc phá hòa) | ◐ (nêu quy tắc phá hòa) | — | — | — | — | — | — | ✓ | — | ✓ |
| Kiểm thử có làm được trọng tài vị trí lỗi không | ◐ (bước phản thực tế) | ◐ | — | — | — | ◐ (chọn bản vá bằng kiểm thử) | — | — | — | — | **✓ (cơ chế: bản sửa qua mọi kiểm thử ở dòng không lỗi)** |
| Biến đổi giữ ngữ nghĩa (đổi tên) | — | — | — | — | — | — | ✓ (quy mô lớn) | — | — | — | ◐ (một mô hình) |
| Lỗi thật | ◐ (7 lỗi) | ✓ (809 lỗi) | — (mã sinh viên) | ✓ | ✓ | ✓ | ? | ✓ | ✓ | — | ◐ (31 lỗi, 1 dự án) |
| Nhiều họ mô hình | ◐ (2) | ✓ (4) | ? | ? | ? | ? | ? | ? | — | — | ✓ (6, tập con) |
| Kiểm định thống kê, CI, hiệu chỉnh đa so sánh | — | ✓ (McNemar, bootstrap) | ? | ? | ? | ? | ? | ? | ? | ? | ✓ (CI theo cụm, McNemar, Holm) |
| Gói tái hiện có bộ đệm LLM phát lại | ◐ (log, không có bộ đệm) | ◐ (Zenodo, chưa kiểm nội dung) | ? | ? | ? | ? | ? | ? | — | — | ✓ (Zenodo, phát lại offline, sinh lại từng byte) |

Hàng in đậm ở cột cuối là chỗ chưa công trình nào trong danh sách làm. Hàng ◐ ở cột cuối là giới hạn của nhóm, ghi ở mục 3.

## 2. Kế thừa, hạn chế được giải quyết và đóng góp mới, theo từng đóng góp

| Đóng góp | Kế thừa | Hạn chế của công trình trước mà đóng góp giải quyết | Điểm mới |
|---|---|---|---|
| **C1. Kiểm toán tái hiện SemLoc** (RQ1) | Pipeline, benchmark, log và mã của SemLoc; cách tính Acc@k và SBFL (jones2002, abreu2009); phân loại tái hiện của ACM (acm2020badging) | Bài SemLoc v1 không nêu độ lớn điểm thưởng 1,2 và việc nó luôn thắng phổ vi phạm; tuyên bố phá hòa xấu nhất nhưng mã phá hòa theo thứ tự dòng; DD được chấm theo "hạng 1"; log không tái tạo được bằng mã phát hành | Tính lại 13 cấu hình; chỉ ra bằng phép tính rằng hạng 1 là dòng đoán ở 250/250 chương trình; tách 14/24 điểm chênh lệch tái thực thi về bộ thực thi (nhiều khả năng log được tạo trên phiên bản chương trình cũ hơn); tìm hai lỗi bộ chạy BugsInPy |
| **C2. Tài nguyên nhãn SemFault-250-repaired và -reviewed** (RQ2) | Ý tưởng lỗi nhãn làm đổi thứ hạng (northcutt2021labels); plausible patch (qi2015kali, smith2015cure); benchmark yếu (aleithan2024swebenchplus, yu2025utboost) | Nhãn dòng lỗi của SemFault-250 chưa từng được kiểm; các nghiên cứu lỗi nhãn trước làm cho phân loại ảnh, không cho định vị lỗi | Oracle thực thi (LLM chỉ đề xuất bản sửa, kiểm thử quyết định); duyệt mù có phân công cố định trong mã; phân tích theo trạng thái nhãn cho thấy lợi thế Acc@1 phụ thuộc nhãn đã kiểm chứng hay chưa |
| **C3. Phân rã "bằng chứng hay phỏng đoán"** (RQ3) | Giá trị Shapley; ablation của SemLoc; bootstrap theo cụm | Ablation tổng của SemLoc (bỏ cả khối) không cho biết phần nào của độ chính xác đến từ LLM và phần nào từ thực thi, và không có CI | Phân rã theo từng chương trình, ở mọi k, kèm CI theo cụm khuôn mẫu; đóng gói thành hàm dùng lại (`flx.decompose`) cho mọi hệ "LLM đề xuất, bằng chứng xếp hạng". SemLoc v2 nay mô tả tầng ứng viên LLM trong phương pháp; phép phân rã đo được tầng đó đóng góp bao nhiêu |
| **C4. FailLoc làm mốc và ablation tín hiệu** (RQ4) | Easy over Hard (fu2017easy), Agentless (xia2024agentless); FuseFL so tổ hợp đầu vào; thực tiễn dán lỗi cho trợ lý AI (stackoverflow2025, xiao2024devgpt) | Các pipeline LLM-FL phức tạp không so với cách làm đơn giản mà lập trình viên đang dùng, và không báo chi phí | Một prompt cố định có kiểm thử thất bại thắng SemLoc ở Acc@1 trên ba bộ nhãn với khoảng 1/7 chi phí; ma trận 2×2 tên kiểm thử × thông báo lỗi; độ phủ không giúp. SemLoc v2 độc lập báo một kết quả cùng hướng trên dữ liệu khác |
| **C5. Kết quả âm tính có cơ chế** (RQ5) | Plausible patch trong APR; propose-and-verify | Chưa ai đo kiểm thử có xác nhận được *vị trí* lỗi không | Bản sửa nhỏ làm mọi kiểm thử đạt ở 23,3% lần thử tại dòng không lỗi (dev, nhãn rà soát); giải thích vì sao CovGate, propose-and-verify, biểu quyết, phân tích tĩnh không thu hẹp khoảng cách |
| **C6. Bảng kiểm bảy mục và gói tái hiện** | Pearson et al. về cách đánh giá FL; BetterBench; Arcuri và Briand về kiểm định | Đánh giá LLM-FL hiện nay thiếu một quy trình kiểm cách chấm, nhãn và mốc | Bảng kiểm áp dụng được cho bài LLM-FL khác; mọi số là macro sinh từ dữ liệu; phát lại offline từ bộ đệm |

## 3. Giới hạn của tính mới (tự đánh giá)

- **Đối tượng hẹp:** kiểm toán một công cụ (SemLoc v1) trên một benchmark chính. Phân rã C3 đã làm trên SemLoc v1 và trên kết quả công bố của SemLoc v2; áp dụng cho hệ khác (ví dụ AutoFL) là việc tiếp theo.
- **Chồng lấn với SemLoc v2:** v2 ra sau khi nhóm bắt đầu. Nó công bố một baseline một prompt ngang SemLoc ở Acc@1. Điểm mới của C4 vì vậy không nằm ở việc "có baseline một prompt" mà ở: kiểm thử thất bại là tín hiệu (ablation), so chi phí, và mốc thắng trên lỗi thật. Xem `notes/semloc-versions.md`.
- **Đổi tên định danh** đã được haroon2026localizability làm ở quy mô lớn hơn; thí nghiệm của nhóm chỉ là kiểm tra độ bền, không phải đóng góp.
- **FuseFL** đã so tổ hợp đầu vào (kết quả SBFL, kết quả kiểm thử, mô tả mã) trên mã sinh viên. Điểm khác của nhóm là đặt mốc đó cạnh một pipeline nhiều bước và đo chi phí, không phải bản thân ý tưởng đưa kiểm thử vào prompt.
