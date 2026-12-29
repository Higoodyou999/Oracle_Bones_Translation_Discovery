"""Check denominators, paired changes, source budgets and the published correction."""
import json
from math import comb
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1] / "results"
    report = json.loads((root / "V6-independent-examples.json").read_text("utf-8"))
    previous = json.loads((root / "V6-words-around.json").read_text("utf-8"))
    audit = report["audit"]
    assert report["confirmed"] == audit["confirmed"] == 0
    assert audit["original"]["n"] == previous["open"]["remaining"] == 403
    assert audit["types"] == {"prior": 36, "name": 9, "alignment": 5}
    assert sum(audit["types"].values()) == audit["review"]["n"] == 50
    assert audit["different"] == 4 and audit["review"]["lines"] == 49
    for field in ("n", "long", "deep", "companions"):
        assert audit["review"][field] + audit["screen"][field] == audit["original"][field]
    assert audit["screen"]["n"] == 353 and audit["screen"]["long"] == 255
    for tag, s in report["survivors"].items():
        freq = {int(k): v for k, v in s["frequency"].items()}
        assert s["codes"] == sum(freq.values())
        assert s["eight"] == sum(n for size, n in freq.items() if size >= 8)
        assert s["six"] == sum(n for size, n in freq.items() if size >= 6)
        assert s["diverse"] <= s["eight"] <= s["six"]
        assert s["passed"] == int(tag == "eligible")
    d = report["repeat"]
    a = d["scores"]
    for field in ("n", "groups"):
        assert sum(f[-1][field] for f in d["folds"]) == a["all"][field] == previous["fit"]["fit"][field]
    assert sum(a[k]["n"] for k in ("few", "middle", "upper")) == a["rare"]["n"] == 2110
    for row in a.values():
        for item in row["metrics"].values():
            delta = item["paired"]
            assert delta["won"] - delta["lost"] == delta["net"] == item["top"] - row["metrics"]["direct"]["top"]
            assert item["correct"] <= item["taken"] <= row["n"]
            assert item["top"] <= item["five"] <= row["n"]
    assert a["rare"]["metrics"]["flat"]["top"] == 250
    assert a["few"]["metrics"]["flat"]["taken"] == 5
    assert a["few"]["metrics"]["flat"]["correct"] == 0
    companion = report["lines"]
    for row in companion["known"].values():
        m, change = row["methods"], row["paired"]
        assert m["real"]["top"] - m["alone"]["top"] == change["net"] == change["won"] - change["lost"]
    assert companion["known"]["real"]["n"] == 2209
    assert companion["known"]["strict"]["paired"]["net"] == -12
    assert companion["open"]["eligible"]["passText"] == 0
    assert companion["examples"]["HD39"][1] == ["于", "于", "豕", "亦"]
    assert companion["examples"]["HD421"] == [["羊"] * 4] * 2
    c = report["context"]
    sizes = {int(k): v for k, v in c["counts"].items()}
    assert sum(sizes.values()) == c["gallery"]["types"] == 347
    assert sum(k * v for k, v in sizes.items()) == c["gallery"]["positions"]
    assert sum(v for k, v in sizes.items() if k >= 8) == c["choices"] == 235
    assert c["balanced"]["prior"]["n"] == c["set"]["bundle"]["n"] == 70
    assert c["balanced"]["prior"]["offered"] == c["balanced"]["new"]["n"] == 66
    assert c["set"]["new"]["top"] == [154, 105, 184, 153, 182, 200]
    assert c["balanced"]["new"]["top"][:5] == [17, 21, 24, 15, 25]
    assert report["role"] == "retrospective"
    v = report["visual"]
    assert v["groups"] == 8 and v["positions"] == 9 and v["first"] == [8, 3, 9]
    assert v["parts"]["stable"]["groups"] == 2
    assert v["tests"]["冊top"]["positive"]["kept"] == 8
    assert v["tests"]["示left"]["positive"]["kept"] == 3
    assert report["record"]["context"]["target"]["all"][0] == 176
    assert report["record"]["context"]["bridge"]["all"][0] == 231
    r = report["robust"]
    assert r["known"]["all"]["n"] == 112
    for tab in r["known"].values():
        for m in tab["results"].values():
            assert m["positivekept"] <= m["positiveinitial"] <= tab["n"]
            assert m["negativekept"] <= m["negativeinitial"] <= tab["n"]
    m = r["known"]["all"]["results"]["macro"]
    assert [m[k] for k in ("initialCorrect", "keptCorrect", "negativeinitial", "negativekept")] == [34, 15, 17, 3]
    u = r["comparison"]
    assert u["trial"]["initial"] and not u["trial"]["kept"]
    assert u["keep"] == {"eligible": 0, "long": 0}
    t = u["tests"]
    assert t["canonical"]["n"] == comb(11, 8) == 165
    assert t["all"]["n"] == comb(10, 8) + 3 * comb(10, 7) == 405
    assert t["allVariants"]["passed"] == 15 <= t["canonical"]["passed"] == 35
    assert t["all"]["passed"] == 55 and u["train"] == 1


if __name__ == "__main__":
    check()
