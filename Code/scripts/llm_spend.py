"""What every LLM call of the study would cost at public API prices → data/llm_spend.csv, data/llm_spend_methods.csv.

    python scripts/llm_spend.py
Reads the gateway log runs/llm_log.jsonl (git-ignored; the CSVs are the committed record), drops cache hits and
failed calls, and prices the tokens with data/llm_prices.csv (USD per million tokens; a low
and a high price where sources disagree). Thinking tokens count as output. The calls themselves went through
subscription accounts, not the paid APIs: this is what a rerun through the paid APIs would cost. Every call is
counted, including pilots, parameter search on the dev split and label checks.
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
# requested model id → price key
MODEL = [(r"^gemini-3\.8-flash", "gemini-3.8-flash"), (r"^gemini-3\.5-flash-lite", "gemini-3.5-flash-lite"),
         (r"^claude-sonnet-5-5", "claude-sonnet-5-5"), (r"^claude-opus-5-5", "claude-opus-5-5"),
         (r"^claude-sonnet-4-6", "claude-sonnet-4-6"), (r"^gpt-6-luna", "gpt-6-luna"),
         (r"deepseek-v4\.1-flash", "deepseek-v4.1-flash"), (r"^gpt-oss-120b", "gpt-oss-120b")]
# run id prefix → method group (first match wins)
METHOD = [("pav_", "failloc_verify"), ("semloc_", "semloc"), ("bip_semloc_", "semloc"), ("pilot_", "semloc"),
          ("verify_gt", "label_check"), ("direct_", "failloc"), ("", "other")]


def _key(model: str) -> str:
    return next((k for rx, k in MODEL if re.search(rx, model.split("/")[-1])), "")


def main() -> None:
    prices = {r["model"]: r for r in csv.DictReader(open(DATA / "llm_prices.csv"))}
    by_model, by_method = defaultdict(lambda: [0, 0, 0]), defaultdict(lambda: [0.0, 0.0])
    for log in [ROOT / "runs" / "llm_log.jsonl"]:
        for line in open(log):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("cache_hit") or r.get("error"):
                continue
            k = _key(str(r.get("model") or ""))
            if not k:
                continue
            p, c = r.get("prompt_tokens") or 0, r.get("completion_tokens") or 0
            a = by_model[k]
            a[0] += 1; a[1] += p; a[2] += c
            run = re.sub(r"_r\d+$", "", str(r.get("run_id") or ""))
            m = next(g for pre, g in METHOD if run.startswith(pre))
            pr = prices[k]
            for i, side in enumerate(("lo", "hi")):
                by_method[m][i] += (p * float(pr[f"in_{side}"]) + c * float(pr[f"out_{side}"])) / 1e6
    rows = []
    for k, (n, p, c) in by_model.items():
        pr = prices[k]
        lo = (p * float(pr["in_lo"]) + c * float(pr["out_lo"])) / 1e6
        hi = (p * float(pr["in_hi"]) + c * float(pr["out_hi"])) / 1e6
        rows.append({"model": k, "name": pr["name"], "calls": n, "in_m": round(p / 1e6, 2), "out_m": round(c / 1e6, 2),
                     "usd_lo": round(lo, 2), "usd_hi": round(hi, 2)})
    rows.sort(key=lambda r: -r["usd_hi"])
    tot = {"model": "total", "name": "Total", **{f: sum(r[f] for r in rows) for f in ("calls", "in_m", "out_m", "usd_lo", "usd_hi")}}
    tot.update({f: round(tot[f], 2) for f in ("in_m", "out_m", "usd_lo", "usd_hi")})
    rows.append(tot)
    for r in rows:
        r["share"] = round(r["usd_lo"] / tot["usd_lo"], 4)
    with open(DATA / "llm_spend.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    with open(DATA / "llm_spend_methods.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["method", "usd_lo", "usd_hi", "share"])
        for m, (lo, hi) in sorted(by_method.items(), key=lambda kv: -kv[1][0]):
            w.writerow([m, round(lo, 2), round(hi, 2), round(lo / tot["usd_lo"], 4)])
    for r in rows:
        print(r)
    print(open(DATA / "llm_spend_methods.csv").read())


if __name__ == "__main__":
    main()
