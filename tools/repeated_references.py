"""Verify aggregate calculations for the repeated-reference and context study."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check():
    def require(test, label):
        if not test:
            raise ValueError("Repeated references · " + label)

    data = json.loads((ROOT / "results/V6-repeated-references.json").read_text(encoding="utf8"))
    require(data["release"] == "V6" and data["public_notebooks"] == 23, "phase")
    test = data["identity"]
    require(test["n"] == data["training"]["eval"][0] == 589, "evaluation set")
    require(test["vision"] + test["gained"] - test["lost"] == test["joint"] == 480, "paired recovery")
    split = data["split"]
    expected = [sum(row) for row in zip(*split["panels"].values())]
    require(expected == [176, 96, 89, 60, 39, 4, 25], "group decisions")
    require(split["labels"] == 80 and split["referenceFamilies"] == [581, 640], "reference sets")
    require(split["repeats"] == 256 and split["sharedReferences"] == 52, "reference assignment")
    for key in ("present", "absent"):
        totals = []
        for j, stage in enumerate(split[key]):
            hist = stage["histogram"]
            require(sum(hist.values()) == split["repeats"], "number of allocations")
            require(all(0 <= int(k) <= expected[0] and v > 0 for k, v in hist.items()), "histogram")
            initial = stage["initial"]
            target = [expected[j + 1], 0] if key == "present" else [0, 25 if j == 0 else 0]
            require(initial == target, "original decisions")
            require(0 <= stage["everyPanel"] <= stage["anyPanels"] <= 176, "group coverage")
            totals.append(sum(int(k) * v for k, v in hist.items()))
        require(totals == sorted(totals, reverse=True), "nested decisions")
    hist = split["absent"][1]["histogram"]
    require(sum(hist.values()) - hist["0"] == 199, "allocations with false matches")
    require(sum(int(k) * v for k, v in hist.items()) == sum(split["errorTypes"].values()) == 325,
            "recurring errors")
    require(split["absent"][-1]["histogram"] == {"0": 256}, "strict errors")
    require(split["present"][-1]["everyPanel"] == 0, "strict stability")
    survey = split["survey"]
    require(survey["sites"] == 8 * survey["total"] == 224 and survey["passed"] == 0, "source sample")
    require(survey["example"]["votes"] == 8 and survey["example"]["context"] == 0, "verb comparison")
    dates = data["dates"]
    third = dates["thirdMarker"]
    require(third["consistent"] + third["invalidCycle"] + third["outOfClass"] == third["fullyLabelled"],
            "calendar categories")
    require(dates["comparisons"]["1"] == [63, 63, 56], "calendar controls")
    n, images, order, kept = dates["catalogue"]
    require(max(0, images + order - n) <= kept <= min(images, order), "joint criteria")
    for trial in data["roles"]["pairedTrials"]:
        require(trial["old"][0] == trial["clean"][0] == 347, "held controls")
        for j in range(2):
            require(trial["old"][j + 1] + trial["gained"][j] - trial["lost"][j] == trial["clean"][j + 1],
                    "matched changes")
    outline = data["roles"]["outline"]
    old, new = (outline["roles"][k] for k in ("old", "clean"))
    require(old[0] == new[0] == 1375 and old[1] + outline["gains"] - outline["losses"] == new[1],
            "outline comparison")
    require(new[-1] > 0 and not data["decision"]["automaticPromotion"], "decision")
    require(data["decision"]["confirmedTranslations"] == 0, "no accepted translation")
    require((ROOT / "notebooks/23-repeated-references.ipynb").is_file(), "notebook")


if __name__ == "__main__":
    check()
    print("Repeated reference and grammar checks passed.")
