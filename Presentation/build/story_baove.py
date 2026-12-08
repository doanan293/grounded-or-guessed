"""Bảo vệ (~25 phút, 28 trang, no progress part): the whole story. build_deck builds every story module's pages for
every deck (E/A calls are no-ops for pages a deck lacks), so the defence reuses the pages of lần 1–3; this module builds
the three pages only the defence has: the agenda, FailLoc+Verify and why tests are too weak to be the arbiter, and the
failure analysis. The contributions page also carries future
research (more datasets); a separate conclusion page was dropped (25/11) because it repeated the contributions."""
import story_lan2
import viz
from story_common import _csv, _note, _title, band, examples, ROOT  # noqa: F401
from viz import GREY, INK, LAVENDER, MUTED, NAVY, ORANGE, RED, _p, _r, _t

import make_figures as mf  # noqa: E402

BAOVE = [("slide_01.svg", 1), ("muc_luc_bv.svg", 22),
         # 1. cơ sở lý thuyết
         ("bai_toan.svg", 22), ("vi_du.svg", 22), ("sbfl_mu.svg", 22), ("lien_quan.svg", 22),
         ("semloc_tong_quan.svg", 22), ("shapley.svg", 22),
         # 2. phương pháp giải quyết
         ("cau_hoi.svg", 20), ("nhan_sai.svg", 22), ("chuan_hoa.svg", 22),
         # 3. cải tiến
         ("luong_failloc.svg", 22), ("luong_semloc_bonus.svg", 22), ("bo_sung.svg", 22), ("luong_cov.svg", 22),
         # 4. thực nghiệm
         ("thiet_ke_bv.svg", 22),
         # 5. kết quả
         ("overclaim.svg", 22), ("nhan_di_dau.svg", 22), ("phan_ra.svg", 22), ("ket_qua.svg", 22), ("ba_bo_nhan.svg", 22),
         ("ablation_kq.svg", 22), ("thong_tin_test.svg", 22),
         ("bugsinpy.svg", 22), ("doi_ten.svg", 22), ("ho_mo_hinh.svg", 22),
         ("bo_sung_kq.svg", 22), ("verify_bv.svg", 22), ("that_bai_bv.svg", 22), ("cai_tien_2.svg", 22),
         # đóng góp và kết luận
         ("dong_gop_2.svg", 22),
         ("slide_30.svg", 30)]


