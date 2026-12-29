"""Check matched cases, omissions, other vocabulary and the current review pool."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1] / "results"
    d = json.loads((root / "V6-missing-answers.json").read_text("utf-8"))
    prior = json.loads((root / "V6-when-outlines-match.json").read_text("utf-8"))
    study = d["study"]
    assert study["networks"] == 3 * (study["terms"] + 1) == 51
    assert d["transfer"]["networks"] == 31 * 3
    assert sum(d["uses"].values()) == 76
    for x in d["removals"].values():
        assert x["all"] == x["remaining"] + x["excluded"]
        assert x["excluded"] == x["direct"] + x["related"]
    assert study["training"] == d["removals"]["fit"]["remaining"] == 23108
    assert d["removals"]["fit"]["direct"] == 34
    assert d["removals"]["reference"]["excluded"] == 5
    assert d["removals"]["image"]["excluded"] == 0
    n = study["current"]
    assert n == d["removals"]["test"]["panelAfter"] == 432
    assert study["previous"] - n == 13
    for field, x in d["pairs"].items():
        assert x["earlier"] == x["kept"] + x["lost"]
        assert x["revised"] == x["kept"] + x["gained"]
        assert x["revised"] + x["lost"] <= n
        delta = 100 * (x["revised"] - x["earlier"]) / n
        assert round(delta, 4) == x["percentagePoints"]
        assert x["interval"][0] <= delta <= x["interval"][1], field
    assert d["pairs"]["accepted"]["interval"][0] < 0 < d["pairs"]["accepted"]["interval"][1]
    for condition in ("full", "absent"):
        for rule in ("any", "shortlist"):
            def get(stage):
                a = d["matched"][stage][condition][rule]
                return a["both"] if rule == "any" else a

            assert get("original") == [a + b for a, b in zip(get("matched"), get("excluded"))]
            assert get("matched") == get("gallery")
    labels = d["labels"]
    assert len(labels) == 16 and sum(x["n"] for x in labels) == n
    assert sum(x["right"] for x in labels) == d["pairs"]["text"]["revised"] == 107
    assert sum(x["passed"] for x in labels) == d["pairs"]["accepted"]["revised"] == 81
    assert d["matched"]["current"]["full"]["shortlist"] == [144, 1]
    assert d["counts"]["changed"] == 187
    assert d["counts"]["absent"]["agree"] == 104
    assert d["natural"]["n"] == 77 and not d["natural"]["direct"]
    transfer = d["transfer"]
    assert transfer["cal"]["all"]["n"] == 305
    t = transfer["test"]["all"]
    z = transfer["bySpelling"]
    assert len(z) == t["labels"] == 30
    assert sum(a["n"] for a in z) == t["n"] == 959
    assert sum(a["right"] for a in z) == t["full"]["text"][0]
    assert [sum(a["direct"][i] for a in z) for i in range(2)] == t["full"]["both"]
    assert sum(a["wrong"] for a in z) == t["absent"]["both"][1]
    assert sum(a["different"] for a in z) == t["changed"]
    for phase in ("cal", "test"):
        for a in transfer[phase].values():
            assert sum(a["full"]["text"]) == a["n"]
            assert a["absent"]["text"] == [0, a["n"]]
            assert a["absent"]["both"][0] == 0
            assert a["absent"]["both"][1] <= a["falseReview"] <= a["n"]
            assert all(0 <= x <= y for x, y in zip(a["full"]["both"], a["review"]))
    assert d["previousScope"]["n"] == prior["scope"]["main"]["eligible"]["n"]
    pool = d["pool"]["eligible"]
    assert d["previousScope"]["n"] - sum(d["flags"].values()) == pool["n"] == 333
    assert pool["different"] <= pool["eight"] <= pool["families"] <= pool["n"]
    assert pool["exact"] == pool["five"] == d["confirmed"] == 0
    return t["full"]["both"]


if __name__ == "__main__":
    print("Other vocabulary, correct and incorrect agreements", check())
