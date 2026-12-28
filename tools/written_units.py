"""Verify the printed controls, precision counts and exclusions for joined signs."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    d = json.loads((root / "results/V6-written-units.json").read_text("utf-8"))
    tests = d["known"]
    fit = d["training"]["detector"]
    for row in fit.values():
        assert row["n"] == sum(row["cats"].values())
    for name, (passed, n) in d["training"]["calibration"].items():
        assert n == fit["tune"]["cats"][name] and 0 <= passed <= n
    for name, row in tests.items():
        n = row["n"]
        assert 0 < row["groups"] <= n and 0 < row["types"] <= n
        assert 0 <= row["post"] <= min(row["pre"], row["gate"]) <= n
        assert row["postCorrect"] <= min(row["preCorrect"], row["gateCorrect"])
        for t in ("pre", "gate", "post"):
            assert 0 <= row[t + "Correct"] <= row[t] <= n
        if name in ("single", "graph", "newGraph", "fresh"):
            assert row["forced"] == row["preCorrect"] == 0
        else:
            assert row["preCorrect"] <= row["forced"] <= row["available"] <= n
        if "local" in row:
            key = "intact" if name == "single" else "picked"
            assert row[key] == row["local"] + row["gained"] - row["lost"]
    for name, counts in (("single", (3591, 105, 2)), ("fresh", (5214, 70, 2))):
        assert tuple(tests[name][k] for k in ("n", "pre", "post")) == counts
    double = [tests[k] for k in ("phrase", "newPhrase", "extra")]
    assert all(sum(r[k] for r in double) == v for k, v in d["doubleLabels"].items())
    assert sum(r["forced"] for r in double) == 106
    parts = d["concentration"]
    slices = [parts[k] for k in ("ancestorXin", "elderBrotherGeng", "others")]
    for name, field in (("total", "n"), ("raw", "forced"), ("accepted", "post"), ("exact", "postCorrect")):
        assert sum(v[name] for v in slices) == double[1][field]
    assert parts["others"]["total"] == 63 and parts["others"]["exact"] == 0
    pools = d["open"]["pools"]
    sizes = [pools[k]["n"] for k in ("all", "position", "adjacent", "deep")]
    assert sizes == [1914, 475, 377, 124]
    assert pools["all"]["kept"] == 1 and pools["adjacent"]["kept"] == 0
    for k in ("all", "rare", "two", "afterSmall", "beforeOld"):
        r = d["grammar"][k]
        assert 0 <= r["category"] + r["gains"] - r["losses"] == r["joint"] <= r["n"]
    assert d["grammar"]["stableKnown"] == d["grammar"]["stable"] == 0
    assert d["confirmed"] == 0
    print("Joined signs checked across seven sets and four evidence levels.")


if __name__ == "__main__":
    check()