def pages(bd) -> None:
    m = bd._m
    P = viz.panel
    bo = examples()["blend_orders"]

    # agenda, no progress part
    _title(bd, "muc_luc_bv.svg", "Nội dung trình bày")
    items = [("1", "Cơ sở lý thuyết", "Bài toán, SBFL, nghiên cứu liên quan, SemLoc, Shapley"),
             ("2", "Phương pháp giải quyết", "Năm câu hỏi nghiên cứu; chuẩn hóa nhãn bằng thực thi"),
             ("3", "Cải tiến", "Phương pháp FailLoc; các hướng bổ sung"),
             ("4", "Thực nghiệm", "Năm phương pháp, thiết kế thực nghiệm"),
             ("5", "Kết quả", "Theo thứ tự RQ1–RQ5; phân tích thất bại"),
             ("", "Đóng góp", "Sáu đóng góp C1–C6; hướng phát triển")]
    body = []
    for i, (k, head, desc) in enumerate(items):
        y = 112 + i * 62
        body.append(_r(60, y, 840, 52, viz.CREAM if k else viz.LIGHT, stroke=ORANGE if k else LAVENDER, rx=10, sw=1.2))
        body.append(_t(92, y + 34, k or "•", size=24, fill=NAVY, weight="bold", anchor="middle"))
        body.append(_t(130, y + 33, head, size=19, fill=NAVY, weight="bold"))
        body.append(_t(420, y + 33, desc, size=15))
    bd.A("muc_luc_bv.svg", viz._g("muc-luc", 60, 112, 840, 362, body))

    # FailLoc+Verify and why tests are too weak to be the arbiter
    _title(bd, "verify_bv.svg", "Để test làm trọng tài (FailLoc+Verify) cũng không giúp")
    band(bd, "verify_bv.svg", 5, rq="RQ5")
    bd.A("verify_bv.svg", viz.pipeline("verify", 30, 104, ["FailLoc đề xuất\n5 dòng nghi", "LLM viết bản\nsửa nhỏ mỗi dòng",
                                                            "Chạy bộ test\ntrên bản đã vá", "Dòng có bản sửa\npass lên trước"],
                                       accent=0, box_w=200, gap=30, box_h=74))
    bd.A("verify_bv.svg", viz.big_number("sai-cung-pass", 30, 204,
                                         f"{m('PavmechReviewedOtherLineFixable')}% · {m('PavmechtestReviewedOtherLineFixable')}%",
                                         "lần thử ở dòng không có lỗi mà bản\nsửa nhỏ vẫn làm mọi test pass",
                                         color=RED, size=32, w=300))
    bd.A("verify_bv.svg", viz.big_number("dung-pass", 345, 204,
                                         f"{m('PavmechReviewedFaultLineFixable')}% · {m('PavmechtestReviewedFaultLineFixable')}%",
                                         "lần thử ở dòng lỗi thật\nlàm mọi test pass", color=NAVY, size=32, w=275))
    bd.A("verify_bv.svg", P("verify-giai-thich", 630, 200, 300, [
        ("", "Chỉ khoảng mười test: sửa ở dòng khác thường đủ bù cho phép tính sai."),
        ("", "Test đủ để gợi ý lỗi ở đâu nhưng quá yếu để chứng minh lỗi ở đâu."),
    ], size=15, h=140))
    bd.A("verify_bv.svg", _note(30, 340, ["Nhãn đã rà soát; số trước: tập dev, số sau: tập test."], size=12, gid="ghi-chu-verify", w=580))
    pav = {r["config"]: r for r in _csv(ROOT / "data" / "pav_test.csv") if r["gt"] == "reviewed"}
    pv = lambda c, k: 100 * float(pav[c][k])
    rows = [("FailLoc", pv("chosen", "single_acc1"), GREY), ("FailLoc+MinFix", pv("chosen", "pav_acc1"), ORANGE),
            ("FailLoc+AnyFix", pv("worst", "pav_acc1"), RED)]
    bd.A("verify_bv.svg", viz._g("kq-verify-nhan", 30, 360, 580, 22, [
        _t(30, 376, f"Kết quả trên tập test ({pav['chosen']['n']} chương trình, nhãn đã rà soát, 3 lần chạy): Acc@1",
           size=14, fill=NAVY, weight="bold")]))
    bd.A("verify_bv.svg", viz.bars("kq-verify", 30, 384, 580, 84, rows, vmax=100, unit="%", label_w=270, nd=1))
    w = pav["worst"]
    bd.A("verify_bv.svg", _note(44, 488, [
        "MinFix: kiểm 2 dòng đầu, chỉ nhận bản sửa 1 token; bằng FailLoc.",
        f"AnyFix: kiểm 3 dòng đầu, nhận bản sửa bất kỳ; giảm {_p(abs(100 * float(w['d_acc1'])))} điểm."],
        size=12, gid="kq-verify-chu", w=566))

    # design + what the study cost (defence only; lần 3 keeps thiet_ke_tn)
    from story_common import MAIN, name
    _title(bd, "thiet_ke_bv.svg", "Thiết kế thực nghiệm: cùng chương trình, cùng mô hình, ba bộ nhãn")
    band(bd, "thiet_ke_bv.svg", 4)
    cols = [("Dữ liệu", ["SemFault-250", "dev: 50 chương trình", "test: 200 chương trình"], GREY),
            ("Phương pháp", [name(mm) for mm in MAIN], NAVY),
            ("Bộ nhãn", ["Nhãn gốc", "Nhãn đã chuẩn hóa", "Nhãn đã rà soát"], ORANGE),
            ("Lặp, chỉ số", ["3 lần chạy", "Acc@1, Acc@3", "khoảng tin cậy 95%"], GREY)]
    body = []
    for k, (head, its, c) in enumerate(cols):
        x = 40 + k * 222
        body.append(_r(x, 100, 196, 158, "#FFFFFF", stroke=c, rx=12, sw=2))
        body.append(_t(x + 98, 126, head, size=17, fill=c if c != GREY else INK, weight="bold", anchor="middle"))
        body += [_t(x + 98, 152 + 23 * i, it, size=14, anchor="middle", weight="bold" if it == name("llm_tests") else "normal",
                    fill=ORANGE if it == name("llm_tests") else INK) for i, it in enumerate(its)]
        if k:
            body.append(_t(x - 13, 186, "×", size=26, fill=MUTED, anchor="middle"))
    bd.A("thiet_ke_bv.svg", viz._g("luoi-thiet-ke-bv", 40, 100, 862, 158, body))
    spend = {r["method"]: float(r["usd_lo"]) for r in _csv(ROOT / "data" / "llm_spend_methods.csv")}
    ser = [("FailLoc+Verify", spend["failloc_verify"], NAVY), ("SemLoc", spend["semloc"], NAVY),
           ("FailLoc, biến thể", spend["failloc"], ORANGE), ("Kiểm chứng nhãn", spend["label_check"], GREY)]
    bd.A("thiet_ke_bv.svg", viz._g("chi-phi-nhan", 40, 272, 560, 24, [
        _t(40, 290, "Chi phí gọi LLM theo phương pháp (USD, quy đổi giá API 12/2026)", size=15, fill=INK, weight="bold")]))
    bd.A("thiet_ke_bv.svg", viz.bars("chi-phi-pp", 40, 302, 560, 176, ser, vmax=max(t[1] for t in ser) * 1.25,
                                     unit=" USD", label_w=190, nd=0))
    bd.A("thiet_ke_bv.svg", viz.big_number("chi-phi-tong", 630, 280, f"≈ {m('SpendTotalUsdLo')} USD",
                                         f"cho {m('SpendTotalCalls')} lượt gọi LLM,\n"
                                         f"{m('SpendTotalInM')} + {m('SpendTotalOutM')} triệu token vào + ra;\n"
                                         f"Gemini 3.8 Flash chiếm {m('SpendGeminiThreeEightFlashShare')}%",
                                         color=ORANGE, size=36, w=300))

    # failure analysis
    rows = mf.failure_data()
    _title(bd, "that_bai_bv.svg", "Phương pháp SemLoc sai ở đâu và vì sao")
    band(bd, "that_bai_bv.svg", 5)
    short = {"guess_right": "Dòng LLM đoán đúng", "rescued_by_spectrum": "Đoán sai, phổ cứu vào top 3",
             "prior_hurts": "Phổ đúng, thưởng làm sai", "coverage_only_wins": "Chỉ FailLoc+Cov vào top 3",
             "gt_suspect": "Nhãn đáng ngờ", "all_miss": "Mọi phương pháp sai top 3"}
    ser = [(short[c], float(n), ORANGE if c == "prior_hurts" else NAVY if c == "rescued_by_spectrum" else GREY) for c, n in rows]
    bd.A("that_bai_bv.svg", viz.bars("sau-nhom", 20, 104, 560, 300, ser, vmax=max(n for _, n in rows) * 1.15, unit="",
                                     label_w=280, nd=0))
    bd.A("that_bai_bv.svg", P("nam-mau", 600, 104, 330, [
        ("", "Số chương trình của tập test theo từng nhóm. Thanh cam: phổ vi phạm đã đúng nhưng điểm thưởng làm sai."),
        ("Nguyên nhân sai", "Nhầm điều kiện với câu lệnh nó bảo vệ; lỗi trải nhiều dòng; nhãn đáng ngờ."),
    ], size=15, h=300))

    # the closing page (conclusion per RQ, contributions, future work) is built in story_lan2


