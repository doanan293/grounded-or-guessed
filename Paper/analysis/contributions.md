# Đóng góp, triết lý khoa học và giới hạn (cập nhật Phase 5)

Mọi con số dưới đây là một macro trong `docs/report/generated/numbers-vi.tex` (sinh từ `data/` bởi `scripts/make_numbers.py`); tên macro ghi trong ngoặc vuông ngay sau số. Kiểm tra lại: `python scripts/check_claims.py docs/analysis/contributions.md`.

**Câu đóng góp (spec §8, tiêu chí 1):** Nhóm tái hiện độc lập SemLoc và chỉ ra rằng hạng 1 của nó là dòng LLM tự đoán theo một lựa chọn thiết kế mà phần phương pháp không mô tả (bài báo chỉ nêu "fault-line prior" trong bảng ablation); gần một nửa nhãn của bộ dữ liệu không trỏ đúng dòng lỗi (nhóm công bố hai bộ nhãn mới); một prompt duy nhất có kiểm thử thất bại — gần với cách nhiều lập trình viên đang làm — thắng quy trình nhiều bước và rẻ hơn khoảng bảy lần; và mọi cách thêm phức tạp mà nhóm thử, cùng phân tích tĩnh, không thêm được gì, vì kiểm thử đủ để gợi ý vị trí lỗi nhưng quá yếu để chứng minh nó.

## 1. Đóng góp

### C1 (RQ1). Kiểm toán tái hiện SemLoc
- **Khẳng định.** Cả 13 cấu hình công bố tính lại khớp từ nhật ký, nhưng các con số phụ thuộc vào những lựa chọn cài đặt chưa được mô tả đầy đủ: điểm thưởng cho dòng đoán, cách phá hòa (mã trái với bài báo), mẫu số, cách chấm gỡ lỗi chia đôi. Bước vá thử chiếm 42 [`\CostCfSharePct`]% lượt gọi LLM nhưng không đổi thứ hạng nào.
- **Cách chấm:** gỡ lỗi chia đôi 38,0 [`\RqOneDdAuthorAllAccOne`] theo mã chấm của tác giả, 0,0 [`\RqOneDdFairAllAccOne`] khi chấm công bằng; SBFL Acc@5 30,4 [`\RqOneSbflOchiaiAuthorAllAccFive`] so với 48,0 [`\RqOneSbflOchiaiFairAllAccFive`]; hai lỗi của bộ chạy BugsInPy.
- **Chạy lại không khớp nhật ký** (Claude Sonnet 4.6, tập dev): Acc@3 44,0 [`\RepClaudeDevRerunAccThree`] so với 68,0 [`\RepClaudeDevPublishedAccThree`]. Chạy lại chính ràng buộc của tác giả trên benchmark đã công bố (không gọi LLM) đã cho 54,0 [`\GapReplaySemlocAccThree`]: nhật ký có 219 [`\GapPublishedSemlocFailingTests`] test thất bại, benchmark chỉ 175 [`\GapReplaySemlocFailingTests`]; 44 [`\GapExtraFailuresAllFailingTests`] test ở 28 [`\GapExtraFailuresAllN`] chương trình thất bại trong nhật ký nhưng đạt trên mã đã công bố, nên nhật ký nhiều khả năng được tạo trên phiên bản benchmark cũ hơn.
- **Bằng chứng.** `data/rq1_audit.csv`, `data/rq1_cf_identity.json`, `data/rq1_rerun_gap.csv`.

