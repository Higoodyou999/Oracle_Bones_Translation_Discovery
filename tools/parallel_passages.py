"""Verify study 59 summaries without the local archive."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-parallel-passages.json"
    result = json.loads(path.read_text(encoding="utf8"))
    source = result["sourceCounts"]
    fixes = source["selectedLocalToPrinted"]
    assert len({b for b, _, _ in fixes}) == source["localFigureChecks"] == 18
    assert all(27572 <= k < n <= 27596 and n - k == 1 for b, n, k in fixes)
    assert ["H16779", 27575, 27574] in fixes
    assert sum(v["runs"] for v in result["fits"].values()) == 6
    p = result["samePlate"]
    assert p["heldOut"]["positive"] == 220
    assert p["heldOut"]["queries"] == p["heldOut"]["groups"] == 491
    f = p["first"]
    assert f["images"] + f["gained"] - f["lost"] == f["combined"] == 214
    assert f["combined"] <= f["topTwo"] == 219
    assert p["diagnostics"]["eraseBothSpellings"]["first"] == f["combined"]
    assert p["acceptance"] == dict(right=67, wrongWithMate=0, wrongAbsent=1, wrongRemoved=1)
    s = p["study"]
    assert s["cleared"] == 18 and s["sharedLabels"] + 1 == s["pairs"] == 11
    assert s["likelyGap"] == "H16779" and s["provisionalCharacter"] == "旬"
    across = result["crossPlate"]
    for key, n, score in [("primary", 688, 488), ("additional", 115, 89)]:
        panel = across[key]
        assert panel["n"] == n and panel["combined"]["first"] == score
        for model in ["picture", "combined"]:
            stats = panel[model]
            assert stats["previous"] + stats["gained"] - stats["lost"] == stats["first"]
    repeats = across["repeats"]
    assert len(repeats) == across["initial"] == 4
    assert [r["intact"] for r in repeats] == [9, 5, 10, 40]
    assert all(r["hideLeft"] == 0 for r in repeats if r["spelling"] == "去")
    assert sum(across["exploratory"]["tags"].values()) == across["exploratory"]["checked"]
    assert result["acceptedReadings"] == []


if __name__ == "__main__":
    check()
    print("Parallel passage checks passed.")
