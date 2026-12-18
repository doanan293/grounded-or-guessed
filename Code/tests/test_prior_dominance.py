"""Proposition 1 (the guessed line always ranks first) and its corollary for the Shapley split, checked two ways:
on random score vectors, and on the decomposition the paper reports."""
import csv
import random
from pathlib import Path

from flx.decompose import PRIOR, component_scores
from flx.ranking import rank_of

ROOT = Path(__file__).resolve().parents[1]


def _sem(spectrum: dict[int, float], guess: int) -> dict:
    """SemLoc's released per-program record: spectrum scores with the prior already added at the guess."""
    released = dict(spectrum)
    released[guess] = released.get(guess, 0.0) + PRIOR
    return {"line_scores": {str(k): v for k, v in released.items()}, "fault_line_pred": guess, "constraint_scores": {}}


def test_prior_exceeds_every_spectrum_score():
    # spectrum scores are Ochiai (<= 1) times a granularity weight (<= 1), maxed over constraints
    assert PRIOR > 1.0


def test_guess_ranks_first_whatever_the_spectrum():
    rng = random.Random(0)
    for _ in range(2000):
        lines = rng.sample(range(1, 60), rng.randint(1, 25))
        spectrum = {ln: rng.choice([1.0, rng.random()]) for ln in lines}
        guess = rng.randint(1, 60)
        both = component_scores(_sem(spectrum, guess), {"tests": []}, frozenset({"guess", "spectrum"}))
        assert rank_of(both, [guess], ties="worst") == 1  # strictly first: no tie at the top


def test_corollary_spectrum_share_is_half_its_standalone_acc1():
    """phi_spectrum = Acc@1(no bonus) / 2 at Acc@1, so phi_guess = Acc@1(SemLoc) - Acc@1(no bonus) / 2."""
    no_bonus = {(r["gt"], r["subset"]): float(r["acc1_mean"]) for r in csv.DictReader(open(ROOT / "data" / "rq2_ours.csv"))
                if r["method"] == "semloc_no_prior"}
    rows = [r for r in csv.DictReader(open(ROOT / "data" / "rq_decomposition.csv"))
            if r["game"] == "semloc" and r["metric"] == "acc1" and (r["gt"], r["subset"]) in no_bonus]
    assert rows
    for r in rows:
        assert abs(2 * float(r["phi_spectrum"]) - no_bonus[(r["gt"], r["subset"])]) < 1e-3
        assert abs(float(r["phi_guess"]) + float(r["phi_spectrum"]) - float(r["full"])) < 1e-3
