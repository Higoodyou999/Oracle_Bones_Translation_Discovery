"""Verify the comparisons without downloading the research collection."""
from pathlib import Path
import json


def check_row(r):
    assert 0 <= r["won"] <= r["n"] - r["pre"]
    assert 0 <= r["lost"] <= r["pre"] <= r["n"]
    assert r["won"] + r["pre"] == r["lost"] + r["post"]
    assert r["won"] + r["lost"] <= r["used"] <= r["n"]
    if "rightGroup" in r:
        g, w, b = (r[key] for key in ["rightGroup", "rightWord", "rightBoth"])
        assert max(0, g + w - r["used"]) <= b <= min(g, w)
        assert max(g, w) <= r["used"]
        assert r["pre"] <= r["priorFive"] <= r["n"]
        assert r["post"] <= r["afterFive"] <= r["n"]


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-independent-comparisons.json"
    d = json.loads(path.read_text(encoding="utf8"))
    assert d["training"]["links"] == 12 * d["plan"]["train"]["rows"]
    for side, modes in d["runs"].items():
        for mode, results in modes.items():
            check_row(results["pair"])
            change = results["diff"]
            assert change["before"] == results["pair"]["post"]
            assert change["after"] == results["utility"]["all"]["post"]
            assert change["gained"] - change["lost"] == change["after"] - change["before"]
            for rule in ["utility", "stable"]:
                panel = results[rule]
                total = panel["all"]
                assert total["pre"] == results["pair"]["pre"]
                assert total["n"] == d["plan"][side]["primary"]
                assert panel["noWord"]["n"] == d["plan"][side]["missing"]
                assert panel["noWord"]["post"] == panel["noWord"]["pre"] == 0
                assert panel["nonoverlap"]["n"] == panel["nonoverlap"]["used"]
                for r in panel.values():
                    check_row(r)
                    assert r["used"] <= total["used"]
            a = results["stable"]["all"]
            e = results["errors"]
            assert e["incorrectSet"] + e["wrongWordWithCorrectSet"] + a["rightBoth"] == a["used"]
            assert e["incorrectSet"] == a["used"] - a["rightGroup"]
            assert results["reuse"]["slots"] >= 8 * a["used"]
            assert results["reuse"]["groups"] <= d["plan"][side]["groups"]
            assert results["reuse"]["spellings"] <= a["used"]
            assert d["cutoffs"][mode]["stable"]["others"] == 7
    sites = d["open"]
    assert sites["positions"] + sum(sites["blocked"].values()) == 2771
    for mode, rows in sites["rows"].items():
        assert rows["tight"]["stable"] == 0
        for marks in rows.values():
            assert 0 <= marks["screen"] <= marks["stable"] <= marks["eight"]
            assert marks["eight"] <= marks["five"] <= marks["three"] <= sites["positions"]
            assert marks["sources"] <= sites["sources"]
    for plate, case in d["cases"].items():
        assert plate == case["plates"][0]
        assert case["strict"] <= len(set(case["plates"])) == len(case["plates"])
        assert case["frameTypes"] <= len(case["plates"])
    assert d["cases"]["H313"]["strict"] == 8
    assert d["cases"]["H313"]["frameTypes"] == 2
    assert d["confirmed"] == 0


if __name__ == "__main__":
    check()
    print("Independent comparisons verified")
