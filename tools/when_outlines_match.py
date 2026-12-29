"""Reconstruct test denominators, matched changes, false accepts and the three alerts."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1] / "results"
    d = json.loads((root / "V6-when-outlines-match.json").read_text("utf-8"))
    previous = json.loads((root / "V6-independent-examples.json").read_text("utf-8"))
    scope = d["scope"]
    assert scope["steps"] == [previous["audit"]["screen"]["n"], 349, 347]
    assert scope["steps"][0] - 4 == 349 and scope["confirmed"] == 0
    assert scope["visualAlerts"] == {"n": 349, "earlier": 12, "current": 3, "interior": 2, "both": 2}
    current = scope["main"]["eligible"]
    assert [current[k] for k in ("n", "groups", "eight", "different")] == [347, 294, 5, 4]
    profile = d["study"]["profile"]
    assert sum(row["n"] - row["positive"] for row in profile.values()) == 36763
    assert sum(row["bad"] for row in profile.values()) == 270
    assert sum(row["left"] for row in profile.values()) == 63
    assert d["thresholds"]["calibration"] == 230 + 5222
    panels = d["study"]["panels"]
    total = d["study"]["aggregate"]
    assert total["counts"] == [sum(row[k] for row in panels.values()) for k in ("pos", "neg")]
    assert total["counts"] == [47, 13528]
    for arm in ("earlier", "matched", "primary", "inner", "insideUpper", "eachView"):
        count = "kept" if arm in ("inner", "insideUpper", "eachView") else "correct"
        values = [sum(row[arm][k] for row in panels.values()) for k in (count, "wrong")]
        assert values == total[arm]
        for row in panels.values():
            a = row[arm]
            assert 0 <= a[count] <= row["pos"] and 0 <= a["wrong"] <= row["neg"]
            if count == "correct":
                assert row["earlier"]["correct"] + a["won"] - a["lost"] == a["correct"]
                assert row["earlier"]["wrong"] + a["new"] - a["fixed"] == a["wrong"]
    assert total["earlier"] == [37, 93] and total["matched"] == [27, 3]
    assert total["primary"] == [36, 7] and total["inner"] == [26, 0]
    pairs = [sum(row["primary"][k] for row in panels.values()) for k in ("won", "lost", "fixed", "new")]
    assert pairs == [2, 3, 90, 4]
    assert [d["language"]["full"][k] for k in ("n", "direct", "five")] == [35, 1, 4]
    for plate, rank in (("H17238", 495), ("H3159", 249), ("H3160", 361)):
        v = d["targets"][plate]
        assert v["whole"] and v["grammar"][1] == rank
        assert not all(v[k] for k in ("upper", "inside", "draw", "rub"))
    slots = d["slots"]
    assert sum(slots["by"]) == slots["n"] == 519
    assert slots["by"][0] == slots["all"]["frequency"] == 347
    assert slots["all"]["joint"] == 323 and slots["agreement"] == [118, 0, 0, 0]
    for panel in d["strokes"]["fresh"].values():
        before = panel["outcome"]["unchecked"]
        for outcome in panel["outcome"].values():
            assert outcome["correct"] + outcome["errors"] == outcome["n"] <= panel["n"]
            assert before["correct"] - outcome["lost"] == outcome["correct"]
            assert before["errors"] - outcome["stopped"] == outcome["errors"]
    w = d["strokes"]["fresh"]["withdraw"]
    assert [w["n"], w["outcome"]["unchecked"]["errors"], w["outcome"]["checked"]["errors"]] == [905, 14, 2]


if __name__ == "__main__":
    check()
