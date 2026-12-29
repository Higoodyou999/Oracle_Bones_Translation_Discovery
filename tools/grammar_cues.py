"""Validate the published comparison without executing any notebook code."""
import json
from math import comb
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def check():
    d = json.loads((ROOT / "results/V6-grammar-cues.json").read_text(encoding="utf8"))
    g = d["groups"]
    assert g["before"] - g["after"] == len(g["pairs"]) == 5
    assert len({x for row in g["pairs"] for x in row["catalogue"]}) == 10
    assert g["omitted"] == 15
    s = d["scores"]
    for pair, panels in d["paired"].items():
        a, b = pair.split("_to_")
        for name, r in panels.items():
            before, after = [s[t]["panels"][name] for t in (a, b)]
            assert before["total"] == after["total"] == r["n"]
            assert before["known"] == r["before"] and after["known"] == r["after"]
            wins, losses = r["won"], r["lost"]
            assert r["after"] - r["before"] == wins - losses
            events = wins + losses
            assert events <= r["n"] - r["sameTop"]
            p = 2 * sum(comb(events, i) for i in range(min(wins, losses) + 1)) / 2**events
            assert abs(min(1, p) - r["p"]) < 1e-7
    for key in ("narrow", "expanded", "structured"):
        assert s[key]["panels"]["primary"]["total"] == g["plan"]["test"]["sources"]
        assert s[key]["panels"]["rareFixed"]["total"] == 291
        assert s[key]["panels"]["all"]["total"] == g["plan"]["test"]["rows"]
        assert s[key]["budget"]["n"] == 40
    for block in d["analogies"]["scores"].values():
        for measure in ("n", "hits", "in3"):
            assert sum(row[measure] for row in block["byBank"]) == block["words"][measure]
    assert len(set("".join(d["analogies"]["choices"]))) == 48
    assert d["H22698"]["plain"]["function"]["row"] == "翌"
    assert d["H22698"]["nonRoyalRefs"]["function"]["row"] == "隹"
    assert d["audit"]["join"] == ["H22438", "H7344"]
    assert d["audit"]["expanded"]["used"] == d["audit"]["expanded"]["afterWang"] == 8
    assert d["audit"]["cases"]["H22438"]["structured_left"] != "乘"
    assert d["audit"]["cases"]["H32673"]["structured_left"] == "歲"
    assert d["audit"]["H30190"]["expected"] == "悔"
    assert d["confirmed"] == 0
    book = json.loads((ROOT / "notebooks/49-grammar-cues.ipynb").read_text(encoding="utf8"))
    code = [cell for cell in book["cells"] if cell["cell_type"] == "code"]
    assert len(code) == 8
    for i, cell in enumerate(code, start=1):
        assert cell["execution_count"] == i
        assert cell["outputs"][0]["output_type"] == "stream"


if __name__ == "__main__":
    check()
