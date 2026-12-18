# Sử dụng công cụ AI (nhóm M9)

Tệp trả lời yêu cầu ở mục 2.3, 2.4 và 4 của thông báo cuối kỳ: công cụ AI nào được dùng, dùng vào việc gì, và nhóm kiểm tra
kết quả do AI hỗ trợ ra sao. Trong nghiên cứu này AI xuất hiện ở hai vai trò khác nhau, nên tệp tách làm hai phần.

- **Phần A:** AI là *công cụ hỗ trợ* nhóm làm việc (viết mã, đọc tài liệu, soạn văn bản).
- **Phần B:** LLM là *đối tượng thực nghiệm* (SemLoc, FailLoc và các mốc gọi LLM) và là *công cụ tạo nhãn* (rà trước nhãn).

## Phần A. AI làm công cụ hỗ trợ

| Công cụ | Dùng vào việc | Không dùng vào việc |
|---|---|---|
| Claude Code (Anthropic), trợ lý chính trong suốt dự án | Đọc mã SemLoc và tài liệu; viết mã phân tích trong `Code/src/flx` và `Code/scripts` theo TDD (test viết trước); chạy thực nghiệm; soạn bản nháp báo cáo, bài báo, slide; rà câu chữ; tra cứu thông tin thư mục | Quyết định kết luận khoa học; tạo số liệu (mọi số là macro sinh từ dữ liệu); duyệt nhãn trong vòng duyệt mù |

Nhóm trưởng duyệt mọi thay đổi trước khi đưa vào kho. Claude Code được dùng trong hầu hết phiên làm việc. Chỉ một phần commit có dòng `Co-Authored-By: Claude`, nên không thể dựa vào dòng này để biết commit nào có AI hỗ trợ.

### Cách nhóm kiểm tra kết quả do AI hỗ trợ

| Rủi ro | Cách kiểm |
|---|---|
| Mã sai mà vẫn chạy | Bộ kiểm thử pytest viết trước mã (296 test, `Code/tests/`); test riêng cho các lỗi từng gặp, ví dụ phá hòa số thực (`test_ranking.py::test_float_noise_does_not_break_a_tie`) |
| Số trong văn bản lệch dữ liệu | Không có số gõ tay: mọi số là macro sinh từ `Code/data/` (`make_numbers.py`); `lint_numbers.py` báo lỗi nếu có; `check_claims.py` so số trong các tệp markdown với macro; `Code/scripts/check_evidence.py` kiểm bảng bằng chứng |
| Kết quả không tái lập | `verify_regen.sh` sinh lại 514 tệp CSV, JSON, bảng, macro và so từng byte (lần chạy gần nhất: 17/12/2026, khớp hết) |
| Trích dẫn sai hoặc không có thật | Mọi mục trong `Paper/references.bib` được kiểm trên arXiv, Crossref, ACL Anthology hoặc trang nhà xuất bản (ghi ngày kiểm trong `Reference/notes/related-work.md`, `Reference/README.md`). Không trích bài nhóm chưa đọc |
| Khẳng định vượt dữ liệu | Rà soát theo bản đánh giá của thầy; điều kiện bác bỏ viết trước (H1–H3); phân biệt kết quả đã kiểm chứng và thăm dò (`Evidence/README.md`) |
| Kiểm độc lập | Thầy tính lại Bảng III, các khoảng tin cậy chính, bảng RQ1 và số nhãn trên dòng trống bằng script riêng (07/12/2026); tất cả khớp, trừ một lỗi phá hòa số thực đã sửa |

## Phần B. LLM là đối tượng thực nghiệm và công cụ tạo nhãn

### B1. Mô hình, cấu hình, số lượt gọi và chi phí

Lượt gọi chạy từ 08/11 đến 02/12/2026. Nhiệt độ đặt trong `Code/scripts/run_matrix.sh` (SemLoc) và `Code/src/flx/direct_cov.py` (FailLoc, LLM-Direct); bước phản thực tế của SemLoc giữ cấu hình của tác giả. Chi phí quy theo giá API công khai, kiểm trên trang chính thức của từng hãng ngày
12/12/2026 (`Code/data/llm_prices.csv`). gpt-oss-120b không có giá chính thức nên lấy khoảng giá trên OpenRouter. Nguồn:
`Code/data/llm_spend.csv`, sinh bởi `Code/scripts/llm_spend.py` từ nhật ký gọi.

