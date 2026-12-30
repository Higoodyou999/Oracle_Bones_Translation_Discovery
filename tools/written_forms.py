"""Check the paired counts, controls and trial denominators for notebook 57."""
import json
from pathlib import Path


def check():
    src = Path(__file__).resolve().parents[1] / "results/V6-written-forms.json"
    r = json.loads(src.read_text(encoding="utf8"))
    assert sum(r["gpuFits"]) == 39
    for key in ["alternate", "coverage"]:
        for m in r[key]["condition"].values():
            assert 0 <= m["right"] <= m["accepted"] <= m["n"]
            assert m["right"] <= m["first"] <= m["n"]
            assert 0 <= m["falseWhenOmitted"] <= m["n"]
    alt = r["alternate"]
    for kind, expect in [("same", 28), ("other", 0)]:
        rows = alt["examples"][kind]
        assert set(a for a, _, _ in rows) == set(alt["selected"])
        assert sum(n for _, n, _ in rows) == 30
        assert sum(c for _, _, c in rows) == expect
    wide = r["coverage"]
    assert sum(wide["pigs"]) == wide["condition"]["full1"]["n"]
    assert sum(wide["pigs"][:2]) == 30 and wide["spelling"] == 7
    for unit in ["1", "3"]:
        s = wide["condition"]
        for h in ["n", "first", "accepted", "right", "falseWhenOmitted"]:
            assert s["extra"+unit][h] + s["expanded"+unit][h] == s["full"+unit][h]
        assert s["expanded"+unit]["n"] == s["short"+unit]["n"]
    for name, part in r["language"].items():
        z = part["first"]
        for pair, row in part["changes"].items():
            old, new = pair.split("-")
            assert sum(row) == part["n"] and min(row) >= 0
            both, win, loss, _ = row
            assert both + loss == z[old] and both + win == z[new]
        gate = part["gate"]
        assert 0 <= gate["right"] <= gate["accepted"] <= part["n"]
    for mode, obs in r["hooks"].items():
        assert sum(obs["dog"].values()) == 20
        assert sum(obs["pig"].values()) == 39
    for case in r["challenge"]["examples"].values():
        assert case["answer"] == case["byCondition"][0]
        assert len(case["same"]) == len(case["pass"]) == len(case["byCondition"]) == 4
        for a, b in zip(case["same"], case["pass"]):
            assert 0 <= b <= a <= r["challenge"]["draws"]
    assert all(sum(row.values()) == 8 for row in r["cautions"]["pigControl"].values())
    assert r["cautions"]["passes"] == r["acceptedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Written forms and independent object checks passed.")
