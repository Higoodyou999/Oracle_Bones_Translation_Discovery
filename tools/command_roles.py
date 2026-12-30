"""Validate internally linked counts reported in study 60."""
import json
from math import comb
from pathlib import Path


def correct(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def paired_test(counts):
    """Exact two-sided sign test on the discordant counts."""
    _, won, lost, _ = counts
    n = won + lost
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(won, lost) + 1)) / 2**n)


def check():
    p = Path(__file__).resolve().parents[1] / "results/V6-command-roles.json"
    d = json.loads(p.read_text(encoding="utf8"))
    panel = d["command"]["panels"]
    for row in panel.values():
        matrices = row["matrices"]
        totals = [sum(r) for r in matrices["primary"]]
        assert sum(totals) == row["n"]
        for m in matrices.values():
            assert [sum(r) for r in m] == totals
        for comp, field in (("rule", "vsRule"), ("noFollower", "vsHidden")):
            both, model, baseline, neither = row[field]
            assert both + model + baseline + neither == row["n"]
            assert both + model == correct(matrices["primary"])
            assert both + baseline == correct(matrices[comp])
            assert 0 < paired_test(row[field]) <= 1
    for key, matrix in panel["all"]["matrices"].items():
        for i in range(2):
            for j in range(2):
                assert matrix[i][j] == sum(
                    panel[k]["matrices"][key][i][j] for k in ("crossfit", "earlier")
                )
    assert panel["newAnswers"]["n"] == d["command"]["fit"]["unseen"]
    assert d["command"]["distinctWithheld"] == 16
    for key in ("main", "position", "rule", "noLeft", "expose"):
        for part in d["transfer"][key].values():
            assert sum(map(sum, part["matrix"])) == part["total"]
            assert correct(part["matrix"]) == part["right"]
    v = d["images"]
    n = v["values"]["total"]
    assert n == 3 * v["spellings"] == 1002
    assert sum(v["pairs"][k] for k in ("same", "different")) == comb(n, 2)
    assert v["values"]["first"] <= v["values"]["top3"] <= n
    app = d["application"]
    assert app["jiaTwo"] <= app["jiaOne"] <= app["rows"]
    assert app["groups"] <= app["plates"] <= app["rows"]
    assert app["shapeRank"] == [2, 7, 3]
    for k in ("roleScores", "withoutFish"):
        assert abs(1 - sum(app[k])) < 0.001
    s = d["sources"]
    assert s["newDirect"] + len(s["corrected"]) == s["records"]
    assert all(old - new == 1 for _, old, new in s["corrected"])
    repeat = d["repeated"]
    assert len(repeat["experiments"]) == 2
    for t in repeat["experiments"]:
        assert t["widerMargin"] < repeat["cut"] < t["margin"]
        assert 0 <= t["wins"] <= t["trials"]
    assert not d["acceptedReadings"]


if __name__ == "__main__":
    check()
    print("Command role checks passed.")
