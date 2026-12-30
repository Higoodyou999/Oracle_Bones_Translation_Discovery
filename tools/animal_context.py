"""Check the linked group and paired test summaries in study 58."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-animal-context.json"
    d = json.loads(path.read_text(encoding="utf8"))
    assert d["gpuFits"] == {"visual": 3, "grammar": 9}
    assert d["visualFit"] == [12378, 3540, 228]
    assert d["grammarFit"] == [1983, 1578, 33]
    for p, (n, primary, roles) in {
        "dev": (105, 54, 52), "test": (211, 82, 85), "animal": (54, 18, 26)
    }.items():
        panel = d["grammar"][p]
        assert panel["selected"] == "masked" and panel["n"] == n
        assert panel["modes"]["masked"]["exact"] == primary
        assert panel["modes"]["grammar"]["exact"] == roles
        for row in panel["modes"].values():
            assert 0 <= row["exact"] <= row["category"] <= n
            assert row["hidden"] + row["gains"] - row["losses"] == row["exact"]
            assert 0 <= row["losses"] <= row["hidden"] <= n - row["gains"]
    assert d["controls"]["射"] == [0, 4]
    for v in d["visual"].values():
        assert v["ordinary"] + v["alternate"] == v["positive"] == 3 * v["n"]
        assert v["n"] * v["references"] == v["positive"] + v["negative"]
        a = v["accepted"]
        for form in ["ordinary", "alternate"]:
            assert 0 <= a[form] <= v[form]
        assert 0 <= a["queriesWithWrong"] <= a["wrong"] <= v["negative"]
    assert d["visual"]["test"]["accepted"]["wrong"] == 7
    for split, group in d["referenceCheck"].items():
        assert set(group) == {"H20729", "H10411", "H10422"}
        for r in group.values():
            assert r["increased"] == r["decreased"] == 0
            if split != "open":
                assert r["old"] + r["added"] - r["lost"] == r["now"]
                assert r["added"] + r["lost"] <= r["changed"] <= r["total"]
    assert d["referenceCheck"]["test"]["H20729"]["now"] == 488
    trial = d["animalCheck"]
    for rows in trial["known"].values():
        assert [n for _, n in rows] == [17, 25]
        assert all(0 <= correct <= n for correct, n in rows)
    for row in trial["withheld"].values():
        assert all(0 <= v <= trial["draws"] for v in row.values())
    case = d["H15918"]
    assert case["direct"] == 1 and case["comparison"] == "H30765"
    assert case["direct"] < case["component"] <= case["groups"] <= case["n"]
    assert case["lead"]["observed"] == case["lead"]["name off"] == "乎"
    assert d["acceptedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Animal context comparisons passed.")