### C2 (RQ2). Tài nguyên nhãn: gần một nửa nhãn của SemFault-250 không trỏ đúng dòng lỗi
- **Khẳng định.** 112 [`\LabaudAllMoved`] trên 250 [`\LabaudAllN`] nhãn gốc bị dời khi rà soát: 56 [`\LabaudAllBlank`] trên dòng trống, 7 [`\LabaudAllNonCode`] trên log/`def`/chú thích, 32 [`\LabaudAllOffByOne`] lệch một dòng, 17 [`\LabaudAllFarther`] xa hơn; 40 [`\LabaudAllExtended`] được giữ và thêm một dòng (lỗi hai dòng).
- **Hai bộ nhãn mới.** *Đã sửa* (kiểm thử quyết định): 71 [`\GtConfirmedN`] xác nhận, 54 [`\GtCorrectedN`] dời vị trí, 239 [`\GtRepairedN`] chương trình. *Đã rà soát*: LLM rà trước cả 250 nhãn, 6 [`\ReviewReviewersN`] thành viên duyệt 111 [`\ReviewHumanN`] nhãn (có xem gợi ý LLM, đồng ý ở 111 [`\ReviewAgreeN`] ca), trưởng nhóm sửa 5 [`\ReviewOverrideN`] ca có bằng chứng chạy kiểm thử; vòng rà soát bác 3 [`\ReviewCorrectedOverturnedN`] lần bộ phán định dời nhãn.
- **Nhãn lệch có thể đã có lợi cho SemLoc.** Trên nhãn gốc SemLoc hơn LLM hỏi thẳng ở Acc@3 (60,3 [`\RqTwoOriginalAllSemlocAccThreeMean`] so với 43,0 [`\RqTwoOriginalAllLlmDirectAccThreeMean`]); trên nhãn đã rà soát hai bên ngang nhau (90,0 [`\RqTwoReviewedAllSemlocAccThreeMean`] so với 90,8 [`\RqTwoReviewedAllLlmDirectAccThreeMean`]); trên nhãn đã sửa SemLoc vẫn hơn (76,0 [`\RqTwoRepairedAllSemlocAccThreeMean`] so với 64,9 [`\RqTwoRepairedAllLlmDirectAccThreeMean`]), nên kết luận này chỉ dựa trên bộ nhãn do LLM gợi ý.
- **Bằng chứng.** `data/label_audit.csv`, `data/semfault_verified_gt.json`, `data/semfault_reviewed_gt.json`, `docs/analysis/gt-review/`.
- **Duyệt mù** (60 [`\BlindBlindAllPrograms`] chương trình, mỗi ca 2 người chưa từng xem, không có gợi ý LLM): hai người chọn trùng dòng ở 37 [`\BlindBlindAllPairsAgree`]/42 [`\BlindBlindAllPairs`] cặp; 71 [`\BlindBlindAllMatchReviewed`]/84 [`\BlindBlindAllNReviewed`] câu trả lời trùng nhãn đã rà soát, 38 [`\BlindBlindAllMatchOriginal`] trùng nhãn gốc; 36 [`\BlindAnswersExcluded`]/120 [`\BlindAnswersTotal`] câu dẫn lại tệp duyệt cũ nên bị loại. Nhóm khó nhất là nhãn LLM giữ nguyên (25 [`\BlindBlindKeptMatchReviewed`]/36 [`\BlindBlindKeptNReviewed`]), toàn lỗi thiếu câu lệnh.
- **Giới hạn.** Vòng đầu người duyệt xem gợi ý; duyệt mù chỉ trên mẫu nhỏ; kết quả chính báo trên bộ gốc và bộ đã sửa.

### C3 (RQ3). Phân rã "bằng chứng hay phỏng đoán"
- **Khẳng định.** Điểm thưởng cho dòng LLM đoán lớn hơn mọi điểm ràng buộc, nên dòng đầu của SemLoc luôn là dòng đoán. Acc@1 của SemLoc 53,9 [`\RqTwoRepairedAllSemlocAccOneMean`] (bộ đã sửa); riêng phổ vi phạm 21,9 [`\RqTwoRepairedAllSemlocNoPriorAccOneMean`]. Trên lỗi thật, Acc@1 của SemLoc bằng đúng của riêng dòng đoán: 46,2 [`\BipAllLlmGuessAccOneMean`].
- **Bác bỏ nếu** bỏ điểm thưởng mà Acc@1 không đi xuống. Ở đây: −31,9 [`\RqTwoRepairedAllSemlocNoPriorDAccOne`] điểm, CI [−40,7 [`\RqTwoRepairedAllSemlocNoPriorDAccOneLo`]; −23,0 [`\RqTwoRepairedAllSemlocNoPriorDAccOneHi`]] (bộ đã sửa); −55,2 [`\RqTwoReviewedAllSemlocNoPriorDAccOne`] (bộ đã rà soát).
- **Phương pháp dùng lại được:** phân rã Shapley theo chương trình, khoảng tin cậy theo cụm khuôn mẫu (`flx.decompose`), áp dụng cho mọi hệ "LLM đề xuất, bằng chứng thực thi xếp hạng".
- **Bằng chứng.** `data/rq_decomposition.csv`, `data/rq3_bugsinpy.csv`, `data/rq3_families_ci.csv`.

### C4 (RQ4). FailLoc làm mốc: một prompt có kiểm thử thất bại thắng quy trình nhiều bước
- **Khẳng định.** LLM + kiểm thử thất bại hơn SemLoc ở Acc@1 trên cả ba bộ nhãn: +7,3 [`\RqTwoOriginalAllLlmTestsDAccOne`] (gốc), +10,3 [`\RqTwoRepairedAllLlmTestsDAccOne`] CI [+5,6 [`\RqTwoRepairedAllLlmTestsDAccOneLo`]; +15,9 [`\RqTwoRepairedAllLlmTestsDAccOneHi`]] (đã sửa), +12,8 [`\RqTwoReviewedAllLlmTestsDAccOne`] (đã rà soát); Acc@3 +14,9 [`\RqTwoRepairedAllLlmTestsDAccThree`] (đã sửa). Chi phí 2,0 [`\CostLlmTestsTokensK`] nghìn token mỗi chương trình so với 14,0 [`\CostSemlocTokensK`] nghìn.
- **Trên lỗi thật:** Acc@3 88,2 [`\BipAllLlmTestsAccThreeMean`] so với 53,8 [`\BipAllSemlocPriorAccThreeMean`], CI [+18,3 [`\BipAllLlmTestsDAccThreeLo`]; +50,5 [`\BipAllLlmTestsDAccThreeHi`]] không chứa 0, dù 31 lỗi chỉ từ một dự án.
- **Bằng chứng.** `data/rq2_ours.csv`, `data/rq3_bugsinpy.csv`, `data/llm_cost.csv`.
- **Giới hạn.** Một mô hình chính; một hàm mỗi lần; tên kiểm thử của bộ dữ liệu mô tả rất rõ ý định.

