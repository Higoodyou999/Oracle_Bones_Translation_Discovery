"""Rebuild the held-out decision tables from counts grouped by spelling family."""
from pathlib import Path
from random import Random
import json


def load():
    path = Path(__file__).resolve().parents[1] / "results/V6-rejection.json"
    return json.loads(path.read_text(encoding="utf8"))


def unpack(study, which):
    cols = study["bins"]
    panel = study["panels"][which]
    rows = []
    assert cols[-1] == "families"
    for values in panel["byFamily"]:
        assert len(values) == len(cols)
        assert all(type(n) is int and n >= 0 for n in values)
        row = dict(zip(cols[:-1], values[:-1]))
        assert row["top1"] <= row["n"]
        assert row["overlapExact"] <= row["overlap"]
        assert row["strict"] + row["prior"] - row["overlap"] <= row["n"]
        for name in ("strict", "prior"):
            assert row["overlapExact"] <= row[name+"Exact"] <= row[name]
            assert row[name+"Exact"] <= row["top1"]
            assert row["overlap"] <= row[name]
            assert row["overlap"] - row["overlapExact"] <= row[name] - row[name+"Exact"]
        for key in ("missingPrior", "missingStrict", "extendedPrior", "extendedStrict"):
            assert row[key] <= row["n"]
        rows.extend([row] * values[-1])
    return rows


def totals(rows):
    return {k: sum(row[k] for row in rows) for k in rows[0]}


def sensitivity(rows, draws=5000):
    """Resample whole families within one panel, keeping both scoring rules together."""
    rng = Random(6103)
    estimates = []
    pairs = [(r["missingStrict"] - r["missingPrior"], r["n"]) for r in rows]
    for _ in range(draws):
        group = rng.choices(pairs, k=len(rows))
        change, size = map(sum, zip(*group))
        estimates.append(100 * change / size)
    estimates.sort()
    return tuple(estimates[int(draws * fraction)] for fraction in (0.025, 0.975))


def check():
    d = load()
    ref = d["comparison"]
    assert ref["candidateImages"] == sum(ref[k] for k in (
        "excludedBeforeCount", "repeatsAndConflicts", "aboveCap", "kept"))
    assert ref["excludedAmbiguous"] <= ref["repeatsAndConflicts"]
    assert d["fit"]["cal"]["families"] == sum(
        d["settings"][k] for k in ("fitFamilies", "thresholdFamilies"))
    for key in ("test", "look"):
        data = d["panels"][key]
        rows = unpack(d, key)
        r = totals(rows)
        assert len(rows) == data["families"] == d["fit"][key]["families"]
        assert r["n"] == data["size"] == d["fit"][key]["n"]
        assert r["top1"] == data["first"] <= data["available"]
        assert r["strict"] - r["strictExact"] == len(data["errors"])
        for a, b in [("prior", "earlier"), ("strict", "stricter")]:
            q = data["summary"][b]
            assert r[a] == q["answers"] == q["correct"] + q["incorrect"]
            assert r[a+"Exact"] == q["correct"]
            assert r["n"] - r[a] == q["abstain"]
            assert r["missing"+a.capitalize()] == q["allAbsent"]
            assert q["naturalMiss"] <= q["incorrect"]
        assert r["extendedStrict"] == (4 if key == "test" else 0)
    assert {tuple(r) for r in d["panels"]["look"]["errors"]} == {
        tuple(row[:2]) for row in d["variants"]}
    source = d["sources"]
    assert source["long"] + source["short"] == source["plates"]
    assert source["addedObjects"] == 0
    assert d["hunter"]["cueVotes"] == [0, 6, 6]
    assert d["hunter"]["scores"]["full"][1] == 0
    assert d["partial"]["shu"] == [4, 0, 0]
    q = d["screen"]
    assert len(q["examples"]) == q["passed"] == q["sameCollectionPairs"]
    assert q["priorityPass"] <= q["passed"] <= q["queries"]
    assert not d["acceptedReadings"]


if __name__ == "__main__":
    check()
    data = load()
    for key in data["panels"]:
        table = unpack(data, key)
        print(key, totals(table))
        print("Family resampling, change in false calls, points", sensitivity(table))