def _pav_worst() -> dict:
    return next(r for r in _csv(ROOT / "data" / "pav_test.csv") if r["config"] == "worst" and r["gt"] == "reviewed")


def notes(bd) -> dict:
    """Notes of the defence-only pages, plus the defence's own wording of shared pages (applied last, defence only)."""
    if bd.DECK not in ("lan4", "baove"):  # FailLoc+Verify and the failure analysis are shown from lần 4 on
        return {}
    m = bd._m
    out = {}
    out["slide_01"] = ("Chào thầy và các bạn, nhóm M9 xin trình bày đề tài bằng chứng hay phỏng đoán: tái hiện và đánh giá "
                       "việc định vị lỗi ngữ nghĩa trong mã nguồn bằng mô hình ngôn ngữ lớn.")
    out["muc_luc_bv"] = ("Bài trình bày đi theo năm phần thầy yêu cầu: cơ sở lý thuyết, phương pháp của bài gốc SemLoc, phần "
                         "nhóm kiểm tra lại bài gốc, cải tiến là phương pháp FailLoc, thực nghiệm và kết quả. Cuối cùng là đóng "
                         "góp và kết luận.")
    out["verify_bv"] = (f"Nhóm thử để test làm trọng tài: FailLoc đề xuất dòng, LLM viết bản sửa nhỏ, chạy test, dòng nào có "
                        f"bản sửa pass thì lên trước. Cách này không giúp, vì ở dòng không có lỗi bản sửa nhỏ vẫn làm mọi test "
                        f"pass ở {m('PavmechReviewedOtherLineFixable')}% lần thử trên tập dev và {m('PavmechtestReviewedOtherLineFixable')}% trên tập test. Trên tập test, FailLoc+MinFix, chỉ nhận bản sửa một token, không "
                        f"đổi dòng đứng đầu nào nên kết quả bằng đúng FailLoc, còn FailLoc+AnyFix, nhận bản sửa bất kỳ, làm Acc@1 giảm "
                        f"{_p(abs(100 * float(_pav_worst()['d_acc1'])))} điểm. Test đủ để gợi ý lỗi ở đâu nhưng quá yếu để "
                        "chứng minh lỗi ở đâu.")
    out["thiet_ke_bv"] = ("Để so sánh công bằng, mọi phương pháp chạy trên cùng các chương trình của tập test với Gemini 3.8 "
                          "Flash, ba lần, trên ba bộ nhãn. Phía dưới là khối lượng tính toán: quy đổi theo giá API công khai, "
                          f"toàn bộ nghiên cứu tương đương khoảng {m('SpendTotalUsdLo')} USD cho {m('SpendTotalCalls')} lượt gọi "
                          "LLM. FailLoc+Verify và SemLoc tốn nhiều nhất vì gọi LLM nhiều lần cho mỗi chương trình và sinh nhiều "
                          "token suy nghĩ.")
    out["that_bai_bv"] = ("Nhóm xếp từng chương trình vào một nhóm kết quả. Nhóm lớn nhất là chương trình mà dòng LLM đoán đã "
                          "đúng; thanh cam là chương trình mà phổ vi phạm đúng nhưng điểm thưởng làm sai. Đọc từng ca, nhóm "
                          "tìm ra năm nguyên nhân sai, liệt kê bên phải.")
    out["cau_hoi"] = ("Câu hỏi lớn của đề tài là thứ hạng của SemLoc đến từ bằng chứng thực thi hay từ LLM tự đoán. Nhóm tách "
                      "nó thành năm câu hỏi nghiên cứu. RQ1 kiểm tra kết quả của SemLoc có tính lại được không và lựa chọn "
                      "cài đặt nào quyết định con số. RQ2 hỏi nhãn dòng lỗi đáng tin đến đâu. RQ3 tách phần bằng chứng khỏi "
                      "phần đoán. RQ4 so SemLoc với một prompt có test fail, phương pháp FailLoc. RQ5 hỏi test có làm trọng "
                      "tài được không, và kết luận có giữ trên lỗi thật, mã đổi tên, mô hình khác.")
    out["dong_gop_2"] = ("Đây là nội dung 3: sáu đóng góp, năm đóng góp đầu trả lời năm câu hỏi nghiên cứu. C1: hạng 1 của "
                         "SemLoc là dòng LLM đoán nhờ điểm thưởng mà phương pháp không mô tả, và nhật ký công bố được tạo trên "
                         "một phiên bản benchmark cũ hơn. C2: nhóm công bố hai bộ nhãn mới. C3: phép phân rã tách phần đoán "
                         "khỏi phần bằng chứng. C4: FailLoc, chỉ một prompt có test fail, thắng SemLoc và rẻ hơn nhiều. C5: "
                         "test không đủ làm trọng tài, nên các cách bổ sung không giúp, và kết luận vẫn giữ trên lỗi thật. "
                         "C6: bảng kiểm tra và gói tái hiện, đã lưu trên Zenodo với DOI riêng.")
    out["dong_gop_2"] += (" Hướng phát triển là tìm thêm nhiều bộ dữ liệu, nhất là lỗi thật từ nhiều dự án, "
                          "để chạy các phương pháp trên quy mô lớn hơn. Nhóm chưa chạy thêm được vì chi phí gọi LLM lớn: "
                          f"thực nghiệm hiện tại đã tương đương khoảng {bd._m('SpendTotalUsdLo')} USD theo giá API.")
    return out if bd.DECK == "baove" else {k: out[k] for k in ("verify_bv", "that_bai_bv")}


