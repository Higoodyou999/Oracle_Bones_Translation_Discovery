"""Check the boundaries between layout, word roles and lexical discoveries."""
import json
from pathlib import Path


def check():
    folder = Path(__file__).resolve().parents[1] / "results"
    data = json.loads((folder / "V6-two-dates.json").read_text(encoding="utf-8"))
    previous = json.loads((folder / "V6-earlier-prints.json").read_text(encoding="utf-8"))
    assert data["previous"] == previous["summary"]
    protected, current = data["protected"], data["summary"]["all"]
    removed = sum(protected["counts"].values())
    assert removed == protected["noVote"] == protected["singleFailures"] == 45
    assert (protected["lines"], protected["sourceGroups"]) == (43, 39)
    assert data["previous"]["all"]["n"] - removed == current["n"] == 275
    assert (current["plates"], current["groups"], current["families"]) == (247, 235, 142)
    assert protected["strong"] == current["exact"] == data["discoveryClaims"] == 0
    assert protected["eligible"] == current["different"] == current["eight"] == 3
    assert data["summary"]["long"]["n"] <= protected["checked"] <= current["n"]

    roles = data["roles"]
    initial, tested, groups, words, pooled = roles["eligible"]
    assert initial == roles["rows"] == tested + 4
    assert groups <= roles["sources"] <= initial
    assert sum(roles["heldOutSpellings"]) == words == 128
    assert roles["networks"] == 4 * len(roles["heldOutSpellings"])
    totals = {}
    for setting in ("base", "no_title"):
        run = roles["results"][setting]
        scores = {}
        for method, matrix in run["matrix"].items():
            assert len(matrix) == len(roles["classes"]) == 6
            assert all(len(row) == len(matrix) and min(row) >= 0 for row in matrix)
            counts = [sum(row) for row in matrix]
            assert sum(counts) == (tested if method == "single" else pooled)
            assert counts == totals.setdefault(method == "single", counts)
            scores[method] = sum(row[j] for j, row in enumerate(matrix))
        assert scores["mean"] + run["gained"] - run["lost"] == scores["pooled"]
        assert scores["pooled"] == (71 if setting == "base" else 70)
    ordinary = roles["results"]["ordinary"]
    assert ordinary["actionsOrObjects"] == sum(totals[False][2:4]) == 58
    assert ordinary["correct"] == ordinary["actionsOrObjectsRight"] == 5 < ordinary["n"] == 6
    assert roles["results"]["base"]["matrix"]["pooled"][0][0] == 3 < totals[False][0] == 13

    layout = data["layout"]
    assert sum(layout["folds"]) == layout["trainPairs"] == 1639
    assert layout["trainPairs"] - layout["additionalCuts"] == layout["original"]["split"]["any"]["n"]
    assert layout["networks"] == len(layout["folds"]) * 2 == 10
    ix = layout["columns"].index
    center, direction, combined = [ix(k) for k in ("prefix centroid", "directional", "combined")]
    for experiment in (layout["original"], layout["crowded"]):
        for panels in experiment.values():
            for row in panels.values():
                assert 0 <= row["groups"] <= row["n"]
                for k in ("middle", "full", "ties"):
                    assert len(row[k]) == len(layout["columns"])
                for full, middle, ties in zip(row["full"], row["middle"], row["ties"]):
                    assert 0 <= full <= middle <= middle + ties <= row["n"]
                assert row["middle"][center] + row["gained"] - row["lost"] == row["middle"][direction]
    assert layout["original"]["reserved"]["contrasting"]["groups"] == 2
    panel = layout["crowded"]["ambiguous"]["all"]
    assert panel["n"] == panel["groups"] == 469
    assert [panel["middle"][j] for j in (center, direction, combined)] == [459, 468, 469]
    comparison = layout["comparison"]
    assert comparison["sourceCount"] == 1 and not comparison["changed"]
    assert comparison["stable"] == comparison["short"] == [comparison["applications"]] * 5
    reader = data["reader"]
    assert reader["earlierComparisons"] + reader["displayedLines"] == reader["comparisons"] == 73


if __name__ == "__main__":
    check()
    print("Verified the placement study, role tests and position register.")
