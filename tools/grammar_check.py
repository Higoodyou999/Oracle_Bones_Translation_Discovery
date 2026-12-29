"""Verify the same-bone test and both held grammar comparisons."""
import json
from math import comb
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "results/V6-grammar-check.json").read_text(encoding="utf-8"))
    assert data["release"] == "V6" and data["confirmedReadings"] == 0
    form = data["forms"]
    comparison, *related = form["cases"]
    assert comparison["bone"] == comparison["target"] == data["target"] == "H32645"
    for row in form["cases"]:
        d, r = row["drawing"], row["rubbing"]
        assert abs(row["pair"] - ((d + r) / 4 + min(d, r) / 2)) < 2e-7
    assert comparison["pair"] < form["repeat"]["minimum"] < form["cut"]
    assert len(related) == 3 and all(r["pair"] > form["cut"] for r in related)
    assert (form["repeat"]["below"], form["repeat"]["n"]) == (9, 167)
    assert (form["other"]["below"], form["other"]["n"]) == (239, 258)
    assert form["suiSame"] == 2
    scores = data["paired"]
    for key in ("primary", "rare"):
        row = scores[key]
        g, l = row["gain"], row["lost"]
        assert row["expanded"] - row["earlier"] == g - l
        assert round(100 * (g - l) / row["n"], 3) == row["change"]
        assert row["interval"][0] < 0 < row["interval"][1]
        n = g + l
        p = min(1, 2 * sum(comb(n, i) for i in range(min(g, l) + 1)) / 2**n)
        assert row["exact_p"] == round(p, 6)
    assert scores["primary"]["change"] > 0 > scores["rare"]["change"]
    assert [v["correct"] for v in (scores["budget40"][k] for k in ("earlier", "expanded"))] == [37, 36]
    roles = data["roles"]
    for key in ("baseline", "chosen", "hideMarkers"):
        item = roles[key]
        assert [item[t][1] for t in ("spelling", "position", "勿弜", "不弗", "withoutQi")] == [47, 1675, 27, 80, 50]
    base = roles["baseline"]
    assert [base["勿弜"][i] + base["不弗"][i] - roles["qi"][i] for i in range(2)] == base["withoutQi"]
    assert roles["chosen"]["spelling"] == base["spelling"] == [20, 47]
    assert all(0 < hits < n for hits, n in data["boundaries"])
    usage = data["usage"]
    assert sum(usage["following"].values()) == usage["afterAWithRight"] <= usage["afterA"]
    assert usage["afterA"] + usage["afterB"] <= usage["leftKnown"] <= usage["sample"]
    assert usage["alternates"] == [[9, 16], [3, 13], [1, 11]]
    source = data["sources"]
    assert source["matchedLines"] >= 2 * source["paired"] and source["paired"] <= source["additional"]


if __name__ == "__main__":
    check()
    print("Verified graphic controls, paired outcomes, roles and source counts.")
