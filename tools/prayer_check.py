"""Check the reference rotations, known text controls and H1439 comparison."""
import json
from pathlib import Path


def check():
    root = Path(__file__).resolve().parents[1]
    d = json.loads((root / "results/V6-prayer-check.json").read_text("utf-8"))
    m = d["matching"]
    n = m["initial"]["n"]
    assert [m["sets"][a]["n"] for a in ("learn", "cal", "fresh")] == [403, 448, 680]
    assert n == sum(m["repeats"].values()) == 680
    assert 1 <= min(map(int, m["repeats"])) <= max(map(int, m["repeats"])) <= m["rotations"]
    assert (m["minimum"], m["rotations"], m["repeats"]["1"]) == (24, 31, 12)
    for part in ("initial", "subtypes"):
        stage = m[part]
        for row in stage["byMethod"].values():
            assert row["top"] == stage["byMethod"]["paired"]["top"] + row["won"] - row["lost"]
            assert 0 <= row["top"] <= row["top3"] <= stage["n"]
            cut = row["strict"]
            assert cut["right"] <= min(cut["take"], row["top"])
            assert cut["take"] - cut["right"] <= cut["wrongOnly"] <= stage["n"]
    a = m["initial"]["byMethod"]
    assert a["interior"]["top"] - a["zones"]["top"] == m["loops"]["loopGain"] - m["loops"]["loopLoss"] == -8
    assert m["loops"]["diff"]["sameLoop"][2] == 151
    for item in m["ranges"].values():
        for field in ("top", "right", "errors", "wrongOnly"):
            low, mid, high = item[field]
            assert 0 <= low <= mid <= high <= n
        assert item["stableCorrect"] <= item["stable"] <= n
        assert item["stableAbsent"] <= item["everWrong"] <= n
        assert item["errors"][2] <= item["everError"]
    t = m["ranges"]["whole"]
    b = m["ranges"]["paired"]
    assert b["stableAbsent"] - t["stableAbsent"] == 12
    assert t["stableCorrect"] - b["stableCorrect"] == 23
    assert n - t["stable"] == 475
    assert sum(m["absent"].values()) == t["stableAbsent"] == d["side"]["replayed"] == 9
    for by in ("byFamily", "byGroup"):
        changes = m["changes"]
        assert len(changes["point"]) == len(changes[by]) == len(changes["names"])
        for delta, (lo, hi) in zip(changes["point"], changes[by]):
            assert lo <= delta <= hi
    for name, row in d["context"].items():
        if name == "train":
            continue
        assert row["right"] <= row["passed"] <= row["n"]
        assert row["distinct"] <= row["first3"] <= row["covered"] <= row["n"]
        assert max(row[k] for k in ("observed", "unfamiliar", "backoff")) <= row["n"]
    q = d["context"]["narrow"]
    assert [q[k] for k in ("n", "groups", "backoff", "distinct", "unfamiliar", "passed")] == [7, 7, 4, 2, 1, 0]
    side = d["side"]
    for rows in list(side["counts"].values()) + [{"other": side["other"]}]:
        for item in rows.values():
            for mode in ("two", "three"):
                assert all(sum(row) == item["n"] for row in item[mode])
            assert sum(item["keptCounts"]) == item["kept"] <= item["n"]
    selected = side["counts"]["combined"]
    assert sum(r["kept"] for r in selected.values()) == 142
    assert selected["大"]["keptCounts"][0] + selected["亦"]["keptCounts"][1] == 141
    assert sum(side["false"].values()) == side["other"]["kept"] == 4
    near = d["recheck"]["nearest"]
    assert [near[k] for k in ("positions", "plates", "sources", "before", "orderedBefore")] == [14, 12, 11, 11, 9]
    cases = d["recheck"]["comparisons"]
    assert [r[1] for r in cases] == [26, 0, 19]
    assert all(r[1] <= min(r[0], r[2]) <= m["rotations"] and r[5] <= near["sources"] for r in cases)
    assert d["confirmed"] == 0


if __name__ == "__main__":
    check()
