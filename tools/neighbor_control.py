"""Validate overlap, context controls and review counts for Notebook 43."""
from collections import Counter
from math import comb, isclose
import json
from pathlib import Path


def check():
    folder = Path(__file__).resolve().parents[1] / "results"
    data = json.loads((folder / "V6-neighbor-control.json").read_text(encoding="utf-8"))
    previous = json.loads((folder / "V6-two-dates.json").read_text(encoding="utf-8"))
    spec = data["design"]
    known = data["known"]
    test = known["unseen"]
    words = known["byLabel"]
    assert len(words) == spec["known"]["words"] == 29
    assert spec["known"]["groups"] == spec["known"]["n"]
    assert spec["referenceCount"] * len(words) + test["queries"] == spec["known"]["n"]
    assert test["skipped"] == 0
    for part in ["dev", "test", "all"]:
        cells = [v for v in words.values() if part == "all" or (part == "test") == v["test"]]
        row = test[part]
        assert len(cells) == row["classes"]
        assert sum(v["n"] for v in cells) == row["n"]
        assert sum(v["first"] for v in cells) == row["hits"][-1]
        assert sum(v["five"] for v in cells) == row["top5"][-1]
        assert all(0 <= v["first"] <= v["five"] <= v["n"] for v in cells)
        macro = sum(v["first"] / v["n"] for v in cells) / len(cells)
        assert isclose(macro, row["macro"][-1])
    assert test["test"]["selective"] == [2, 0, 0] and test["test"]["agree"] == [17, 5, 7]
    assert test["test"]["hits"][-1] == 46 and words["疒"]["five"] == 0
    for model in known["roles"].values():
        cells = model["groups"].values()
        assert sum(n for n, _ in cells) == spec["roles"]["n"]
        assert sum(x for _, x in cells) == model["hits"][-1]
    open_set = data["disputed"]
    assert open_set["cases"] == 8 and comb(8, 4) // 2 == 35
    assert open_set["modes"]["order"]["rank"] == 1
    assert open_set["modes"]["noDirect"]["rank"] == 15
    assert open_set["modes"]["order"]["hits"] == open_set["modes"]["order"]["literal"] == 7
    assert open_set["modes"]["noDirect"]["hits"] == 4
    assert open_set["all"] == spec["queries"]["n"] and open_set["strict"] == 0
    ten = data["ten"]
    total = comb(6, 4) * comb(10, 4)
    for arm, axis in [("order", 0), ("noDirect", 1)]:
        controls = data["controls"][arm]
        for left, right, n, win, seven, eight, wide in controls.values():
            assert comb(left, 4) * comb(right, 4) == n
            assert 0 <= win <= n and 0 <= wide <= n and 0 <= eight <= seven <= n
        cells = ten[arm]
        assert len(set((r, h) for r, h, _ in cells)) == len(cells)
        assert all(1 <= r <= 35 and 0 <= h <= 8 and count > 0 for r, h, count in cells)
        assert sum(c for _, _, c in cells) == total
        sizes = Counter()
        wins = Counter()
        for r, hits, count in cells:
            sizes[hits] += count
            wins[int(r == 1)] += count
        assert controls["十·牛"][:6] == [6, 10, total, wins[1], sizes[7] + sizes[8], sizes[8]]
        for key, dim, target in [("best", 2, wins), ("items", 9, sizes)]:
            matrix = ten["paired"][key]
            assert len(matrix) == dim and all(len(line) == dim for line in matrix)
            assert all(isinstance(n, int) and n >= 0 for line in matrix for n in line)
            view = matrix if axis == 0 else zip(*matrix)
            assert list(map(sum, view)) == [target[i] for i in range(dim)]
    assert ten["paired"]["best"] == [[2, 0], [3110, 38]]
    assert sum(sum(r[7:]) for r in ten["paired"]["items"][7:]) == 6
    register = data["screening"]
    assert register["start"] == previous["summary"]["all"]
    step = register["step"]
    assert register["start"]["n"] - register["rolesOnHold"] - register["ritualOnHold"] == step["n"]
    assert step["n"] - register["contextReview"] == register["current"]["n"] == 192
    assert register["current"]["max"] < 8 and register["current"]["more"] == 0
    assert register["long"]["n"] <= register["current"]["n"]
    notes = register["reader"]
    assert notes["before"] == previous["reader"]["comparisons"]
    assert notes["before"] + notes["roleAndShape"] + notes["context"] == notes["all"] == 97
    assert data["newReadings"] == 0


if __name__ == "__main__":
    check()
    print("Verified masked word tests, numeral controls and the position register.")
