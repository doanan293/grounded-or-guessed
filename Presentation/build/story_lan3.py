"""Báo cáo lần 3 (≤ 18 trang): the third week, the main comparison and why FailLoc wins. A recap of lần 2 (labels
normalized, FailLoc proposed), the SemLoc−Bonus flow, the five methods and the design, the main results on three
label sets, what ablation is, the three prompt levels, the ablation result, what the failing tests contribute (names
vs. error lines), the Shapley split and its result, and the progress table.
Most pages are built in story_lan2; this module builds the agenda, the recap, the test-information page and the
progress table."""
import viz
from story_common import rqs, ROOT, _csv, _note, _title, band, progress_rows
from viz import GREY, NAVY, ORANGE, RED, _p, _r

LAN3 = [("slide_01.svg", 1), ("muc_luc_3.svg", 22), ("bai_toan.svg", 22), ("nhac_lai_3.svg", 22),
        ("ablation_la_gi.svg", 22), ("shapley.svg", 22), ("luong_semloc_bonus.svg", 22), ("ba_prompt.svg", 22),
        ("phuong_phap.svg", 22), ("thiet_ke_tn.svg", 22),
        ("ket_qua.svg", 22), ("ba_bo_nhan.svg", 22), ("cai_tien.svg", 22),
        ("ablation_kq.svg", 22), ("thong_tin_test.svg", 22), ("phan_ra.svg", 22),
        ("tien_do_3.svg", 22), ("slide_30.svg", 30)]
CELLS = (("err", "Tên test + thông báo lỗi (FailLoc)", ORANGE), ("names", "Chỉ tên test fail", GREY),
         ("anonerr", "Chỉ thông báo lỗi (tên ẩn)", NAVY), ("anon", "Không tên, không thông báo lỗi", GREY))


def inputs() -> dict:
    """(bench, subset, name) -> row of data/failloc_inputs.csv (cells only)."""
    return {(r["bench"], r["subset"], r["name"]): r for r in _csv(ROOT / "data" / "failloc_inputs.csv") if r["kind"] == "cell"}


def agenda(bd, page: str, title: str, items: list) -> None:
    _title(bd, page, title)
    body = []
    for i, (k, head, desc) in enumerate(items):
        y = 106 + i * 58
        body.append(_r(60, y, 840, 48, viz.CREAM if k else viz.LIGHT, stroke=ORANGE if k else viz.LAVENDER, rx=10, sw=1.2))
        body.append(viz._t(92, y + 32, k or "•", size=24, fill=viz.NAVY, weight="bold", anchor="middle"))
        body.append(viz._t(130, y + 31, head, size=18, fill=viz.NAVY, weight="bold"))
        body.append(viz._t(470, y + 31, desc, size=14))
    bd.A(page, viz._g("muc-luc", 60, 106, 840, 58 * (len(items) - 1) + 48, body))


def pages(bd) -> None:
    m = bd._m
    P = viz.panel

    agenda(bd, "muc_luc_3.svg", "Nội dung trình bày lần 3", [
        ("", "Nhắc lại bài toán và lần 2", "Định vị lỗi, Acc@k; nhãn đã chuẩn hóa; ý tưởng FailLoc"),
        ("1", "Cơ sở lý thuyết bổ sung", "Ablation; phân rã Shapley (có ví dụ tính)"),
        ("3", "Phương pháp so sánh", "Luồng SemLoc−Bonus; ba mức prompt của ablation"),
        ("4", "Thực nghiệm", "Năm phương pháp, ba bộ nhãn"),
        ("5", "Kết quả", "FailLoc so với SemLoc; FailLoc thắng nhờ đâu"),
        ("", "Tiến độ", "Việc đã xong và việc của lần 4")])

    # recap of report 2: the labels were normalized and FailLoc was proposed
    _title(bd, "nhac_lai_3.svg", "Nhắc lại lần 2: nhãn đã chuẩn hóa, ý tưởng phương pháp FailLoc")
    for k, (gid, val, cap, c) in enumerate((
            ("nhan-xac-nhan", m("GtConfirmedN"), "nhãn được test\nxác nhận đúng", NAVY),
            ("nhan-doi", m("GtCorrectedN"), "nhãn được dời\nsang dòng sửa được", ORANGE),
            ("nhan-ra-soat", m("LabaudAllMoved"), "nhãn gốc bị dời\nsau rà soát", RED))):
        bd.A("nhac_lai_3.svg", viz.big_number(gid, 40 + k * 300, 110, val, cap, color=c, size=48, w=280))
    bd.A("nhac_lai_3.svg", P("lan3-lam-gi", 40, 300, 890, [
        ("Tuần này nhóm làm", "1. So sánh FailLoc với SemLoc và ba phương pháp khác trên ba bộ nhãn."),
        ("", "2. Ablation: FailLoc thắng nhờ thông tin nào của test fail."),
        ("", "3. Phân rã Shapley: độ chính xác của SemLoc đến từ dòng đoán hay từ bằng chứng thực thi."),
    ], size=15, h=170))

    # what the failing tests contribute: their names, their first error lines, or both
    d = inputs()
    _title(bd, "thong_tin_test.svg", "Tên test hay thông báo lỗi: lỗi thật cần thông báo lỗi")
    band(bd, "thong_tin_test.svg", 5, rq=rqs(bd, "RQ3", "RQ4"))
    panels = [("SemFault-250 (nhãn đã chuẩn hóa)", "semfault", "repaired"), ("BugsInPy (31 lỗi thật)", "bugsinpy", "all")]
    bd.A("thong_tin_test.svg", viz.small_multiples(
        "tin-test", 30, 92, [(lab, key == "err") for key, lab, _ in CELLS],
        [(t, [(100 * float(d[(b, s, key)]["acc1"]), 100 * float(d[(b, s, key)]["acc3"]), c) for key, _, c in CELLS])
         for t, b, s in panels], label_w=300, panel_w=300, row_h=34, bar_h=27))
    bd.A("thong_tin_test.svg", _note(30, 296, ["Tên ẩn: test_1, test_2, … Trên: Acc@1, dưới (sáng hơn): Acc@3 (%). "
                                               "Gemini 3.8 Flash, trung bình 3 lần chạy."], size=12, gid="chu-giai-tin-test", w=900))
    sf = lambda key, k: _p(100 * float(d[("semfault", "repaired", key)][f"acc{k}"]))
    bi = lambda key, k: _p(100 * float(d[("bugsinpy", "all", key)][f"acc{k}"]))
    bd.A("thong_tin_test.svg", P("tin-test-giai-thich", 30, 330, 900, [
        ("SemFault-250", f"Tên test đã nói ý định bị vi phạm: ẩn tên mà giữ thông báo lỗi, Acc@3 vẫn {sf('anonerr', 3)}% "
                         f"(so với {sf('err', 3)}%)."),
        ("Lỗi thật", f"Tên test chung chung, thông báo lỗi mới là tín hiệu: bỏ thông báo lỗi, Acc@1 từ {bi('err', 1)}% "
                     f"xuống {bi('names', 1)}%."),
    ], size=15))

    # progress
    _title(bd, "tien_do_3.svg", "Tiến độ")
    bd.A("tien_do_3.svg", viz.progress_table("bang-tien-do-3", 40, 104, 880, progress_rows(3), row_h=42))
    bd.A("tien_do_3.svg", _note(40, 500, ["Đang hoàn thiện: dữ liệu và kết quả đã có, nhóm đang viết và kiểm tra lại."],
                                size=13, gid="chu-thich-tien-do-3", w=880))


