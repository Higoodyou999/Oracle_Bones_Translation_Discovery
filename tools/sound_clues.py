"""Audit the scope of a conditional spelling test and its separate application."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    d = json.loads((root / "results/V6-sound-clues.json").read_text("utf-8"))
    t, c = d["test"], d["catalogue"]
    assert c["edges"] <= c["parsed"] <= c["entries"] == 9833
    assert c["inAlternatives"] == 17 and d["networks"] == 6
    assert d["train"] == {"n": 18274, "groups": 3974, "terms": 803}
    for z in t.values():
        assert 0 < z["groups"] <= z["n"]
        assert all(0 <= m <= z["n"] for m in z["top"].values())
        assert all(0 <= m <= 1 for m in z["macro"].values())
    assert not any(t["absent"]["top"].values())
    for parent, left, right in (("total", "present", "absent"), ("held", "retained", "expanded")):
        assert t[parent]["n"] == t[left]["n"] + t[right]["n"]
        for k, count in t[parent]["top"].items():
            assert count == t[left]["top"][k] + t[right]["top"][k]
    h, rare = t["held"], t["rareHeld"]
    assert h["n"] <= t["ambiguous"]["n"] <= t["present"]["n"] <= t["total"]["n"]
    assert (h["n"], h["groups"], h["families"], h["labels"]) == (1479, 1032, 37, 78)
    methods = ("frequent", "sample", "balanced", "compete")
    assert [h["top"][k] for k in methods] == [1278, 1385, 1386, 1385]
    assert [rare["top"][k] for k in methods] == [16, 42, 42, 37]
    assert rare["n"] == 80 and t["expanded"]["top"]["compete"] == 221
    assert t["retained"]["wrongExpansion"] == 44
    for name, delta in d["delta"].items():
        ref = {"sample": "sample", "balance": "balanced"}.get(name, "frequent")
        pool = t[name] if ref == "frequent" else h
        assert (pool["n"], pool["groups"]) == (delta["n"], delta["groups"])
        gain = delta["won"] - delta["lost"]
        assert gain == pool["top"]["compete"] - pool["top"][ref]
        lo, hi = delta["interval"]
        assert -1 <= lo <= gain / pool["n"] <= hi <= 1
    a = d["application"]
    f, q = a["counts"], a["outcome"]
    assert a["n"] >= f["n"] >= f["agree"] >= f["clue"] >= f["base"] == q["n"]
    assert q["n"] >= q["selected"] >= q["stable"] == a["independent"] == a["sameComponent"] == 8
    assert a["frames"] == 6 and q["eligible"] == a["replacement"] == d["confirmed"] == 0
    assert d["pair"] == {"n": 4, "right": 1, "unchanged": 2}
    assert d["union"] == {"plates": 104, "marks": 135, "centered": 102}
    for name, key in (("plates", "plates"), ("marks", "unassigned"), ("centered", "centered")):
        assert d["union"][name] == sum(v[key] for v in d["volumes"].values())
    for volume in d["volumes"].values():
        assert volume["hits"] <= volume["known"]
        assert volume["centered"] <= volume["unassigned"]
    print("Sound clues verified · 1,479 choices, 80 rare controls, eight changes withheld")


if __name__ == "__main__":
    check()
