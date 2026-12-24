# SemLoc: các phiên bản và phiên bản nào nhóm kiểm toán

Tệp này trả lời yêu cầu "đối chiếu các phiên bản SemLoc" trong thông báo cuối kỳ (mục 3, nhóm M9). Tra ngày 17/12/2026.
Nguồn: trang arXiv 2603.29109 (v1 và v2, đọc toàn văn bản HTML), lịch sử commit của https://github.com/jerry729/SemLoc,
`Code/third_party/semloc/VENDORED.md`, và các tệp số liệu ghi ở cột "Nguồn".

## 1. Năm "phiên bản" cần phân biệt

| # | Phiên bản | Ngày | Nội dung | Nhóm dùng thế nào |
|---|---|---|---|---|
| P1 | Bài báo v1, arXiv 2603.29109v1 | 31/03/2026 | SemFault-250 (250 chương trình Python), Claude Sonnet 4.6 và Gemini 2.5 Pro ở T = 0; 0,3; 0,8; SemLoc 42,8 / 68,0 / 76,8 (Acc@1/3/5, Claude T = 0,8); không có kiểm định thống kê | Đối tượng kiểm toán chính (RQ1) |
| P2 | Artifact trên GitHub, commit `c1db564` | 02/04/2026 | Mã SemLoc, SemFault-250, log và điểm của mọi cấu hình đã công bố | Vendored nguyên trạng vào `Code/third_party/semloc/` (08/11/2026). Đến 17/12/2026, `main` của kho gốc vẫn là `c1db564`, không có commit mới |
| P3 | Log công bố trong P2 | 31/03/2026 | Điểm từng dòng của 13 cấu hình | Tính lại 13 cấu hình khớp chính xác (`Code/data/rq1_audit.csv`) |
| P4 | Chạy lại của nhóm bằng mã P2 | 11–12/2026 | Hai cách: phát lại ràng buộc của tác giả với mã thực thi P2 (*replay*) và gọi LLM mới (*rerun*), trên 50 chương trình dev | `Code/data/rq1_rerun_gap.csv` |
| P5 | Bài báo v2, arXiv 2603.29109v2 | 27/10/2026 | Bộ mới SemBugs (809 lỗi thật, 750 dự án GitHub, từ CTSSB-1M) và 33 chương trình QuixBugs; bỏ SemFault-250 và BugsInPy; GPT-5.5, gpt-oss-120b, Qwen3.8-27B, Qwen3.8-Flash; có McNemar và bootstrap; artifact trên Zenodo 10.5281/zenodo.23119381 | Đọc bài (17/12) và mã xếp hạng, chấm điểm (24/12/2026; `semloc-artifact_v2.zip`, md5 f0395370f051308bb7e3b7a314e3df08); chưa chạy lại với lượt gọi LLM mới |

Tiêu đề trên trang arXiv không đổi giữa v1 và v2. Tiêu đề trong PDF v2 đổi thành "SemLoc: Turning Free-Form LLM Reasoning into
Executable and Verifiable Semantic Constraints". Năm tác giả giữ nguyên.

## 2. Ba con số trên cùng 50 chương trình dev (P3, P4)

| Nguồn | Kiểm thử fail | Acc@1 | Acc@3 | Acc@5 | Bỏ điểm thưởng: Acc@1 / Acc@3 |
|---|---|---|---|---|---|
| Log công bố (P3) | 219 | 36,0 | 68,0 | 78,0 | 26,0 / 60,0 |
| Replay: ràng buộc của tác giả, thực thi bằng mã P2 | 175 | 36,0 | 54,0 | 66,0 | 14,0 / 42,0 |
| Rerun: gọi LLM mới, mã P2 | 175 | 32,0 | 44,0 | 58,0 | 10,0 / 32,0 |

Nguồn: `Code/data/rq1_rerun_gap.csv` (`scripts/rq1_rerun_gap.py`, không gọi LLM với replay). Log công bố có 44 lượt kiểm thử fail mà mã P2
cho pass (28 chương trình; 24 ca "did not raise"). Khoảng 14 trong 24 điểm Acc@3 chênh lệch giữa log và rerun đã có ngay khi chỉ
thay bộ thực thi (replay). Log công bố vì vậy nhiều khả năng được tạo trên một phiên bản chương trình cũ hơn bản đã phát hành. Phần còn lại đến từ lần gọi LLM mới.

## 3. Phát hiện của nhóm còn đúng với v2 không

