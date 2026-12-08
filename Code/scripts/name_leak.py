"""How much do SemFault-250's test names alone point at the faulty line? A deterministic, LLM-free baseline: split
the failing tests' names into words, score every code line by how many of those words (matched on their first five
letters) occur among the line's identifiers, and rank lines by that score (ties at the mean position) →
data/name_leak.csv (test split; three label sets).

    python scripts/name_leak.py
If this lexical match alone reached FailLoc's accuracy, the names would leak the answer; the gap between the two is
what the LLM adds beyond word matching.
"""
import csv
import json
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from flx._semloc import SEMLOC_ROOT
from flx.direct_cov import failing_tests
from flx.gt import load_variants
from flx.score import score

ROOT = Path(__file__).resolve().parents[1]
BENCH = SEMLOC_ROOT / "benchmark"
STOP = {"test", "the", "and", "with", "when", "for", "not", "are", "is", "of", "to", "in", "on", "a", "an", "be",
        "by", "or", "no", "it", "its", "at", "as", "should", "still", "returns", "return", "gets", "get", "does"}


def words(text: str) -> set[str]:
    parts = re.findall(r"[A-Za-z]+", re.sub(r"([a-z])([A-Z])", r"\1 \2", text))
    return {w.lower()[:5] for w in parts if len(w) > 2 and w.lower() not in STOP}


def ranking(program: str) -> tuple[str, dict]:
    prog, test = BENCH / "programs" / f"{program}.py", BENCH / "testcases" / f"test_{program}.py"
    src = prog.read_text()
    names = set().union(*[words(t["name"]) for t in failing_tests(src, prog, test)] or [set()])
    scores = {}
    for i, line in enumerate(src.splitlines(), 1):
        code = line.split("#", 1)[0].strip()
        if code and not code.startswith(("def ", "import ", "from ", '"""', "'''")):
            scores[i] = float(len(names & words(code)))
    return program, scores


def main() -> None:
    test = json.loads((ROOT / "data" / "split.json").read_text())["test"]
    with ProcessPoolExecutor(8) as ex:
        rankings = dict(ex.map(ranking, test))
    variants = load_variants()
    rows = []
    for gt in ("original", "repaired", "reviewed"):
        progs = [p for p in test if p in variants[gt]]
        m = score(rankings, variants[gt], progs)
        rows.append({"gt": gt, "n": m["n"], "acc1": round(m["acc1"], 4), "acc3": round(m["acc3"], 4),
                     "acc5": round(m["acc5"], 4)})
        print(rows[-1])
    zero = sum(1 for s in rankings.values() if not any(s.values()))
    rows.append({"gt": "no_overlap", "n": zero, "acc1": "", "acc3": "", "acc5": ""})  # programs with no shared word
    with open(ROOT / "data" / "name_leak.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print("programs where no line shares a word with the failing tests' names:", zero)


if __name__ == "__main__":
    main()
