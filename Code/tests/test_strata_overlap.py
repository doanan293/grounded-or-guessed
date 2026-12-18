import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _strata():
    spec = importlib.util.spec_from_file_location("strata", ROOT / "scripts" / "strata.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_dev_overlap_marks_programs_sharing_a_template_cluster_with_dev():
    st = _strata()
    progs = sorted(st.CLUSTERS)
    a, b = progs[0], next(p for p in progs if st.CLUSTERS[p] != st.CLUSTERS[progs[0]])
    same = next((p for p in progs if p != a and st.CLUSTERS[p] == st.CLUSTERS[a]), None)
    dev = [same] if same else [a]
    test = [p for p in (a, b) if p not in dev]
    got = st.dev_overlap(test, dev)
    for p in test:
        assert got[p] == ("shared_with_dev" if st.CLUSTERS[p] in {st.CLUSTERS[d] for d in dev} else "test_only")
    assert got[b] == "test_only"


def test_dev_overlap_is_kept_out_of_the_holm_family():
    assert "dev_overlap" in _strata().NO_HET
