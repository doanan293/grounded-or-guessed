"""Holm-Bonferroni correction for the main comparison: FailLoc (llm_tests) against SemLoc.

Family: Acc@1 and Acc@3 on the four label sets (original, repaired, reviewed, verified_strict), all programs of the test
split. Input p-values are the paired McNemar p-values of data/rq2_ours.csv (the largest over the three repeats, the
conservative choice used throughout). Output: data/holm_main.csv. No LLM call."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GTS = ("original", "repaired", "reviewed", "verified_strict")


def holm(ps: list[float]) -> list[float]:
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def main() -> None:
    rows = {(r["gt"], r["method"]): r for r in csv.DictReader(open(ROOT / "data" / "rq2_ours.csv", encoding="utf8"))
            if r["subset"] == "all"}
    items = [(g, m, float(rows[(g, "llm_tests")][f"p_acc{m}_max"])) for g in GTS for m in (1, 3)]
    adj = holm([p for _, _, p in items])
    with open(ROOT / "data" / "holm_main.csv", "w", newline="", encoding="utf8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["gt", "metric", "p_raw", "p_holm", "family_size"])
        for (g, m, p), a in zip(items, adj):
            w.writerow([g, f"acc{m}", f"{p:.6g}", f"{a:.6g}", len(items)])


if __name__ == "__main__":
    main()
