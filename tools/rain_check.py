"""Reconcile the denominators in the paired-sign and unfamiliar-family study."""
import json
from math import isclose
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    d = json.loads((root / "results/V6-rain-check.json").read_text("utf-8"))
    panes = d["layout"]["checks"]
    assert d["layout"]["excluded"] == 1
    assert [d["layout"]["totals"][str(k)]["n"] for k in range(3)] == [1800, 330, 1799]
    for test in panes.values():
        assert test["n"] == sum(test["totals"])
        for key, matrix in test["matrix"].items():
            assert [sum(row) for row in matrix] == test["totals"]
            assert sum(row[k] for k, row in enumerate(matrix)) == test["correct"][key]
            balanced = sum(row[k] / sum(row) for k, row in enumerate(matrix)) / len(matrix)
            assert isclose(balanced, test["balanced"][key])
    assert panes["fresh"]["matrix"]["joint"][1] == [50, 31, 11]
    combined = d["combined"]
    for part in combined.values():
        assert part["n"] == sum(part["rows"])
        assert part["rawExact"] <= part["covered"] <= sum(part["rows"][1:])
        for g in part["gates"].values():
            assert g["n"] == g["split"] + g["extras"] + g["exact"]
            assert g["both"] <= min(g["exact"], g["placement"])
            assert g["split"] <= part["rows"][0] and g["n"] <= part["n"]
    for total, pieces in (("all", ("fresh", "familiar")),
                          ("all", ("single", "compact", "separate")),
                          ("fresh", ("newSingle", "newCompact", "newSeparate"))):
        block = combined[total]
        assert block["n"] == panes[total]["n"]
        for rule, stats in block["gates"].items():
            for k, count in stats.items():
                if k != "groups":
                    assert count == sum(combined[t]["gates"][rule][k] for t in pieces)
    filters = combined["all"]["gates"]
    assert (filters["parts"]["split"], filters["layout"]["split"]) == (45, 2)
    assert (filters["parts"]["exact"], filters["layout"]["exact"]) == (293, 234)
    gallery = d["recognition"]
    assert gallery["intact"]["n"] == gallery["covered"]["n"] + gallery["missing"]["n"]
    assert gallery["forced"]["single"]["n"] == gallery["intact"]["n"] == 5052
    wet = d["weather"]
    for test in (wet["fresh"], wet["unique"]):
        assert test["correct"] <= test["keep"] <= test["n"]
        assert test["falseWhenRemoved"] <= test["n"]
        assert max(test["top"].values()) <= test["n"]
    assert wet["clear"] == wet["distinct"] == 3 and wet["verified"] == 0
    t = d["transfer"]
    for subset, cases in (("fresh", t["exposure"]), ("small", t["exposure"][:3])):
        result = t[subset]
        for field in ("n", "labels"):
            assert sum(s[field] for s in cases) == result[field]
        key = "top" if subset == "fresh" else "hits"
        for method in ("text", "image", "joint"):
            assert sum(s["hits"][method] for s in cases) == result[key][method]
    test = t["fresh"]
    all_substitutions = t["swap"]["all"]
    assert all_substitutions["n"] == test["n"] == 948
    assert all_substitutions["components"] <= all_substitutions["clues"] == test["families"]
    for metric in ("micro", "macro"):
        for method, score in all_substitutions[metric].items():
            model = "joint" if method.startswith("other") else method
            expected = test["macro"][model] if metric == "macro" else test["top"][model] / test["n"]
            assert isclose(expected, score["real"])
            assert isclose(score["real"] - score["alternate"], score["difference"])
            if metric == "micro":
                mean = sum(s["expected"][method] for s in t["exposure"]) / test["n"]
                assert isclose(score["alternate"], mean)
    assert t["missing"]["strict"] == 0 and t["missing"]["n"] == 11
    assert d["review"]["n"] == 7 and d["review"]["groups"] == 6
    assert d["review"]["passed"] == d["review"]["same"] == d["confirmed"] == 0


if __name__ == "__main__":
    check()
    print("Verified the layout, rain and hidden-family comparisons.")
