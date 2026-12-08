"""Báo cáo lần 4 (≤ 18 trang): the fourth week, additions, robustness and contributions. A recap of lần 3 (FailLoc
beats SemLoc, thanks to the failing tests), the additions (CovGate, FailLoc+Vote, FailLoc+Cov with its flow page,
FailLoc+Verify), the RQ4 design and results (BugsInPy, renaming, six model families), the failure analysis, the
improvement summary, the contributions and the progress table.
Most pages are built in story_lan2 and story_baove; this module builds the agenda, the recap and the progress table."""
import viz
from story_common import MAIN, ROOT, _csv, _note, _title, cite, progress_rows
from story_lan3 import agenda
from viz import ORANGE, _p, _r

LAN4 = [("slide_01.svg", 1), ("muc_luc_4.svg", 22), ("bai_toan.svg", 22), ("nhac_lai_4.svg", 22),
        ("bo_sung.svg", 22), ("luong_cov.svg", 22), ("rq3_thiet_ke.svg", 22), ("bo_sung_kq.svg", 22),
        ("verify_bv.svg", 22), ("bugsinpy.svg", 22), ("doi_ten.svg", 22), ("ho_mo_hinh.svg", 22),
        ("that_bai_bv.svg", 22), ("cai_tien_2.svg", 22), ("dong_gop_2.svg", 22),
        ("tien_do_4.svg", 22), ("slide_30.svg", 30)]


def _acc():
    rq2 = {(r["gt"], r["method"]): r for r in _csv(ROOT / "data" / "rq2_ours.csv") if r.get("subset", "all") == "all"}
    return lambda g, mm, k=1: 100 * float(rq2[(g, mm)][f"acc{k}_mean"])


def pages(bd) -> None:
    P = viz.panel
    acc = _acc()

    agenda(bd, "muc_luc_4.svg", "Nội dung trình bày lần 4", [
        ("", "Nhắc lại bài toán và lần 3", "Định vị lỗi, Acc@k; FailLoc hơn SemLoc nhờ test fail"),
        ("3", "Cải tiến", "FailLoc+Cov, CovGate, FailLoc+Vote, FailLoc+Verify"),
        ("4", "Thực nghiệm", "Ba cách thử độ bền (RQ4)"),
        ("5", "Kết quả", "Độ bền, phân tích thất bại, chi phí"),
        ("", "Đóng góp và tiến độ", "Bốn đóng góp trả lời bốn RQ; tiến độ")])

    # recap of report 3: FailLoc beats SemLoc on the normalized labels
    _title(bd, "nhac_lai_4.svg", "Nhắc lại lần 3: phương pháp FailLoc hơn phương pháp SemLoc")
    grid = [["Phương pháp", "Acc@1", "Acc@3"]] + [[cite(mm)] + [f"{_p(acc('repaired', mm, k))}%" for k in (1, 3)] for mm in MAIN]
    bd.A("nhac_lai_4.svg", bd.table("lan3", 40, 104, [250, 95, 95], grid, row_h=40, head_h=40, fs=14))
    fy = 104 + 40 + 40 * MAIN.index("llm_tests")
    bd.A("nhac_lai_4.svg", viz._g("khung-failloc-lan3", 40, fy, 440, 40, [_r(40, fy, 440, 40, "none", stroke=ORANGE, rx=0, sw=3.5)]))
    bd.A("nhac_lai_4.svg", _note(40, 374, ["Nhãn đã chuẩn hóa, tập test, Gemini 3.8 Flash,", "trung bình 3 lần chạy."],
                                 size=13, gid="nguon-lan3", w=440))
    bd.A("nhac_lai_4.svg", P("lan3-tom-tat", 500, 104, 430, [
        ("Lần 3 đã trả lời", "FailLoc thắng nhờ test fail (tên test và thông báo lỗi), không nhờ độ phủ."),
        ("Còn hai câu hỏi", "1. Thêm phức tạp vào FailLoc hay SemLoc có giúp không?"),
        ("", "2. Kết quả có giữ trên lỗi thật, mã đổi tên, mô hình khác? (RQ4)"),
    ], size=15, h=232))

    # progress
    _title(bd, "tien_do_4.svg", "Tiến độ")
    bd.A("tien_do_4.svg", viz.progress_table("bang-tien-do-4", 40, 104, 880, progress_rows(4), row_h=42))
    bd.A("tien_do_4.svg", _note(40, 500, ["Có bản nháp: bài báo đã viết xong bản đầu, nhóm hoàn thiện cho buổi bảo vệ."],
                                size=13, gid="chu-thich-tien-do-4", w=880))


def notes(bd) -> dict:
    acc = _acc()
    return {
        **({"slide_01": "Chào thầy và các bạn, nhóm M9 xin trình bày báo cáo tiến độ lần 4 của đề tài bằng chứng hay phỏng "
                        "đoán."} if bd.DECK == "lan4" else {}),
        "muc_luc_4": "Tuần vừa rồi nhóm thử các hướng bổ sung, kiểm chứng độ bền và tổng kết đóng góp. Sau phần nhắc lại bài toán "
                     "và lần 3, nhóm trình bày bốn hướng bổ sung và luồng của FailLoc+Cov, ba cách thử độ bền, kết quả bổ sung, độ bền, "
                     "phân tích thất bại, rồi đóng góp và tiến độ.",
        "nhac_lai_4": f"Nhắc lại lần 3: phương pháp FailLoc, một lượt gọi LLM kèm test fail, đạt Acc@1 "
                      f"{_p(acc('repaired', 'llm_tests'))}%, so với {_p(acc('repaired', 'semloc'))}% của SemLoc, trên nhãn đã "
                      "chuẩn hóa, và nó thắng nhờ thông tin của test fail. Còn hai câu hỏi: thêm phức tạp có giúp không, và kết "
                      "quả có bền không.",
        "tien_do_4": "Về tiến độ, ba nội dung đầu đã xong; bài báo arXiv đã có bản nháp. Trước buổi bảo vệ, nhóm hoàn thiện bài "
                     "báo bản cuối và rà soát lại toàn bộ số liệu.",
    }