def extra_notes(bd) -> dict:
    """Defence only (about 30 minutes): a second paragraph per page on how to read it and why it matters. Progress
    talks keep the short notes; build_deck.main appends these after every module's notes when the deck is baove."""
    m = bd._m
    return {
        "slide_01": "Đề tài thuộc chương phát hiện và định vị lỗi, theo hướng nghiên cứu khoa học. Bài trình bày khoảng ba mươi phút, sau đó nhóm xin nhận câu hỏi.",
        "muc_luc_bv": "Phần một giới thiệu bài toán và phương pháp SemLoc của bài gốc. Phần hai nêu năm câu hỏi nghiên cứu và "
                      "cách nhóm làm sạch nhãn. Phần ba là cải tiến của nhóm, phương pháp FailLoc, cùng các hướng bổ sung. Phần "
                      "bốn và năm là thiết kế thực nghiệm và kết quả, theo thứ tự năm câu hỏi. Cuối cùng là sáu đóng góp.",
        "bai_toan": "Nhóm chọn Acc@1 và Acc@3 vì lập trình viên thường chỉ đọc vài dòng đầu của danh sách. Khi nhiều dòng hòa "
                    "điểm, nhóm lấy hạng trung bình của cả nhóm hòa, để phương pháp không được lợi nhờ thứ tự dòng trong tệp.",
        "vi_du": "Ví dụ này được dùng xuyên suốt bài: cùng một chương trình, nhóm cho chạy phương pháp SBFL, SemLoc và FailLoc "
                 "để thầy thấy mỗi phương pháp nhìn vào thông tin gì và xếp dòng lỗi ở đâu.",
        "sbfl_mu": "Phương pháp SBFL là mốc cổ điển: chỉ dùng việc dòng nào được test fail và test pass chạy qua. Khi chỉ có một "
                   "test fail và nó chạy qua gần như mọi dòng, phương pháp này không phân biệt được dòng nào. Đó là lý do các "
                   "nghiên cứu gần đây chuyển sang dùng LLM để hiểu ý nghĩa của mã.",
        "lien_quan": "Nhóm tìm theo bộ từ khóa song ngữ trên arXiv, ACM, IEEE và Google Scholar, rồi lần ngược và xuôi từ ba bài "
                     "được giao. Các nghiên cứu chia thành bốn mảng: định vị lỗi dựa trên phổ, định vị lỗi bằng LLM, bộ dữ liệu "
                     "và tính hợp lệ của nhãn, và rủi ro khi đánh giá bằng LLM.",
        "semloc_tong_quan": f"Con số {m('RqOneSemlocClaudeTZeroEightAuthorAllAccOne')}% là của Claude Sonnet 4.6 trên cả 250 "
                            "chương trình. Điểm then chốt của bài gốc là lời khẳng định: thứ hạng được neo vào bằng chứng thực "
                            "thi chứ không phải LLM tự đoán. Toàn bộ đề tài của nhóm kiểm tra lời khẳng định đó.",
        "cau_hoi": "Ba giả thuyết kèm điều kiện bác bỏ được viết trước khi chạy trên tập test. Các trang kết quả phía sau "
                   "đi theo thứ tự RQ1 đến RQ5 và đều ghi rõ trang đó trả lời câu hỏi nào.",
        "nhan_sai": "Nhãn là dòng lỗi chuẩn dùng để chấm điểm. Nếu nhãn nằm trên dòng trống thì không phương pháp nào có thể xếp "
                    "đúng, và mọi so sánh giữa các phương pháp đều bị nhiễu. Vì vậy trước khi so sánh, nhóm phải kiểm tra lại "
                    "nhãn.",
        "chuan_hoa": "Nguyên tắc là test làm trọng tài, không phải LLM hay con người. Những nhãn không kiểm chứng được bằng thực "
                     f"thi thì giữ nguyên hoặc loại, nên bộ nhãn đã chuẩn hóa còn {m('GtRepairedN')} chương trình. Ngoài ra nhóm "
                     "còn rà soát hai bước, LLM rà trước và thành viên duyệt sau, kèm một vòng duyệt mù.",
        "luong_failloc": "Ý tưởng của FailLoc rất gần với cách lập trình viên đang làm: dán lỗi cho trợ lý AI và hỏi lỗi ở đâu. "
                         "Một lượt gọi rẻ hơn nhiều so với SemLoc, vốn gọi LLM nhiều lần cho mỗi chương trình. Nhóm cố định prompt trước khi xem kết quả trên tập test.",
        "luong_semloc_bonus": "Trang này cho thấy vì sao nhóm tách riêng điểm thưởng. Khi phổ vi phạm không có thông tin, SemLoc "
                              "vẫn trả lời tự tin nhờ dòng LLM đoán. Người dùng nhìn kết quả sẽ tưởng dòng đó được bằng chứng "
                              "thực thi ủng hộ, trong khi thực ra đó là phỏng đoán.",
        "bo_sung": "Ba hướng này đại diện cho ba ý tưởng thường gặp: thêm tín hiệu cổ điển vào LLM, hỏi nhiều lần rồi biểu quyết, "
                   "và dùng công cụ phân tích tĩnh. Nhóm chọn tham số trên tập dev rồi áp dụng nguyên vẹn lên tập test.",
        "luong_cov": "Ví dụ này được chọn để thầy thấy độ phủ có thể giúp ở một chương trình cụ thể. Nhưng tính trên toàn tập test "
                     "thì không giúp; nhóm cho rằng phần lớn thông tin độ phủ mang lại đã nằm sẵn trong tên test và thông báo lỗi.",
        "thiet_ke_bv": "Tập dev gồm 50 chương trình chỉ dùng để chọn tham số; mọi kết quả trên trang sau là trên tập test. Khoảng "
                       "tin cậy lấy mẫu theo cụm chương trình gần giống nhau, vì bộ dữ liệu có nhiều chương trình sinh từ cùng một "
                       "khuôn, coi chúng là độc lập sẽ làm khoảng tin cậy hẹp quá mức.",
        "shapley": "Giá trị Shapley vốn dùng trong lý thuyết trò chơi để chia công cho từng người chơi. Ở đây hai người chơi là "
                   "dòng đoán và phổ vi phạm, phần thưởng là độ chính xác. Ưu điểm là cách chia không phụ thuộc thứ tự thêm thành "
                   "phần, nên không thiên vị bên nào.",
        "overclaim": "Nhóm muốn nói rõ: điểm thưởng tự nó không sai, dòng đoán của LLM thường đúng về ngữ nghĩa. Vấn đề là cách "
                     "diễn giải. Nếu hạng 1 là phỏng đoán của mô hình thì công cụ nên nói rõ điều đó, thay vì quy cho bằng chứng "
                     "thực thi. Bước vá thử tốn nhiều lượt gọi LLM nhưng không đổi thứ hạng nào.",
        "nhan_di_dau": "Biểu đồ đọc từ trái sang phải: nhãn gốc đi vào từng loại vấn đề. Phần lớn nhãn bị dời chỉ lệch một hai "
                       "dòng, nhưng phép chấm theo dòng rất nhạy với lệch một dòng. Nhóm công bố cả bộ nhãn đã chuẩn hóa và bộ "
                       "nhãn đã rà soát để các nghiên cứu sau dùng lại.",
        "ket_qua": f"Khoảng tin cậy của mức hơn ở Acc@1 là từ {m('RqTwoRepairedAllLlmTestsDAccOneLo')} đến "
                   f"{m('RqTwoRepairedAllLlmTestsDAccOneHi')} điểm, không chứa 0, nên mức hơn này không phải do may rủi. Phương "
                   f"pháp SBFL chỉ đạt {m('RqTwoRepairedAllSbflOchiaiAccOneMean')}% Acc@1, cho thấy bài toán này cần hiểu ý "
                   "nghĩa của mã.",
        "ba_bo_nhan": "Ba bộ nhãn đóng vai kiểm tra độ nhạy: nhãn gốc là của bộ dữ liệu, nhãn đã chuẩn hóa do test quyết định, "
                      "nhãn đã rà soát có LLM gợi ý nên chỉ dùng để kiểm tra. Kết luận chính đứng vững trên cả ba.",
        "ablation_kq": "Hàng đầu là LLM-Direct, chỉ có mã nguồn. Hàng giữa thêm test fail, đó là FailLoc. Hàng cuối thêm độ phủ "
                       "từng dòng. Bước nhảy lớn nằm giữa hàng một và hàng hai, nên test fail là thông tin quan trọng nhất.",
        "thong_tin_test": "Thí nghiệm này cũng trả lời một câu hỏi phản biện hay gặp: tên test của SemFault-250 nói quá rõ ý định, "
                          "có phải FailLoc thắng chỉ nhờ tên test không. Câu trả lời là không hẳn: ẩn tên đi, thông báo lỗi vẫn "
                          "giữ được phần lớn độ chính xác.",
        "phan_ra": f"Trên nhãn đã chuẩn hóa, ở Acc@1 phần của dòng đoán là {m('DecSemlocRepairedAllAccOnePhiGuess')} điểm, phần "
                   f"của phổ chỉ {m('DecSemlocRepairedAllAccOnePhiSpectrum')} điểm. Ở Acc@3 thì ngược lại: phổ "
                   f"{m('DecSemlocRepairedAllAccThreePhiSpectrum')} điểm, dòng đoán {m('DecSemlocRepairedAllAccThreePhiGuess')} "
                   "điểm. Nghĩa là bằng chứng thực thi có ích thật, nhưng ở các vị trí sau hạng 1.",
        "bugsinpy": "BugsInPy là lỗi thật từ dự án youtube-dl. Trên lỗi thật, tên test không nói hộ ý định, nhưng thông báo lỗi vẫn "
                    "đủ để LLM tìm đúng chỗ.",
        "doi_ten": "Thí nghiệm đổi tên kiểm tra rủi ro LLM đã thấy bộ dữ liệu khi huấn luyện. Nếu mô hình nhớ đáp án thì đổi tên sẽ "
                   f"làm nó sai nhiều. Phổ của SemLoc giảm từ {m('RenRepairedSemlocNoPriorOrigAccThreeMean')}% xuống "
                   f"{m('RenRepairedSemlocNoPriorRenamedAccThreeMean')}% Acc@3, còn FailLoc chỉ đổi "
                   f"{m('RenRepairedLlmTestsDAccThree')} điểm.",
        "ho_mo_hinh": "Sáu mô hình gồm Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, GPT-6 luna, Claude Sonnet 5.5, gpt-oss-120b và DeepSeek "
                      "V4.1 Flash, cả mô hình đóng lẫn mô hình mở. Trên tập con này "
                      "chưa có khoảng tin cậy, nên nhóm chỉ đọc chiều của kết quả: SemLoc dựa vào dòng đoán ở mọi mô hình, và "
                      "không mô hình nào mà SemLoc hơn rõ FailLoc ở Acc@1.",
        "bo_sung_kq": "Kết quả âm tính này cũng là đóng góp: nó cho thấy khoảng cách giữa FailLoc và SemLoc không lấp được bằng "
                      "cách thêm tín hiệu hay thêm bước. Thứ quyết định là LLM có được thấy test fail hay không.",
        "verify_bv": "Đây là phát hiện nhóm thấy thú vị nhất về cơ chế: bản sửa nhỏ ở dòng không có lỗi vẫn làm mọi test pass, giống "
                     "hiện tượng bản vá hợp lý nhưng sai trong sửa lỗi tự động. Muốn test làm trọng tài cho vị trí lỗi thì bộ "
                     "test phải chặt hơn nhiều.",
        "that_bai_bv": f"Dòng đoán đúng ở {m('FailGuessRightN')} chương trình; điểm "
                       f"thưởng làm sai ở {m('FailPriorHurtsN')} chương trình mà phổ đã đúng; phổ cứu được "
                       f"{m('FailRescuedBySpectrumN')} chương trình đoán sai vào top 3. Khi đoán sai, dòng đoán thường "
                       "chỉ lệch một dòng so với dòng lỗi.",
        "cai_tien_2": f"Về chi phí, FailLoc tốn khoảng {m('CostLlmTestsTokensK')} nghìn token mỗi chương trình, SemLoc khoảng "
                      f"{m('CostSemlocTokensK')} nghìn, tức rẻ hơn khoảng bảy lần, và chỉ một lượt gọi LLM. Vì vậy nhóm đề nghị mọi "
                      "đánh giá định vị lỗi bằng LLM về sau phải có FailLoc làm mốc so sánh bắt buộc.",
        "dong_gop_2": "Toàn bộ mã, dữ liệu, nhật ký gọi LLM và bộ đệm câu trả lời được công bố để người khác chạy lại; mọi con số "
                      "trong báo cáo và slide được sinh tự động từ dữ liệu. Nhóm đang hoàn thiện bài báo tiếng Anh để đăng lên "
                      "arXiv.",
    }
