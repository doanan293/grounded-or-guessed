"""Delete counterfactual outputs written around the time of an unrecovered LLM error so the next SemLoc pass
calls them again (successful calls are cached, so only the failed ones cost anything).
    python scripts/heal_unrecovered.py <workdir> <run_id>"""
import glob, json, os, sys
wd, rid = sys.argv[1], sys.argv[2]
last = {}
for l in open("runs/llm_log.jsonl"):
    if rid in l:
        d = json.loads(l)
        if d.get("run_id") == rid:
            last[d["key"]] = d
ts = [d["ts"] for d in last.values() if d.get("error")]
gone = 0
for f in glob.glob(f"{wd}/refined_base_cf/*.json"):
    if os.path.getsize(f) > 2 and any(abs(os.path.getmtime(f) - t) < 120 for t in ts):
        os.remove(f); gone += 1
print(rid, "errors", len(ts), "deleted", gone)
