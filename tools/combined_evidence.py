"""Recompute the consistency and exclusion checks for the combined evidence study."""
from pathlib import Path
import json


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "V6-combined-evidence.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    plan = d["design"]
    assert plan["panels"] == len(plan["training"]) == 6
    assert plan["spellingCount"] * plan["referenceGroupsPerSpelling"] == plan["referenceSlots"]
    blind = d["unseen"]
    for size in ("three", "eight"):
        block = blind[size]
        assert block["one"] <= block["first"] <= block["five"] <= block["n"]
        for rule in ("strict", "paired", "both", "resilient"):
            hits, accepted, false = block[rule]
            assert 0 <= hits <= accepted <= block["n"]
            assert 0 <= false <= block["n"]
    assert blind["eight"]["resilient"] == [11, 11, 0]
    assert blind["three"]["resilient"] == [18, 18, 1]
    assert blind["rare"]["first"] <= blind["rare"]["top5"] <= blind["rare"]["available"]
    controls = blind["controls"]
    assert controls["available"]["n"] + controls["unavailable"]["n"] == 1039
    for panel in controls.values():
        for rows in panel["stats"].values():
            pieces = ["twoWeak", "oneWeak", "paired"]
            for j in (0, 1):
                assert sum(rows[t][j] for t in pieces) == rows["winner"][j]
            assert rows["winner"][1] == panel["n"]
            assert rows["onlyJointWeak"][1] <= rows["twoWeak"][1]
            assert rows["strong"][1] <= rows["triad"][1] <= rows["paired"][1]
    delete = d["referenceRemoval"]
    assert delete["present"]["joint"][:2] == controls["available"]["stats"]["normal"]["winner"][::-1]
    assert delete["removed"]["n"] == delete["present"]["n"]
    for part in ("present", "removed", "absent"):
        for arm in ("joint", "text"):
            data = delete[part][arm]
            assert len(data) == len(delete["columns"])
            calls, correct = data[::2], data[1::2]
            assert calls == sorted(calls, reverse=True)
            assert correct == sorted(correct, reverse=True)
            assert calls[0] == delete[part]["n"] and all(a <= b for a, b in zip(correct, calls))
            if part != "present":
                assert not any(correct)
    assert delete["present"]["joint"][-2:] == [153, 148]
    assert delete["removed"]["joint"][-2] == 18 and delete["absent"]["joint"][-2] == 4
    roles = d["role"]
    full = roles["full"]
    assert sum(map(sum, full["matrix"])) == full["rows"] == 750
    assert sum(row[i] for i, row in enumerate(full["matrix"])) == full["first"][0]
    assert list(map(sum, zip(*roles["sides"]))) == roles["roles"]
    assert roles["roles"][1] + roles["harm"][1] + full["miss"][1] == full["rows"]
    assert full["specific"] == [16, 34]
    for f, items in d["frames"]["counts"].items():
        for a, b, c, e in items.values():
            assert 0 <= e <= b <= a and e <= c <= a
        for j in (0, 2):
            assert items["separate"][j] + items["joined"][j] == items["all"][j]
        assert max(d["frames"]["spellingSources"][f].values()) <= items["all"][3]
    assert d["frames"]["spellingSources"]["佑□于"]["告"] == 0
    assert d["frames"]["spellingSources"]["□于父丁"]["告"] == 6
    assert len(d["leads"]["results"]) == d["status"]["queue"] == 3
    for item in d["leads"]["results"].values():
        assert all(1 <= rank <= plan["spellingCount"] for rank in item["original"] + item["after"])
        assert item["after"][0] > item["original"][0]
    assert d["audit"]["positions"] - d["audit"]["holds"] == delete["open"]["positions"]
    assert d["status"]["confirmed"] == d["status"]["automaticChanges"] == 0


if __name__ == "__main__":
    check()
    print("Combined evidence tests verified.")
