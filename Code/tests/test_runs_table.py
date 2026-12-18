import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("runs_table", Path(__file__).resolve().parents[1] / "scripts" / "runs_table.py")
runs_table = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runs_table)


def test_run_model_is_the_model_that_served_most_successful_calls(tmp_path):
    log = tmp_path / "log.jsonl"
    recs = [
        {"run_id": "r", "model": "m", "served_model": "other", "error": "served by 'other'"},  # refused answer
        {"run_id": "r", "model": "m", "served_model": "other", "error": None},                # later replaced
        {"run_id": "r", "model": "m", "served_model": "m-served", "error": None},
        {"run_id": "r", "model": "m", "served_model": "m-served", "error": None},
        {"run_id": "s", "model": "x", "served_model": None, "error": "timeout"},              # no success at all
    ]
    log.write_text("\n".join(json.dumps(r) for r in recs) + "\n")
    assert runs_table.run_models(log) == {"r": "m-served", "s": "x"}