| Mô hình | Vai trò | Cấu hình | Lượt gọi | Token vào / ra (triệu) | Chi phí (USD) |
|---|---|---|---|---|---|
| Gemini 3.8 Flash | Mô hình chính: SemLoc, FailLoc, LLM-Direct, propose-and-verify trên SemFault-250, BugsInPy, mã đổi tên | Mức suy luận mặc định; T = 0,8; 3 lần lặp | 13 914 | 18,45 / 50,86 | 204,57 |
| Claude Sonnet 5.5 | Họ mô hình (tập con 50 chương trình); vòng hai của bước sửa nhãn (570 lượt) | T = 0,8; 3 lần lặp | 1 448 | 2,83 / 0,67 | 12,33 |
| Claude Opus 5.5 | Vòng cuối của bước sửa nhãn, cho các nhãn nằm trên dòng trống | T = 0,8 (`Code/src/flx/verify_gt.py`) | 292 | 0,50 / 0,15 | 4,91 |
| GPT-6 luna | Vòng đầu của bước sửa nhãn (2 208 lượt); họ mô hình | T = 0,8; 3 lần lặp | 3 102 | 3,52 / 0,71 | 0,71 |
| DeepSeek V4.1 Flash | Họ mô hình | T = 0,8; 3 lần lặp | 627 | 0,91 / 0,99 | 0,73–1,46 |
| gpt-oss-120b (open-weight) | Họ mô hình | T = 0,8; 3 lần lặp | 813 | 1,16 / 0,59 | 0,12–0,85 |
| Gemini 3.5 Flash-Lite | Họ mô hình | T = 0,8; 3 lần lặp | 826 | 1,28 / 0,08 | 0,59 |
| Claude Sonnet 4.6 | Chạy lại SemLoc với chính mô hình của bài gốc (50 chương trình dev) | T = 0,8 | 74 | 0,18 / 0,03 | 1,01 |
| **Tổng** | | | **21 096** | **28,83 / 54,08** | **224,97–226,43** |
| Claude Fable 5.1 | Rà trước cả 250 nhãn (vòng 1 của bộ nhãn rà soát) | Mức suy luận cao | 250 nhận định (`Paper/analysis/gt-review/llm_verdicts*.json`) | Không có trong nhật ký gọi | **Chưa tính** vào tổng trên |

Theo phương pháp: propose-and-verify 93,28 USD, SemLoc 71,82–72,53, FailLoc 48,03–48,76, kiểm chứng nhãn 11,50
(`Code/data/llm_spend_methods.csv`).

### B2. Prompt

Prompt nằm trong mã và trong phụ lục báo cáo: FailLoc và biến thể có độ phủ (`Code/src/flx/direct_cov.py`), đề xuất bản sửa
(`Code/src/flx/verify_gt.py`, `Code/src/flx/pav.py`), SemLoc giữ nguyên prompt của tác giả (`Code/third_party/semloc/`).
Báo cáo tiểu luận chép nguyên văn ở Phụ lục "Các prompt".

### B3. Chế độ chạy trực tiếp (Live) và phát lại (Replay)

Mọi lượt gọi đi qua module `Code/src/flx/llm_gateway.py` của nhóm. Module này ghi nhật ký từng lượt gọi (`runs/llm_log.jsonl`) và lưu câu trả lời vào bộ
đệm theo khóa (mô hình, prompt, nhiệt độ, mã lượt chạy).

- **Replay:** `FLX_LLM_OFFLINE=1` chỉ đọc bộ đệm và không bao giờ gọi mạng. Bộ đệm và nhật ký nằm trong gói Zenodo
  ([doi:10.5281/zenodo.24969419](https://doi.org/10.5281/zenodo.24969419)), nên mọi số trong bài tính lại được mà không gọi mô hình.
- **Live:** đặt `FLX_LLM_BASE_URL` và `FLX_LLM_API_KEY` (xem `Code/.env.example`) theo API tương thích OpenAI của nhà cung cấp, rồi chạy với mã lượt chạy mới (`FLX_RUN_ID`).

Khóa API nằm trong `.env`, không đưa lên git. `Code/src/flx/secrets_scan.py` và `export_artifact.py` từ chối đóng gói khi phát hiện khóa
hoặc địa chỉ thư điện tử.

### B4. LLM trong việc tạo nhãn và cách kiểm

| Bước | LLM làm gì | Kiểm bằng gì |
|---|---|---|
| Bộ nhãn đã sửa | LLM đề xuất bản sửa nhỏ tại dòng nhãn: GPT-6 luna, rồi Claude Sonnet 5.5 cho dòng chưa kiểm chứng được, cuối cùng Claude Opus 5.5 cho nhãn trên dòng trống | **Kiểm thử quyết định**: chỉ nhận dòng khi bản sửa làm mọi kiểm thử đạt; LLM không chọn nhãn |
| Bộ nhãn đã rà soát | Claude Fable 5.1 rà trước 250 nhãn | 6 thành viên duyệt các nhãn bị dời hoặc nghi sai (có xem gợi ý). Vòng duyệt mù 60 chương trình: người duyệt chưa từng xem ca đó, không có gợi ý LLM. Đồng thuận và mức trùng với từng bộ nhãn công bố ở `Code/data/blind_review_summary.csv` |

Vì bộ nhãn rà soát có LLM gợi ý, kết quả chính được báo trên nhãn gốc và nhãn đã sửa; nhãn rà soát dùng để kiểm tra độ nhạy.
Vì vậy kết quả chính báo trên nhãn gốc và nhãn đã sửa; bộ rà soát chỉ dùng kiểm tra độ nhạy (`Evidence/README.md`, mục 3.3).