### C5 (RQ5). Kết quả âm tính có cơ chế: thêm phức tạp không thu hẹp được khoảng cách
- **Kiểm thử thất bại là tín hiệu chính:** Acc@3 +26,0 [`\AblRepairedAllTestsEffectDAccThree`] so với LLM hỏi thẳng. **Độ phủ không giúp:** Acc@3 +1,9 [`\AblRepairedAllCoverageEffectDAccThree`], Acc@1 −3,7 [`\AblRepairedAllCoverageEffectDAccOne`] CI [−6,8 [`\AblRepairedAllCoverageEffectDAccOneLo`]; −1,1 [`\AblRepairedAllCoverageEffectDAccOneHi`]].
- **CovGate** (phá hòa Ochiai): Acc@3 +3,7 [`\RqTwoRepairedAllCovgateDAccThree`], Acc@1 không đổi.
- **Đề xuất rồi kiểm chứng** (dev): cấu hình được chọn 90,7 [`\PavDevChosenReviewedAccOne`] so với bước đề xuất 90,7 [`\PavDevStageReviewedAccOne`]; cấu hình mạnh tay 79,3 [`\PavDevWorstReviewedAccOne`]. **Biểu quyết** (dev): 92,0 [`\VoteReviewedVoteAccOne`] so với 90,7 [`\VoteReviewedSingleAccOne`].
- **Phân tích tĩnh:** ruff luật mặc định trúng 1 [`\StatReviewedRuffDefaultOnFaultLine`] chương trình; ruff mọi luật trúng 25 [`\StatReviewedRuffAllOnFaultLine`], thấp hơn mức ngẫu nhiên 56,3 [`\StatReviewedRuffAllOnFaultLineByChance`]; pyrefly 0 [`\StatReviewedPyreflyOnFaultLine`].
- **Cơ chế:** bản sửa nhỏ làm mọi kiểm thử đạt ở 23,3 [`\PavmechReviewedOtherLineFixable`]% lần thử tại các dòng ứng viên không có lỗi, chỉ 42,5 [`\PavmechReviewedFaultLineFixable`]% tại dòng lỗi thật (tập dev).
- **Bằng chứng.** `data/ablation_coverage.csv`, `data/pav_dev_grid.csv`, `data/pav_mechanism.csv`, `data/vote_dev.csv`, `data/static_tools.csv`.
- **Giới hạn.** Đề xuất rồi kiểm chứng và biểu quyết chỉ đánh giá trên dev.

### C6. Bảng kiểm tra bảy mục và gói tái hiện
- Bảng kiểm (phá hòa, mẫu số cố định, nhãn kiểm chứng, loại bỏ thành phần ẩn, lặp + kiểm định, chi phí, so với một prompt có kiểm thử thất bại): `docs/literature/evaluation-checklist.md`.
- Gói tái hiện: Docker chạy không cần mạng, nhật ký và bộ đệm lượt gọi LLM (`FLX_LLM_OFFLINE=1`), tệp duyệt nhãn của từng thành viên, mọi con số là macro. `REPRODUCE.md`.

## 2. Triết lý khoa học

1. **Kiểm thử là trọng tài — khi đủ chặt.** LLM đề xuất, kiểm thử quyết định; khi kiểm thử không đủ (lỗi hai dòng, lỗi thiếu mã, bản sửa bù trừ), nêu rõ phần nào do người duyệt quyết định.
2. **Đo đóng góp.** Phân rã và loại bỏ từng thành phần thay cho một con số tổng.
3. **Cái đơn giản là mốc bắt buộc.** Một quy trình nhiều bước phải thắng một prompt đưa kiểm thử thất bại cho LLM.
4. **Chịu bác bỏ.** Mỗi khẳng định có điều kiện bác bỏ và khoảng tin cậy; báo cáo cả kết quả âm tính.
5. **Bộ dữ liệu cũng là giả thuyết.** Nhãn phải được kiểm tra trước khi tin con số.

## 3. Giới hạn chính

- **Vòng tròn của bộ nhãn rà soát:** nhãn do LLM gợi ý, người duyệt xem gợi ý; kết quả chính báo trên bộ gốc và bộ đã sửa.
- **Tên kiểm thử "nói hộ" lỗi** và **một hàm mỗi lần**: lợi thế của prompt đơn giản có thể nhỏ hơn trên dự án thật; định vị cấp dự án chưa được đánh giá.
- **Lỗi thật ít:** 31 lỗi của một dự án (youtube-dl); khoảng tin cậy của Acc@3 không chứa 0 nhưng rộng, và chưa biết kết quả có giữ trên dự án khác không.
- **Một mô hình chính**; so sánh nhiều họ mô hình chỉ trên tập con 48–50 chương trình nên khoảng tin cậy rộng (`data/rq3_families_ci.csv`).
