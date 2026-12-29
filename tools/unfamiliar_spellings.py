"""Reconcile the public unfamiliar-spelling results, including every confusion matrix."""
import json
from pathlib import Path


def check():
    path = Path(__file__).resolve().parents[1] / "results/V6-unfamiliar-spellings.json"
    data = json.loads(path.read_text(encoding="utf8"))
    design = data["training"]
    assert len(data["labels"]) == 14 and data["labels"][0] == "other"
    assert design["folds"] * len(design["modes"]) * len(design["seeds"]) == 24
    assert [x["n"] for x in data["fits"]] == [11191, 9878, 11949, 12271, 11861, 11217]
    for side, v in data["cohorts"].items():
        assert v["pick"] == "blend"
        assert v["positions"] == v["bones"] + v["groupReuse"]
        for n in design["sizes"]:
            row = v["counts"][str(n)]
            m = v["matrix"][str(n)]
            assert len(m) == 14 and all(len(x) == 14 for x in m)
            assert all(type(k) is int and k >= 0 for x in m for k in x)
            assert sum(map(sum, m)) == row["sample"] == v["positions"] // 8
            assert sum(m[0]) == row["outside"] == row["sample"] - row["within"]
            assert sum(m[0][1:]) == row["false"]
            assert sum(sum(a[1:]) for a in m[1:]) == row["assigned"]
            assert sum(m[i][i] for i in range(1, 14)) == row["correct"]
            assert sum(map(sum, m[1:4])) == row["verbs"]
            assert sum(m[i][i] for i in range(1, 4)) == row["verbHit"]
            assert sum(m[3]) == row["ritual"] and m[3][3] == row["ritualHit"]
            assert row["correct"] <= row["conditional"] <= row["top3"] <= row["within"]
            score = (row["correct"] / row["within"] + m[0][0] / row["outside"]) / 2
            assert abs(score - row["score"]) < 1e-7
        assert v["alternatives"]["blend"] == [row["correct"], row["false"]]
    dev = data["cohorts"]["dev"]
    users = dev["counts"]["8"]

    def score(pair):
        return pair[0] / users["within"] + 1 - pair[1] / users["outside"]

    assert max(dev["alternatives"], key=lambda t: score(dev["alternatives"][t])) == dev["pick"]
    both = data["cohorts"]["union"]["counts"]["8"]
    assert (both["within"], both["correct"], both["verbs"], both["verbHit"]) == (97, 30, 19, 0)
    k = data["kyoto"]
    assert k["kept"] + k["reused"] == k["items"] == 46
    assert k["bytesAdded"] + k["bytesAvoided"] == 49020343
    assert not data["accepted"]


if __name__ == "__main__":
    check()
    print("16 matrices and four spelling panels agree.")