| Phát hiện của nhóm (trên P1–P4) | Trong v2 (P5) | Kết luận |
|---|---|---|
| Điểm thưởng 1,2 cho dòng LLM đoán, lớn hơn mọi điểm phổ, nên dòng đoán luôn hạng 1 (250/250 chương trình) | Không còn chữ "prior" hay "bonus". Thay vào đó, xếp hạng ba tầng được nêu rõ trong phần phương pháp: dòng đã xác minh, rồi dòng ứng viên của LLM (tối đa 5), rồi bằng chứng từ ràng buộc. Hàng "SemLoc candidate lines" (chỉ dùng ứng viên của LLM) cho 80,8 / 91,3 / 92,7, so với SemLoc đầy đủ 81,4 / 91,5 / 93,4 | **Cơ chế vẫn còn, nhưng nay được mô tả trong phương pháp.** Lời phê bình "không mô tả trong phần phương pháp" chỉ đúng với v1. Theo số của chính v2, gần như toàn bộ độ chính xác đến từ ứng viên của LLM |
| Bước phản thực tế (CF) không đổi thứ hạng nào trong log v1 nhưng tốn 42% lượt gọi | v2 báo CF tăng Acc@1 từ 80,8 lên 81,4 (+0,6 điểm). v1 từng báo +12,0 điểm (30,8 → 42,8) dựa trên một lượt chạy riêng | **Khớp hướng:** đóng góp của CF nhỏ. Con số +12,0 của v1 không lặp lại ở v2 |
| v1 tuyên bố phá hòa "worst-case", mã P2 sắp xếp ổn định theo thứ tự dòng | v2 viết "Tied lines take the worst rank of their group" | **Đã sửa trong mã v2:** `experiments/evaluate.py`, hàm `worst_case_ranks`, cho cả nhóm hòa hạng cuối nhóm |
| Delta debugging được chấm theo "hạng 1" nên đạt 38%; chấm công bằng thì 0% | v2 báo DD 1,9 / 6,7 / 12,0 | **Đã sửa trong mã v2:** `experiments/paper/paper_artifacts.py`, hàm `dd_ranks`, lấy hạng bằng cỡ tập tối thiểu nếu tập chứa dòng lỗi |
| Một prompt có kiểm thử thất bại (FailLoc) thắng SemLoc ở Acc@1 | v2 có baseline "w/o semantic indexing" (một lượt gọi nhận mọi đầu vào của SemLoc): 82,0 so với 81,4 ở Acc@1, không có ý nghĩa ở mọi mô hình; ở Acc@5 baseline hơn (96,0 so với 93,4), có ý nghĩa ở ba mô hình | **Củng cố kết luận RQ4** trên dữ liệu khác và mô hình khác. Một prompt đầy đủ đầu vào ít nhất ngang SemLoc |
| 112/250 nhãn của SemFault-250 bị dời khi rà soát (56 trên dòng trống) | v2 không dùng SemFault-250; SemBugs lấy hàm lỗi và hàm đã sửa nguyên văn từ commit sửa lỗi | **Không áp dụng.** Bộ nhãn SemFault-250-repaired và SemFault-250-reviewed vẫn có giá trị cho ai dùng SemFault-250 (v1, artifact P2) |
| Hai lỗi của bộ chạy BugsInPy (xếp hạng dòng đoán thay vì dòng sửa; bytecode cũ sau bản vá) | v2 bỏ BugsInPy | **Không áp dụng** cho v2 |

### Phân rã trên kết quả công bố của v2 (24/12/2026, không gọi LLM)

Xếp hạng ba tầng nằm ở `src/semloc/ranking.py`, hàm `rankings` (P: dòng đã xác minh, L: dòng LLM đề xuất, S: bằng chứng ràng buộc).
Điểm thưởng 1,2 vẫn còn trong `spectrum.apply_fault_line_prior` nhưng bị trừ ra trước khi xếp hạng cuối. `Code/scripts/semloc_v2_decompose.py` dựng lại
thứ hạng từ dữ liệu thô của 12 lượt chạy trên 809 lỗi SemBugs; 29 124 thứ hạng trùng hết với `expected/eval/per_program.csv`.

| | Chỉ L | Chỉ S | L rồi S (SemLoc không có CF) | Shapley L / S |
|---|---|---|---|---|
| Acc@1 | 80,8 | 32,2 | 80,8 | 64,7 / 16,1 |
| Acc@3 | 91,3 | 58,6 | 91,3 | 62,0 / 29,3 |
| Acc@5 | 92,7 | 65,1 | 93,4 | 60,5 / 32,8 |

Ở Acc@1, thêm ràng buộc vào dòng LLM không đổi kết quả, và phần Shapley của ràng buộc bằng một nửa độ chính xác nó tự đạt, đúng như Hệ quả
3.1 trên v1. Phân rã này không gồm bước phản thực tế (CF nâng Acc@1 lên 81,4).

## 4. Cách ghi trong bài báo và báo cáo

- Mọi số của nhóm là về P1–P4. Tóm tắt, phần Threats và Data availability ghi "SemLoc v1 (31/03/2026), artifact commit `c1db564`".
- Bảng ở mục 3 được đưa vào phụ lục bài báo (`Paper/paper-en/sections/appendix.tex`, bảng "SemLoc versions") và phụ lục báo cáo (`Report/chapters/phu-luc.tex`, mục "Các phiên bản SemLoc").
- Hướng tiếp theo (cần kinh phí API để gọi mô hình): chạy SemLoc v2 trên SemFault-250 và FailLoc trên một mẫu SemBugs.
  Việc này ghi trong `Research/BLUEPRINT.md`.
