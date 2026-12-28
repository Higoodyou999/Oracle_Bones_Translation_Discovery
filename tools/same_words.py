"""Check all reported sample sizes, lost answers, agreement and hidden-family errors."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    d = json.loads((root / "results/V6-same-words.json").read_text("utf-8"))
    t = d["grammar"]
    g = t["results"]
    assert [(t["panels"][k]["n"], t["panels"][k]["groups"]) for k in ("fit", "cal", "test")] == [
        (23326, 4049), (3655, 543), (12188, 1750)]
    assert g["all"]["n"] == g["dual"]["n"] + g["other"]["n"]
    for r in g.values():
        assert r["tops"]["full"] - r["tops"]["single"] == r["won"] - r["lost"] == r["net"]
        if "ci" in r:
            assert r["ci"][0] <= 100 * r["net"] / r["n"] <= r["ci"][1]
    assert g["dual"]["net"] == 39 and g["opened"]["net"] == 22 and g["strict"]["net"] == 34
    assert g["all"]["ci"][0] < 0 < g["dual"]["ci"][0]
    p = d["panels"]
    assert sum(p[k]["g"] for k in ("learn", "tune")) == 543
    assert sum(p[k]["q"] + sum(p[k]["skips"].values()) for k in ("learn", "tune")) == 3655
    assert p["test"]["q"] + p["test"]["skips"]["pixels"] == 12188
    assert d["gallery"] == dict(n=6846, groups=3249, words=806, represented=805, six=327)
    assert d["tune"]["union"] <= d["tune"]["n"] * 0.005
    j = d["joint"]
    a = j["all"]
    assert (a["n"], a["ensemble"], a["draw"], a["combined"]) == (12087, 10136, 10224, 11042)
    assert j["other"]["n"] == a["n"] - 1 and j["other"]["combined"] == a["combined"]
    assert j["alternative"]["combined"] == 434 and j["collision"]["combined"] == 203
    assert j["noSix"]["accept"] == j["answerless"]["combined"] == 0
    assert j["answerless"]["n"] == 76
    for x in [d["tune"], *j.values(), *d["sensitivity"]]:
        assert x["combined"] - x["ensemble"] == x["rescued"] - x["spoilt"]
        assert 0 <= x["correct"] <= x["accept"] <= x["n"]
        errors = x["accept"] - x["correct"]
        assert max(errors, x["without"]) <= x["union"] <= errors + x["without"]
        if "stable" in x:
            assert x["right"] <= x["stable"] <= min(x["same"], x["accept"])
            assert x["missing"] <= x["without"]
            gain = 100 * (x["combined"] - x["ensemble"]) / x["n"]
            assert x["ci"][0] <= gain <= x["ci"][1]
    assert [a[k] for k in ("accept", "correct", "without", "union", "stable", "right", "missing")] == [
        4009, 3998, 71, 73, 3657, 3647, 58]
    for x in d["sensitivity"]:
        assert x["combined"] == a["combined"] + x["newOnly"] - x["lost"]
        assert x["newOnly"] + x["lost"] <= x["changed"]
    assert [x["changed"] for x in d["sensitivity"]] == [0, 439, 554]
    v = d["retrieval"]
    assert len(v["views"]) == 9
    assert [sum(w) for w in zip(*v["views"].values())] == [45, 28]
    assert v["scores"]["consistency"]["complete"] == 369 <= v["can"] == 388
    for row in (v["edge"], v["open"]):
        assert row["accepted"] - row["withheld"] == row["after"]
    r = d["review"]
    q = t["review"]
    assert r["current"] == q["prior"] + q["extra"] - q["removed"] == 406
    assert r["currentStable"] <= min(r["stable"], r["current"])
    assert len(r["three"]) <= r["both"] <= r["currentStable"]
    assert r["eligible"] == ["H32645", "H32673"]
    assert r["changed"] == ["H30940", "H32673"]
    assert r["totalRefs"] == 6 * r["passed"] - r["shared"] == 7
    assert r["inside"] == d["confirmed"] == 0


if __name__ == "__main__":
    check()
