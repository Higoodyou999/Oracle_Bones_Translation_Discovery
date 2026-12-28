"""Recompute retrieval and repeated-vote checks without reading any source images."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = ("first", "paired", "accepted")
MODES = ("base", "penalty", "attention", "combined")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def counts(panel, threshold, column=2):
    """Number of spellings with at least threshold matching families for each rule."""
    return [sum(panel[rule][column][threshold:]) for rule in RULES]


def check():
    data = json.loads((ROOT / "results/V6-missing-labels.json").read_text(encoding="utf8"))
    design = data["design"]
    require(design["sets"]["test"] == {"n": 1222, "types": 294, "groups": 1097, "keys": 288}, "Main split")
    require(design["epochs"] == [30, 30, 30] and design["matchedSchedule"], "Training settings")
    for name, panel in data["panels"].items():
        cal = panel["calibration"]
        require(cal["omitted"] <= design["calibration"] and cal["n"] == 572, "Cutoff")
        for mode in MODES + ("challenge",):
            case = panel[mode]
            n = 123 if mode == "challenge" else 1222
            require(case["all"][0] == n, "Panel size")
            require(case["all"] == [a + b for a, b in zip(case["covered"], case["missing"])], "Partition")
            for row in case.values():
                total, first, take, hit, wrong, erased, exact = row
                require(all(isinstance(v, int) and v >= 0 for v in row), "Invalid retrieval count")
                require(exact <= hit <= first <= total and hit + wrong == take <= total, "Decisions")
                require(erased <= total, "Removed count")
            require(case["missing"][1] == case["missing"][3] == 0, "Missing solution")
            require(case["missing"][2] == case["missing"][5], "Removal must preserve absence")
        for metric, column in (("closest", 1), ("valid", 3), ("wrong", 4), ("unsafe", 5)):
            change = panel["paired"][metric]
            a, b = panel["penalty"]["covered"], panel["base"]["covered"]
            delta = a[column] - b[column]
            require(a[0] == b[0] == change["n"], metric)
            require(a[column] == change["left"] and b[column] == change["right"], metric)
            require(delta == change["add"] - change["drop"], metric)
            require(math.isclose(delta / a[0], change["delta"], abs_tol=1e-6), metric)
        sections = data["repetition"][name]
        for key, sample in sections.items():
            types = sample["types"]
            require(8 * types <= sample["n"] <= 16 * types, "One vote per family")
            for method in RULES:
                require(len(sample[method]) == 3, "Histogram columns")
                for hist in sample[method]:
                    require(len(hist) == 17 and sum(hist) == types and min(hist) >= 0, "Histogram")
            for column in range(3):
                for threshold in range(1, 17):
                    first, paired, strict = counts(sample, threshold, column)
                    require(0 <= strict <= paired <= first <= types, "Nested rules")
                    if key == "firstEight" and threshold > 8:
                        require(first == 0, "Fixed eight")
            for method in RULES:
                for j, hist in enumerate(sample[method]):
                    if key == "all":
                        combined = [a + b for a, b in zip(sections["main"][method][j],
                                                         sections["challenge"][method][j])]
                        require(hist == combined, "Separate groups must reconcile")
    m = data["repetition"]["XLYM"]
    require(counts(m["all"], 8) == [19, 9, 0], "Alternative repeated eight times")
    require(counts(m["all"], 8, 0) == [55, 32, 1], "Known match repeated eight times")
    require(counts(m["long"], 8) == [10, 5, 0] and m["long"]["types"] == 38, "Surrounding words")
    require(counts(m["firstEight"], 8) == [4, 0, 0], "Unanimity")
    for k in ("overall", "joined"):
        comp = data["category"][k]
        require(comp["left"] - comp["right"] == comp["gain"] - comp["lost"], "Context")
    require(data["confirmedTranslations"] == 0, "Image agreement is not a translation")
    print("Verified missing answers, repeated matches and five-category controls.")


if __name__ == "__main__":
    check()
