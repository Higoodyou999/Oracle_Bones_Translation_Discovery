"""Recompute the date and action comparisons from the public counts."""
from collections import Counter
import json
from pathlib import Path


def balanced(values):
    good_time, missed, false_time, good_other = values
    return (good_time / (good_time + missed) + good_other / (good_other + false_time)) / 2


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-dates-and-actions.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    train, cohorts = data["training"], data["scores"]
    assert len(train["seeds"]) * len(train["variants"]) == 15
    assert train["panels"]["fit"]["n"] == 11017
    assert train["panels"]["fit"]["groups"] == 2903
    modes = ["near", "far"]
    choice = max(train["modes"], key=lambda v: sum(balanced(cohorts["dev"][k][v]) for k in modes))
    assert choice == "neighbor"
    for side, count in (("dev", 44), ("test", 136), ("transfer", 179), ("combined", 315)):
        cohort = cohorts[side]
        assert cohort["chosen"] == choice and cohort["count"] == count
        for k in modes:
            for variant, matrix in cohort[k].items():
                assert len(matrix) == 4 and min(matrix) >= 0 and sum(matrix) == count
                if side == "combined":
                    assert matrix == [sum(col) for col in zip(cohorts["test"][k][variant],
                                                               cohorts["transfer"][k][variant])]
            subsets = cohort[k + "BySubset"]
            for keys in ("子卯來至", ["branches", "modifier"], ["otherLine", "alone"]):
                assert [sum(col) for col in zip(*(subsets[b] for b in keys if b in subsets))] == cohort[k][choice]
    both = cohorts["combined"]
    assert both["groups"] == 302
    for k, wins, correct in (("near", 22, 17), ("far", 21, 13)):
        tests = both[k + "Panel"]
        score = both[k + "Pairs"][choice]
        assert Counter(x[0] for x in tests) == {"子": 10, "卯": 10, "來": 2}
        assert score["wins"] == sum(t[1] > t[2] + 1e-6 for t in tests) == wins
        assert score["both"] == sum(t[3] and not t[4] for t in tests) == correct
        for values in both[k + "Pairs"].values():
            assert values["wins"] + values["losses"] + values["ties"] == values["count"] == 22
        assert both[k + "Pairs"]["length"]["ties"] == 22
    assert both["far"][choice] == [166, 45, 2, 102]
    boxes = data["boxes"]
    assert boxes["tests"]["true"]["correctHigh"] == boxes["tests"]["true"]["high"] == 14
    assert boxes["tests"]["crossed"]["high"] == 0
    assert sum(boxes["checks"].values()) == boxes["survey"]["high"] == 11
    images = data["images"]
    assert images["baseGroups"] - images["combinedGroups"] == images["protected"] == 375
    assert sum(images["pairLabels"].values()) == images["shares"] == 440
    assert images["externalGroups"] - images["protectedGroups"] == images["remainingMaximum"] == 660
    searches = data["tracing"]
    assert searches["existing"] + searches["new"] == searches["addresses"] == 96
    assert data["accepted"] == 0


if __name__ == "__main__":
    check()
    print("Verified calendar comparisons, repeated images and blank-label review.")
