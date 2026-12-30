"""Recalculate the paired tests and check the denominators for the public V6 notes."""
import json
from pathlib import Path


def counts(rows):
    both, won, lost, neither = (sum(col) for col in list(zip(*rows))[1:])
    return both + won + lost + neither, both + lost, both + won, won, lost


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-visible-marker.json"
    record = json.loads(path.read_text(encoding="utf8"))
    assert sum(record["trials"].values()) == 39
    assert record["labels"] == 156
    expected = {
        "test": ((75, 33, 47, 14, 0), (44, 11, 18, 7, 0)),
        "dev": ((56, 23, 26, 5, 2), (37, 6, 7, 3, 2)),
        "internal": ((222, 109, 127, 25, 7), (126, 31, 33, 9, 7)),
    }
    for side, entry in record["partitions"].items():
        rows = entry["rows"]
        assert entry["examples"] >= entry["groups"] >= counts(rows)[0]
        assert len({r[0] for r in rows}) == len(rows)
        assert all(len(row) == 5 and min(row[1:]) >= 0 for row in rows)
        assert counts(rows) == expected[side][0]
        assert counts([r for r in rows if r[0] != "于"]) == expected[side][1]
    assert [sum(col) for col in zip(*record["folds"])] == [222, 25, 7]
    assert record["partitions"]["internal"]["yuMistakes"] == [6, 26]
    probes = record["positions"]
    assert probes["next"][0] == probes["priorNext"][0] + probes["unmappedNext"][0]
    assert probes["unmappedNext"][:4] == [29, 27, 9, 23]
    assert probes["successfulRecovery"][0] == 15
    repeat = record["repeat"]
    assert sum(len(r["first"]) for r in repeat.values()) == 16
    assert repeat["sui"]["first"].count("于") == 6
    assert "于" not in repeat["sui"]["whenHidden"]
    assert sorted(repeat["yu"]["first"]) == sorted("伐伐伐御御")
    words = record["heldWords"]
    assert (words["n"] + words["development"]) * words["examplesEach"] == 192
    for dataset, runs in words["scores"].items():
        assert runs["syntax"][0::3] == runs["literal"][0::3]
        for n, first, given, sets, correct, false in runs.values():
            assert 0 <= first <= n and 0 <= given <= n
            assert 0 <= correct <= sets and 0 <= false <= sets
        assert runs["syntax"][-1] == {"test": 4, "transfer": 6}[dataset]
    assert record["acceptedReadings"] == 0


if __name__ == "__main__":
    check()
    print("Verified marker contrasts, held-out words and candidate omissions.")
