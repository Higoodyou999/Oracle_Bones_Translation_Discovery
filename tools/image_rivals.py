"""Check the public summaries of image competition and contextual roles."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "V6-image-rivals.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    g = d["gallery"]
    assert sum(g["sourcesPerLabel"].values()) == g["labels"] == 972
    assert g["positions"] >= g["groups"] >= g["labels"] > g["added"]
    fit = d["fit"]
    assert fit["development"] == sum(fit[k] for k in (
        "priorHoldPositions", "excludedAdditional", "fitted", "cutoff"))
    assert fit["developmentSources"] == sum(fit[k] for k in (
        "priorHoldSources", "fittedSources", "cutoffSources"))
    assert fit["modelsReloaded"] and fit["eligibleWithdrawals"] <= fit["cutoff"]
    panels = d["panels"]
    assert set(panels) == {"cold", "test", "future"}
    for panel in panels.values():
        for subset, counts in panel.items():
            assert counts["top"] <= counts["five"] <= counts["available"]
            assert counts["available"] + counts["absent"] == counts["n"]
            assert counts["n"] <= panel["primary"]["n"]
            for method in fit["thresholds"]:
                x = counts[method]
                assert min(x.values()) >= 0
                assert x["accepted"] == x["correct"] + x["falseAvailable"] + x["falseMissing"]
                assert x["accepted"] <= counts["eligible"] and x["correct"] <= counts["top"]
                assert x["falseMissing"] <= counts["absent"]
                assert x["falseWithheld"] <= x["falseRemoved"] <= counts["eligibleRemoved"]
                assert x["falseRemoved"] - x["falseWithheld"] <= counts["absent"]

    def totals(subset, rule):
        return tuple(sum(v[subset][rule][k] for v in panels.values())
                     for k in ("accepted", "correct", "falseRemoved"))

    assert totals("primary", "learned") == (226, 223, 19)
    assert totals("primary", "previous") == (96, 89, 14)
    assert totals("primary", "gap") == (110, 109, 4)
    assert totals("unseen", "learned") == (9, 6, 8)
    assert totals("unseen", "previous") == (9, 6, 3)
    assert panels["future"]["primary"]["n"] == 753
    stable = d["stable"]
    assert stable["missing"] == sum(panels[t]["primary"]["absent"] for t in ("cold", "test"))
    assert stable["alsoBothViews"] <= stable["bothRemoved"] <= stable["missing"]
    roles = d["roleTask"]
    for key in ("source", "withheld", "additional"):
        row = roles[key]
        assert len(row["matrix"]) == len(roles["classes"])
        assert [sum(a) for a in row["matrix"]] == row["distribution"]
        assert [a[j] for j, a in enumerate(row["matrix"])] == row["hits"]
        assert sum(row["hits"]) == row["exact"] <= row["total"] == sum(row["distribution"])
    for key in ("source", "withheld"):
        for case in ("indexed", "beforeSui"):
            assert sum(roles[case][key]) == roles[case]["n"]
        assert roles["beforeSui"][key][0] == 2
    open_set = d["open"]
    comparison = open_set["comparison"]
    assert comparison["stillFirstAfterRemoval"] <= comparison["first"] <= comparison["count"]
    assert comparison["stillFirstAfterRemoval"] <= comparison["firstAfterBothRemoved"] <= comparison["count"]
    assert comparison["accepted"] == open_set["automaticAssignments"] == 0
    assert open_set["focusReview"] == d["confirmedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Image competition, withheld answers and role counts checked.")