def notes(bd) -> dict:
    m = bd._m
    d = inputs()
    sf = lambda key, k: _p(100 * float(d[("semfault", "repaired", key)][f"acc{k}"]))
    bi = lambda key, k: _p(100 * float(d[("bugsinpy", "all", key)][f"acc{k}"]))
    return {
        **({"slide_01": "Chào thầy và các bạn, nhóm M9 xin trình bày báo cáo tiến độ lần 3 của đề tài bằng chứng hay phỏng "
                        "đoán."} if bd.DECK == "lan3" else {}),
        "muc_luc_3": "Tuần vừa rồi nhóm so sánh FailLoc với SemLoc và tìm hiểu vì sao FailLoc thắng. Sau phần nhắc lại bài toán và "
                     "lần 2, nhóm giới thiệu ablation và phân rã Shapley, luồng của SemLoc khi bỏ điểm thưởng, ba mức prompt, năm "
                     "phương pháp và thiết kế thực nghiệm, rồi kết quả so sánh, ablation, phần đóng góp của tên test và thông báo "
                     "lỗi, kết quả phân rã và tiến độ.",
        "nhac_lai_3": f"Nhắc lại lần 2: nhóm chuẩn hóa nhãn bằng cách chạy test. {m('GtConfirmedN')} nhãn được test xác nhận, "
                      f"{m('GtCorrectedN')} nhãn được dời sang dòng mà bản sửa làm mọi test pass, và sau rà soát hai bước thì "
                      f"{m('LabaudAllMoved')} nhãn gốc bị dời. Nhóm cũng đề xuất ý tưởng FailLoc: hỏi LLM đúng một lần, kèm test "
                      "fail. Tuần này nhóm đo xem FailLoc so với SemLoc ra sao và vì sao.",
        "thong_tin_test": "Test fail đưa vào prompt hai thứ: tên test và dòng thông báo lỗi đầu tiên. Nhóm tách hai thứ này bằng "
                          "một thí nghiệm hai nhân hai: giữ hoặc ẩn tên test, có hoặc không có thông báo lỗi. Trên SemFault-250, "
                          f"tên test đã nói thẳng ý định bị vi phạm, nên ẩn tên mà giữ thông báo lỗi thì Acc@3 vẫn {sf('anonerr', 3)}%, "
                          f"gần với {sf('err', 3)}% của FailLoc. Trên 31 lỗi thật của BugsInPy, tên test chung chung, nên thông báo "
                          f"lỗi mới là tín hiệu chính: bỏ nó thì Acc@1 từ {bi('err', 1)}% xuống {bi('names', 1)}%. Vì vậy FailLoc "
                          "giữ cả hai.",
        "tien_do_3": "Về tiến độ, nội dung một và hai đã xong, cùng với so sánh chính và ablation. Lần 4 nhóm trình bày các hướng "
                     "bổ sung, ba cách thử độ bền, phân tích thất bại và đóng góp.",
    }
