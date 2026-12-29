"""Validate the published counts for the missing-word experiment with the standard library."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "V6-restoring-neighbors.json"
    study = json.loads(path.read_text(encoding="utf-8"))
    for sample in study["split"].values():
        assert sample["n"] == sample["primary"][0] + sample["other"][0]
        assert sample["primary"][0] == sample["objects"]
    test = study["split"]["test"]
    for group, results in study["known"].items():
        n = test["primary"][0 if group == "all" else 2]
        for row in results.values():
            assert row["total"] == row["present"] + row["absent"] == n
            assert 0 <= row["correct"] <= row["known"] <= row["five"] <= row["present"]
            assert row["correct"] <= row["alerted"] <= n
            assert row["falseRemovedSeen"] <= row["falseRemoved"] <= n
        for pair, counts in study["transitions"][group].items():
            old, new = pair.split("_to_")
            both, gained, lost, neither = counts
            assert sum(counts) == n and min(counts) >= 0
            assert both + lost == results[old]["known"]
            assert both + gained == results[new]["known"]
    assert study["known"]["all"]["mixed"] == study["runs"]["baseline"]["stats"]["all"]
    for arm in ("phrase", "cue"):
        chosen, random = [study["runs"][arm + suffix] for suffix in ("", "Control")]
        for key in ("fit", "excluded", "groups", "removed"):
            assert chosen[key] == random[key]
        assert chosen["fit"] + chosen["excluded"] == study["split"]["fit"]["n"]
        assert chosen["groups"] + chosen["removed"] == study["split"]["fit"]["objects"]
    audit = study["attention"]
    assert study["armOrder"] == ["baseline", "phraseControl", "phrase", "cueControl", "cue"]
    assert audit["sourceGroups"] <= audit["eligible"] <= audit["reviewed"]
    raised = [r for r in audit["leads"].values() if r["alerts"][0]]
    assert len(raised) == audit["raised"] == audit["eligibleAlerts"][0] == 4
    for row in raised:
        assert row["ranks"][0] == 1 and row["ranks"][1::2] == [1, 1]
        assert min(row["ranks"][2::2]) > 1
        assert row["alerts"] == [True, True, False, True, False]
    for row in audit["leads"].values():
        assert len(row["exposure"]) == len(row["individualFirst"]) == len(row["ranks"]) == 5
        assert max(row["individualFirst"]) <= len(study["training"]["architectures"])
        assert 1 <= min(row["ranks"]) <= max(row["ranks"]) <= study["lists"]["spellings"]
    assert all(r["ranks"][0] > 1 for r in audit["controlRanks"].values())
    assert audit["leads"]["H22438"]["exposure"][2::2] == [0, 0]
    assert audit["leads"]["H6734"]["individualFirst"][0] == 0
    assert sum(all(r["alerts"]) for r in raised) == audit["allSurvived"] == study["confirmedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Checked source counts, paired changes, known mistakes and omitted phrases.")
