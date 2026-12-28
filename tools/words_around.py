"""Check published comparisons against the retained aggregate results."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "results/V6-words-around.json").read_text("utf-8"))
    before = json.loads((root / "results/V6-same-words.json").read_text("utf-8"))
    for name, row in data["fit"].items():
        previous = before["grammar"]["panels"][name]
        assert row["n"] == previous["n"]
        assert row["groups"] == previous["groups"]
    a = data["profiles"]
    assert a["all"]["n"] == data["fit"]["test"]["n"] == 12188
    assert a["rare"]["n"] == 841 and a["rareWord"]["n"] == 764
    for tag, panel in a.items():
        models = panel["profiles"]
        for k, m in models.items():
            assert 0 <= m["accurate"] <= m["top"] <= m["five"] <= panel["n"]
            assert m["accurate"] <= m["passed"] <= panel["n"]
            errors = m["passed"] - m["accurate"]
            assert max(errors, m["missing"]) <= m["either"] <= errors + m["missing"]
            if tag == "missing":
                assert m["five"] == 0 and panel["n"] == 76
            elif k != "direct":
                c = m["change"]
                assert c["won"] - c["lost"] == m["top"] - models["direct"]["top"] == c["net"]
                assert c["won"] <= m["top"] and c["lost"] <= models["direct"]["top"]
                assert c["ci"][0] <= 100 * c["net"] / panel["n"] <= c["ci"][1]
    assert [a[g]["profiles"][m]["top"] for g in ("all", "rare")
            for m in ("direct", "joint", "macro", "flat")] == [
                4673, 5167, 4826, 4109, 64, 56, 96, 108]
    f = data["families"]
    assert f["all"]["n"] == f["half"]["n"] == 112
    assert f["lexical"]["n"] == 78 and f["rare"]["n"] == 1
    for tag, row in f.items():
        for rec in row["results"].values():
            assert rec["right"] <= rec["accepted"] <= rec["stable"] <= row["n"]
            assert rec["right"] <= rec["top"] <= rec["five"] <= row["n"]
            if tag != "half":
                assert 0 <= rec["falseRemoved"] <= row["n"]
    m = f["lexical"]["results"]["macro"]
    assert (m["top"], m["accepted"], m["right"], m["falseRemoved"]) == (67, 28, 28, 9)
    r = data["local"]
    j = r["joint"]
    assert j["n"] - j["available"] == r["jointAbsence"] == 4525
    assert j["top"] == 2273 and j["tiers"][0]["absent"] == 29
    assert r["consensus"]["all"][1] == [6854, 483, 481, 0]
    assert r["consensus"]["unseen"][1] == [47, 0, 0, 0]
    h = data["calendar"]["h"]
    assert h["ordinary"]["right"] == 82 <= h["ordinary"]["take"] == 94
    assert (h["calendar"]["right"][0], h["calendar"]["right"][3]) == (15, 10)
    q = data["open"]
    assert q["remaining"] == before["review"]["current"] - 3 == 403
    assert q["sources"] == 3 < q["any"] == 4
    for unit in q["sets"].values():
        assert unit["six"] >= unit["eight"] >= unit["diverse"] >= unit["survived"]
        assert unit["survived"] == data["confirmed"] == 0
    checks = q["checks"]
    assert [checks[p]["first"] for p in ("H1464", "H6734", "H32742")] == [8, 3, 6]
    assert not checks["H32742"]["eligible"] and not checks["H4493"]["eligible"]
    assert all(x["qualification"] <= x["first"] <= 8 and x["view"] == 0 for x in checks.values())


if __name__ == "__main__":
    check()
