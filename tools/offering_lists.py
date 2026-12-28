"""Check the aggregate offering-list and early-print study with the standard library."""
import json
from pathlib import Path


def total_index(vectors):
    if len(vectors) != 3 or any(len(v) != 2 for v in vectors):
        raise ValueError("Expected three pairs")
    for i, v in enumerate(vectors):
        other = [pair for n, pair in enumerate(vectors) if n != i]
        if list(map(sum, zip(*other))) == v:
            return i
    return None


def check():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "results/V6-offering-lists.json").read_text("utf-8"))
    model = data["model"]
    assert model["networks"] == 2 * len(model["fitByFold"]) == 8
    assert len(model["roles"]) == 8
    for row in model["controls"].values():
        assert row["text"] + row["gained"] - row["lost"] == row["counts"]
        assert 0 <= row["gained"] <= row["n"] - row["text"]
        assert 0 <= row["lost"] <= row["text"] <= row["n"]
    before = [model["controls"][k] for k in ("before歲", "before伐")]
    assert [sum(r[k] for r in before) for k in ("counts", "n")] == [1, 12]
    high = model["H32090"]["varied"]
    assert (high["sources"], high["counts"], high["balancedcounts"]) == (11, "number", "rite")
    a = data["amounts"]
    assert a["lines"] == 16121 and a["pairs"] == 20
    for k, expected in (("adjacent", (9, 8)), ("strict", (7, 8))):
        h = a["contacts"][k]
        assert sum(h.values()) == a["pairs"]
        assert (h["both"] + h["case"], h["both"] + h["control"]) == expected
    seen = {}
    for row in a["lists"]:
        result = total_index(row["vectors"])
        assert result == row["sumIndex"]
        seen[row["plate"]] = result
    assert seen == {"H32090": 0, "H32099": 0, "H32087": None}
    for k in ("narrow", "wider"):
        assert len(a["lists"]) == a[k]["three"]
        assert sum(v is not None for v in seen.values()) == a[k]["aligned"]
    im = data["images"]
    for k, v in (("whole", 72), ("part", 59)):
        r = im["registration"][k]
        assert (r["right"], r["expected"], r["false"], r["other"]) == (v, 75, 0, 225)
    d = im["detail"]
    assert (d["aligned"], d["false"], d["n"]) == (279, 9, 282)
    paired = im["examples"]["H32107"]
    assert paired["U56"]["surface"] == [False, True, True]
    assert paired["L69"]["surface"] == [True, False, False]
    assert im["examples"]["H5458"]["II31"]["surface"] == [False]
    assert im["examples"]["H32090"]["II44"]["surface"] == [True, True, True]
    assert data["confirmed"] == 0
    print("Verified the offering amounts, matched comparisons and partial print coverage.")


if __name__ == "__main__":
    check()
