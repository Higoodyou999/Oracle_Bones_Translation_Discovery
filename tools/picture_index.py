"""Verify the public figure checks and the independent right-context diagnostic."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-picture-index.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    pages = record["pages"]
    assert pages["first"] + pages["second"] == 63
    assert pages["comparisons"] == 63 * pages["components"] == 27531
    assert pages["extraComparisons"] == pages["folds"] * 437 == 4807
    assert sum(pages["regions"].values()) == 63
    assert sum(pages["figures"].values()) == pages["uniqueFigures"] == 71
    shifts = pages["positions"]
    assert len(shifts) == len(set(v[0] for v in shifts)) == pages["figures"]["shift"] == 31
    assert all(n >= 15 for _, _, n in shifts)
    assert [63451, 267, 25] in shifts and [63458, 142, 26] in shifts and [63622, 113, 18] in shifts
    assert sum(1 for n, *_ in shifts if 63451 <= n <= 63477) == 19
    assert sum(1 for n, *_ in shifts if 63614 <= n <= 63629) == 12
    assert pages["before"] - pages["after"] == 4
    assert record["firstCheck"]["panel"] == [79, 1264, 284]
    assert sum(f["kept"] for f in pages["files"].values()) == 112
    assert sum(f["size"] for f in pages["files"].values()) == 9837283
    run, panels = record["run"], record["panels"]
    assert len(run["starts"]) * len(run["controls"]) == run["gpuFits"] == 12
    assert (run["fitting"], run["sources"]) == (627, 547)
    dev = panels["dev"]
    candidates = [m for m in run["controls"] if m != "extent"]
    def objective(m):
        return sum(a / n for a, n in zip(dev["selection"][m], dev["labels"])) / 2
    assert max(candidates, key=objective) == run["selected"] == "both"
    for key, (n, before, after) in dict(dev=(96, 77, 77), test=(313, 249, 253),
                                       transfer=(270, 203, 207), hd=(182, 139, 157)).items():
        data = panels[key]
        assert sum(data["labels"]) == data["n"] == n
        assert sum(data["selection"]["both"]) == data["peers"]["primary"][-1] == before
        assert data["peers"]["full"][-1] == after
        for a, b, total in data["peers"].values():
            assert a <= data["labels"][0] and b <= data["labels"][1] and a + b == total
        rare = data["noExample"]
        assert sum(rare["classes"]) == rare["n"] and sum(rare["hits"]) == rare["correct"]
    hd = panels["hd"]
    assert hd["stemControl"] == 182 and hd["sameSpelling"] == [9, 9, 7]
    assert hd["noExample"]["correct"] == 19 and hd["noExample"]["n"] == 30
    assert hd["peers"]["first"][-1] == 158 and hd["peers"]["tight"][-1] == 134
    assert record["accepted"] == 0


if __name__ == "__main__":
    check()
    print("Verified page shifts, image counts and grammar comparisons.")
