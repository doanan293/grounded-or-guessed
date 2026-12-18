"""Check the evidence table (../Evidence/claims.csv) against the repository and write ../Evidence/CLAIMS.md.

For every claim: each number macro exists in ../Paper/generated/numbers.tex (its value is shown), each table/figure label
exists in the built paper (../Paper/paper-en/main.aux, with its number and page), each data file and script exists.
Exit 1 if anything is missing. No LLM call.

    python scripts/check_evidence.py
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
CLAIMS = REPO / "Evidence" / "claims.csv"
OUT = REPO / "Evidence" / "CLAIMS.md"
STATUS = {"verified": "Đã kiểm chứng", "partial": "Kiểm chứng một phần", "exploratory": "Thăm dò (đã tái lập)",
          "not_reproduced": "Chưa tái lập được", "planned": "Dự kiến"}


def labels(aux: Path) -> dict[str, tuple[str, str]]:
    text = aux.read_text(encoding="utf8", errors="replace") if aux.exists() else ""
    return {m[0]: (m[1], m[2]) for m in re.findall(r"\\newlabel\{((?:tab|fig):[^}]*)\}\{\{([^}]*)\}\{(\d+)\}", text)}


def check(rows: list[dict], macros: dict[str, str], labs: dict) -> tuple[list[str], list[list[str]]]:
    problems, table = [], []
    for r in rows:
        vals = []
        for m in filter(None, r["macros"].split(";")):
            if m not in macros:
                problems.append(f"{r['id']}: macro {m} not in numbers.tex")
            vals.append(f"`{m}` = {macros.get(m, '?')}")
        locs = []
        for lab in filter(None, r["paper"].split(";")):
            if lab not in labs:
                problems.append(f"{r['id']}: label {lab} not in the built paper")
                continue
            kind = "Bảng" if lab.startswith("tab:") else "Hình"
            locs.append(f"{kind} {labs[lab][0]} (tr. {labs[lab][1]})")
        for f in filter(None, r["data"].split(";") + r["script"].split(";")):
            if not (ROOT / f).exists():
                problems.append(f"{r['id']}: file {f} missing")
        if r["status"] not in STATUS:
            problems.append(f"{r['id']}: unknown status {r['status']}")
        data = "<br>".join(f"`Code/{f}`" if not f.startswith("..") else f"`{f[3:]}`" for f in r["data"].split(";") if f)
        script = "<br>".join(f"`Code/{f}`" for f in r["script"].split(";") if f)
        table.append([r["id"], r["rq"], r["claim"], ", ".join(locs), data, script, STATUS.get(r["status"], r["status"]),
                      "<br>".join(vals), r["note"]])
    return problems, table


def main() -> None:
    macros = dict(re.findall(r"\\newcommand\{(\\[A-Za-z]+)\}\{([^}]*)\}",
                             (REPO / "Paper" / "generated" / "numbers.tex").read_text(encoding="utf8")))
    rows = list(csv.DictReader(open(CLAIMS, encoding="utf8")))
    problems, table = check(rows, macros, labels(REPO / "Paper" / "paper-en" / "main.aux"))
    head = ["STT", "RQ", "Khẳng định khoa học", "Bảng/hình trong bài", "Dữ liệu nguồn", "Chương trình tái lập",
            "Trạng thái kiểm chứng", "Giá trị sinh từ dữ liệu", "Ghi chú"]
    lines = ["# Bảng đối chiếu khẳng định và bằng chứng", "",
             "Tệp sinh tự động bởi `Code/scripts/check_evidence.py` từ `Evidence/claims.csv`; không sửa tay.",
             "Số trang và số bảng lấy từ bản dựng `Paper/paper.pdf`. Giá trị là macro trong `Paper/generated/numbers.tex`.", "",
             "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(c.replace("|", "\\|") for c in row) + " |" for row in table]
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    lines += ["", "Tổng: " + "; ".join(f"{STATUS[k]} {v}" for k, v in counts.items()) + "."]
    OUT.write_text("\n".join(lines) + "\n", encoding="utf8")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print(f"{len(rows)} claims checked, wrote {OUT.relative_to(REPO)}")


if __name__ == "__main__":
    main()
