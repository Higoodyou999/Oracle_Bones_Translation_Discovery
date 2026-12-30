"""Check the source counts, word ranks and omission controls in the public tables."""
import json
from collections import Counter
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-eight-sources.json"
    record = json.loads(path.read_text(encoding="utf8"))
    parts = record["partitions"]
    assert parts["fit"] == [9455, 2457, 204]
    assert parts["gallery"] == [8 * (12 + 26), 304, 38]
    assert record["sources"]["before"] - record["sources"]["after"] == 124
    for part in ("test", "transfer"):
        rows = record["previous"][part]
        assert rows["1"]["tokens"][0] == parts[part][1]
        for n, modes in rows.items():
            for total, first, three in modes.values():
                assert 0 <= first <= three <= total <= parts[part][1] // int(n)
    by_word = record["individualByWord"]
    assert len(by_word) == 26 and sum(by_word.values()) == 507
    for n, modes in record["fresh"].items():
        for total, first, three, kept, correct, absent in modes.values():
            assert total == sum(count // int(n) for count in by_word.values())
            assert 0 <= correct <= kept <= total
            assert correct <= first <= three <= total and 0 <= absent <= total
    rows = record["eight"]
    assert Counter(r[0] for r in rows) == Counter({w: c // 8 for w, c in by_word.items() if c >= 8})
    assert len(rows) == 51 and len(set(r[0] for r in rows)) == 20
    for j, name in enumerate(record["order"], 1):
        ranks = [r[j] for r in rows]
        assert all(1 <= k <= 26 for k in ranks)
        assert record["fresh"]["8"][name][1:3] == [sum(k <= a for k in ranks) for a in (1, 3)]
    assert sum(r[1] > 1 and r[3] == 1 for r in rows) == 9
    assert sum(r[1] == 1 and r[3] > 1 for r in rows) == 1
    assert sum(w == "祭" for _, w in record["omission"]["test"]) == 4
    assert len(record["omission"]["transfer"]) == 1
    g = record["group"]
    for row in g.values():
        assert sum(row["individual"].values()) == row["n"]
    for a, b in (("withBin", "withoutBin"), ("forked", "outsideFork")):
        assert Counter(g["all"]["individual"]) == Counter(g[a]["individual"]) + Counter(g[b]["individual"])
    assert g["all"]["margin"] >= record["control"]["combinedCutoff"] > g["withoutBin"]["margin"]
    assert not g["withoutBin"]["stable"] and g["withoutBinOrKing"]["top"] == "宜"
    study = record["open"]
    assert study["admissible"] <= study["shown"]
    assert study["enough"] == 18 and study["threshold"] == 1 and record["acceptedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Verified hidden words, source grouping and missing-answer checks.")
