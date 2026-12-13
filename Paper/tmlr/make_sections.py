"""Build the anonymous TMLR sections from the arXiv sections (Paper/paper-en/sections), so there is one source text.

    python3 Paper/tmlr/make_sections.py     # writes Paper/tmlr/sections/*.tex (generated; do not edit by hand)
Only identifying text is changed: the first-author remark, repository and DOI links, and the CRediT section.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# floats moved to the appendix (after the references) to keep the main text near 12 pages; labels in evaluation.tex
APPENDIX = ["tab:inputs", "fig:pareto", "tab:static", "tab:addons", "tab:ren", "tab:fam", "tab:fail", "tab:bip", "tab:rq1", "fig:improvement", "fig:ablation", "tab:labaud", "tab:dec"]
SRC = HERE.parent / "paper-en" / "sections"
OUT = HERE / "sections"


def sub(text: str, old: str, new: str, name: str) -> str:
    if old not in text:
        sys.exit(f"{name}: expected text not found: {old[:60]!r}")
    return text.replace(old, new)


def move_floats(text: str) -> tuple[str, str]:
    """Cut the floats labelled in APPENDIX out of the text; return the shortened text and the cut floats."""
    moved = []
    for lab in APPENDIX:
        for m in re.finditer(r"\\begin\{(table\*?|figure\*?)\}.*?\\end\{\1\}", text, flags=re.S):
            if f"\\label{{{lab}}}" in m.group(0):
                moved.append(m.group(0))
                text = text[:m.start()] + text[m.end():]
                break
        else:
            sys.exit(f"float {lab} not found in evaluation.tex")
    return text, "\n\n".join(moved) + "\n"


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for f in sorted(SRC.glob("*.tex")):
        t = f.read_text(encoding="utf8")
        if f.name == "approach.tex":
            t = sub(t, "The first author overrode", "One author overrode", f.name)
        if f.name == "introduction.tex":
            t = sub(t, "Code, data and LLM logs: \\url{https://github.com/doanan293/grounded-or-guessed}.",
                    "Code, data and LLM logs are provided as anonymous supplementary material.", f.name)
        if f.name == "conclusion.tex":
            t = sub(t, "\\url{https://github.com/doanan293/grounded-or-guessed}, archived with the run outputs at\n"
                       "\\url{https://doi.org/10.5281/zenodo.24969419}; ",
                    "an anonymous repository, provided as supplementary material; ", f.name)
            t = re.sub(r"\\section\*\{Author Contributions \(CRediT\)\}.*?(?=\\section\*)", "", t, flags=re.S)
            i = t.index("\\section*{Data Availability}")   # data statement, models and AI use go after the references
            t, tail = t[:i], t[i:]
            (OUT / "availability.tex").write_text(tail, encoding="utf8")
        if f.name == "evaluation.tex":
            t, moved = move_floats(t)
            (OUT / "appendix.tex").write_text(moved, encoding="utf8")
        (OUT / f.name).write_text(t, encoding="utf8")
    leaks = [(f.name, m.group(0)) for f in OUT.glob("*.tex")
             for m in re.finditer(r"doanan293|zenodo|Doan Van|Huynh|HUST|Hanoi University", f.read_text(encoding="utf8"))]
    if leaks:
        sys.exit(f"identifying text left: {leaks}")
    print(f"wrote {len(list(OUT.glob('*.tex')))} sections to {OUT}")


if __name__ == "__main__":
    main()
