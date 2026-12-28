"""Validate the public source-selection tables and paired-image comparisons."""
import json
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(ok, message):
    if not ok:
        raise ValueError(message)


def check():
    data = json.loads((ROOT / "results/V6-source-coverage.json").read_text(encoding="utf8"))
    study = data["training"]
    verify(study["partitions"]["test"] == {"rows": 1102, "groups": 834, "classes": 397}, "Test split")
    dev = study["development"]
    verify(dev["picked"] == 0 and dev["known"] == [50] * len(dev["mix"]), "Weight selection")
    for stage, panel in data["pairing"].items():
        n = study["partitions"][stage]["rows"]
        test, count, rate = panel["net"], panel["trials"], panel["rate"]
        verify(n == rate["original"]["n"] == rate["nearest"]["n"], "Pair count")
        verify(test["n"] == count["n"] == rate["same"]["n"], "Three-way comparisons")
        verify(count["both"] + count["onlyNet"] == test["correct"], "Model choices")
        verify(count["both"] + count["onlyOverlap"] == panel["overlap"]["correct"], "Overlap choices")
        for fields in [
            ("both", "onlyNet", "onlyOverlap", "neither"),
            ("originalOnly", "onlyWrong", "tiedOrBoth", "none"),
        ]:
            verify(sum(count[k] for k in fields) == test["n"], "Exhaustive partition")
        verify(test["groups"] == count["distinct"], "Physical groups")
        verify(0 <= test["rareCorrect"] <= test["rare"] <= test["n"], "Rare controls")
        for row in rate.values():
            verify(0 <= row["strict"] <= row["kept"] <= row["n"], "Threshold nesting")
    group = data["grouping"]
    fixed = data["checks"]
    expected = {"all": 90, "rare": 33, "other": 10}
    verify(set(group) == set(expected), "Label panels")
    for split, entry in group.items():
        verify(entry["n"] == sum(n for _, n in entry["sourceCount"]) == expected[split], "Cohort")
        verify(set(entry["histograms"]) == {"1", "2", "3", "4"}, "Subset sizes")
        for size, methods in entry["histograms"].items():
            verify(set(methods) == {"pooled", "meanMax", "drawing", "rubbing"}, "Methods")
            for name, hist in methods.items():
                labels = Counter()
                for total, hits, trials, count in hist:
                    labels[total] += count
                    verify(0 <= hits <= trials == comb(total, int(size)) and count > 0, "Combinations")
                verify(dict(labels) == dict(entry["sourceCount"]), "Equal label counts")
                if (split, size, name) == ("all", "4", "pooled"):
                    verify(sum(n * count for _, _, n, count in hist) == 6652, "Four-source combinations")
                    stable = sum(count for _, x, n, count in hist if x == n)
                    missed = sum(count for _, x, _, count in hist if x == 0)
                    verify((stable, missed, entry["n"] - stable - missed) == (54, 7, 29), "Sensitivity")
                if (split, size, name) == ("all", "1", "meanMax"):
                    rate = sum(Fraction(x, n) * count for _, x, n, count in hist)
                    verify(round(float(rate), 6) == 54.720238, "Single-source average")
    pooled = group["all"]["full"]["pooled"]
    for single, won, lost in fixed["deltaToPooled"].values():
        verify(single + won - lost == pooled, "Paired change")
    verify(pooled == fixed["sourceSample"]["99"] == 80, "Complete source pool")
    for panel in fixed["acceptance"].values():
        for n, right, wrong in panel.values():
            verify(n == right + wrong, "Abstention accounting")
    for row in fixed["retest"].values():
        verify(row["correct"] <= row["top5"] <= row["possible"] <= row["ranked"] <= row["total"], "Coverage")
    screen = data["screen"]
    stages = ["all", "historical", "image", "adjacent", "deep", "varied"]
    verify([screen["stages"][k]["eight"] for k in stages] == [35, 17, 17, 6, 1, 1], "Source holds")
    for case in screen["examples"].values():
        verify(case["all"] >= case["image"] >= case["twoSided"] >= case["long"] >= case["varied"], "Eligibility")
        for ranks in case["ranks"].values():
            for k, limit in zip(ranks, case["labels"]):
                verify(k is None if not limit else 1 <= k <= limit, "Available rank")
    verify(screen["examples"]["H32742"]["ranks"]["尞"] == [91, None], "Insufficient grammar")
    verify(screen["examples"]["H32090"]["ranks"]["刀"] == [1, 271] and data["confirmed"] == 0, "No reading")
    print("Verified paired-image controls, all source subsets, source exclusions and missing text ranks.")


if __name__ == "__main__":
    check()
