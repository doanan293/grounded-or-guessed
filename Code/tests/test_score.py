from flx.score import score, to_scores


def test_ranked_list_has_no_ties_and_misses_count():
    gt = {"a": [7], "b": [3], "c": [1]}
    rankings = {"a": [7, 2, 9], "b": [5, 4, 3, 8], "d": [1]}   # c absent → miss
    m = score(rankings, gt, ["a", "b", "c"])
    assert to_scores([7, 2])[7] > to_scores([7, 2])[2]
    assert m["acc1"] == 1 / 3 and m["acc3"] == 2 / 3 and m["n"] == 3


def test_score_map_ties_take_the_mean_position():
    m = score({"a": {"1": 0.5, "2": 0.5, "3": 0.5}}, {"a": [2]}, ["a"])   # rank (1+3)/2 = 2
    assert m["acc1"] == 0 and m["acc3"] == 1
