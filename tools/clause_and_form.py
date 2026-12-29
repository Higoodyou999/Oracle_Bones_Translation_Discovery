"""Recompute all paired count differences and audit the recorded ranks."""
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]


def _pair(record):
    before, after = record["before"], record["after"]
    assert after == record["correct"]
    assert after - before == record["won"] - record["lost"]
    assert 0 <= record["lost"] <= before <= record["total"]
    assert 0 <= record["won"] <= record["total"] - before
    assert 0 <= record["correctHigh"] <= min(record["high"], after)


def check():
    d = json.loads((ROOT / "results/V6-clause-and-form.json").read_text(encoding="utf-8"))
    for source in (d["test"], d["family"], *d["transfer"].values()):
        for table in source.values():
            for panel in table.values():
                _pair(panel)
    novel = d["test"]["paired"]["unseen"]
    assert novel["high"] - novel["correctHigh"] == len(d["dateReview"]["cases"]) == 3
    note = d["note"]["views"]["paired"]
    assert note["lowerTrue"] + note["lowerOther"] == note["count"] == 125
    assert note["positive"] == note["hit"] == 11
    assert note["rival"] == 2
    for plate in d["wide"].values():
        for g, size_g, pair, size_pair in plate.values():
            assert 1 <= g <= size_g <= size_pair <= 405
            assert 1 <= pair <= size_pair
    narrow = d["narrow"]
    rows = narrow["tests"]
    previous = None
    for region in ("all", "remote", "outside"):
        r = rows[region]
        assert len(set(r["choices"])) == len(r["choices"]) == 17
        assert set(r["choices"]) == set(r["byWord"])
        pool = {key: r["references"][key] for key in r["choices"]}
        if previous:
            assert all(3 <= x <= previous[key] for key, x in pool.items())
        previous = pool
        counts = [sum(col) for col in zip(*r["byWord"].values())]
        assert counts == [r["knownTotal"], *[r["known"][k] for k in ("form", "language", "joint")]]
        for plate, case in r["cases"].items():
            assert 0 <= case["jointWins"] <= narrow["draws"]
            assert case["n"] == r["byWord"][case["first"]["joint"]][0]
            assert 0 <= case["above"] <= case["n"]
            if plate in ("H32673", "H32742"):
                assert case["first"]["language"] == "尞"
                assert case["first"]["form"] == "冓"
                assert case["agree"] is False
        assert r["falseAlerts"]["all"][0] <= r["falseAlerts"]["repeat"][0] <= r["offList"]
    assert sum(rows["all"]["references"].values()) == narrow["positions"]
    assert rows["all"]["byWord"]["告"] == [14, 14, 0, 14]
    assert rows["all"]["falseAlerts"]["all"][0] == 8
    for plate in ("H22706", "H5250"):
        case = rows["all"]["cases"][plate]
        assert case["agree"] and case["absolute"] < case["floor"]
    assert d["confirmed"] == 0
    path = ROOT / "notebooks/50-clause-and-form.ipynb"
    book = json.loads(path.read_text(encoding="utf-8"))
    cells = [cell for cell in book["cells"] if cell["cell_type"] == "code"]
    assert len(cells) == 9
    for n, cell in enumerate(cells, 1):
        assert cell["execution_count"] == n
        assert cell["outputs"][0]["output_type"] == "stream"


if __name__ == "__main__":
    check()
