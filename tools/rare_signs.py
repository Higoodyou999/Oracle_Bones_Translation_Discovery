"""Rebuild the accounting for Notebook 44 from published aggregate counts."""
import json
from pathlib import Path


def check():
    folder = Path(__file__).resolve().parents[1] / "results"
    d = json.loads((folder / "V6-rare-signs.json").read_text(encoding="utf-8"))
    status = d["status"]
    assert status["comparisonsBefore"] + status["added"] == status["comparisons"] == 114
    assert status["confirmed"] == status["automaticChanges"] == 0
    s = d["search"]
    split = s["set"]
    assert split["shot"]["positions"] == s["references"] * s["classes"] == 336
    assert split["fit"]["labels"] == s["fit"] == 181
    assert split["test"]["positions"] - split["test"]["positive"] == 5936
    assert split["extra"]["positions"] + split["new"]["positions"] == 37108
    assert split["new"]["target"] == 0
    for first, five, at_rank in s["test"].values():
        assert 0 <= first <= five <= split["test"]["positive"]
        assert at_rank == sorted(at_rank) and len(at_rank) == 4 and at_rank[-1] <= s["classes"]
    assert s["test"]["dual"][:2] == [478, 580]
    assert s["test"]["raw"][:2] == [93, 220]
    assert len(s["direction"]) == 4
    for mode, panels in s["direction"].items():
        assert mode in ("both_both", "fixed_fixed", "both_fixed", "fixed_both")
        for name, row in panels.items():
            left, opposite = s["directionSources"][name]
            if left:
                wins, ties, total = row["ordering"]
                assert wins + ties <= total == left * opposite
                assert 0 <= row["score"] <= (split[name].get("positive") or split[name]["target"])
            else:
                assert name == "new" and row["score"] is None and row["ordering"] is None
            assert 0 <= row["recovered"] <= left
            assert 0 <= row["mistakes"] <= opposite
            strict = row["strict"]
            assert strict["accepted"] == strict["correct"] + strict["wrong"]
            assert strict["left_to_left"] <= strict["correct"] <= (row["score"] or 0)
            assert strict["rival_to_left"] <= strict["outside"] <= strict["wrong"]
    start = s["direction"]["both_both"]
    follow = s["direction"]["fixed_fixed"]
    assert start["test"]["score"] == s["test"]["dual"][0]
    assert start["test"]["strict"]["rival_to_left"] == len(s["originalErrors"]) == 3
    assert follow["test"]["strict"]["rival_to_left"] == 0
    assert start["extra"]["strict"]["wrong"] == 7 and follow["extra"]["strict"]["wrong"] == 51
    reverse = s["reciprocal"]
    for name in ("dev", "test", "new", "extra"):
        kept, hits, errors, labels = reverse[name]
        assert kept == hits + errors and labels <= hits <= reverse["queries"]
    assert reverse["new"][1] == 0
    z = s["overlap"]
    assert z["positionChecks"] == z["screened"] + z["other"] + z["contexts"]
    assert z["screened"] >= z["shortlisted"] >= z["topFive"] == len(s["sites"])
    assert z["first"] == z["promoted"] == 0
    p = d["grammar"]["panels"]
    assert p["all"]["n"] == d["grammar"]["groups"]["held"]
    assert p["newAllInputs"]["n"] <= p["newInput"]["n"] <= p["all"]["n"]
    assert p["sixVerbs"]["n"] == 42 and p["sixVerbs"]["heldRole"] == 3
    for v in p.values():
        assert 0 <= v["first"] <= v["five"] <= v["n"]
        assert all(0 <= v[k] <= v["n"] for k in ("words", "literal", "ties", "noanimals", "heldRole"))
    deer = d["grammar"]["deer"]
    row = deer["anyPreceding"]
    assert row["capture"] + row["pursuit"] + row["shoot"] + row["other"] == row["n"]
    assert deer["withModal"]["n"] == deer["withModal"]["capture"] <= row["capture"]
    f = deer["family"]
    assert f["positions"] == f["earlierUses"] + f["abbreviated"]
    t = d["images"]["tests"]
    assert sum(v["n"] for v in t.values()) == 1397
    for tag in ("bound", "two"):
        v = t[tag]
        assert v["learned"] == v["fixed"] + v["gained"] - v["lost"]
        assert v["detectedExact"] <= v["learned"] <= v["covered"] <= v["n"]
        assert v["strictExact"] <= v["strict"] <= v["two"]
    assert t["bound"]["strict"] == 1 and t["bound"]["strictExact"] == 0
    e = d["edition"]
    assert e["participantUses"] + e["divisionConflicts"] + e["remaining"] == e["positions"]


if __name__ == "__main__":
    check()
    print("Verified retrieval, direction controls, language comparisons and component counts.")
