"""Score any fault-localization output on SemFault-250 with the study's rules: three label sets, fixed dev/test split,
ties at the mean of the tied positions (scores within 1e-9 tie), a missing program or unranked fault counts as a miss.

    flx-score rankings.json [--labels original repaired reviewed] [--split test] [--ties average]
rankings.json: {"program": [line, line, ...]} (most suspicious first) or {"program": {"line": score, ...}}.
Installed with `pip install ./Code`; needs the SemLoc artifact in Code/third_party/semloc for the original labels.
"""
import argparse
import json
from pathlib import Path

from flx.ranking import metrics, rank_of

ROOT = Path(__file__).resolve().parents[2]


def to_scores(entry) -> dict[int, float]:
    """A ranked list becomes strictly decreasing scores (no ties); a score map is used as given."""
    if isinstance(entry, dict):
        return {int(k): float(v) for k, v in entry.items()}
    return {int(ln): -float(i) for i, ln in enumerate(entry)}


def score(rankings: dict, gt: dict[str, list[int]], programs: list[str], ties: str = "average") -> dict:
    ranks = {p: rank_of(to_scores(rankings[p]), gt[p], ties) for p in programs if p in rankings}
    return metrics(ranks, programs)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("rankings", type=Path)
    ap.add_argument("--labels", nargs="+", default=["original", "repaired", "reviewed"])
    ap.add_argument("--split", choices=["test", "dev", "all"], default="test")
    ap.add_argument("--ties", choices=["average", "first", "worst"], default="average")
    a = ap.parse_args(argv)
    from flx.gt import load_variants
    variants = load_variants()
    rankings = json.loads(a.rankings.read_text())
    split = json.loads((ROOT / "data" / "split.json").read_text())
    print(f"{'labels':10s} {'n':>4s} {'Acc@1':>6s} {'Acc@3':>6s} {'Acc@5':>6s}")
    for name in a.labels:
        gt = variants[name]
        progs = sorted(gt) if a.split == "all" else [p for p in split[a.split] if p in gt]
        m = score(rankings, gt, progs, a.ties)
        print(f"{name:10s} {m['n']:4d} {100 * m['acc1']:6.1f} {100 * m['acc3']:6.1f} {100 * m['acc5']:6.1f}")


if __name__ == "__main__":
    main()
