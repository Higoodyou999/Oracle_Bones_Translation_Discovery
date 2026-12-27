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
    require(sum(hist.values()) - hist["0"] == 199, "allocations with label mismatches")
    require(sum(int(k) * v for k, v in hist.items()) == sum(split["errorTypes"].values()) == 325,
            "recurring mismatches")
    require(split["absent"][-1]["histogram"] == {"0": 256}, "strict mismatches")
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

    extra = json.loads((ROOT / "results/V6-catalogue-controls.json").read_text(encoding="utf8"))
    inv = extra["inventory"]
    require(sum(r[0] for r in inv["checks"].values()) == inv["missing"] == 1914, "catalogue gaps")
    require(inv["missing"] - inv["checks"]["other"][0] == inv["flagged"][0] == 122, "review set")
    require(inv["storedAlternatives"] <= inv["normalizedAlternatives"] <= inv["main"], "metadata")
    fit = extra["fitted"]
    arms = fit["spellings"]
    base = arms["original"]["single"]
    require(base["inRuns"] == 199 and base["mismatches"] == sum(split["errorTypes"].values()), "prior counts")
    require(base["coListed"] == 270 + 22 and base["unrelated"] == 33, "competing transcriptions")
    require(sum(r["verified"] for r in arms.values()) == 370756, "verified contrasts")
    for a in arms.values():
        for key, choices in [("single", 79), ("double", 78)]:
            t = a[key]
            require(t["mismatches"] == t["coListed"] + t["unrelated"], "omission counts")
            require(t["choices"] == choices and 0 <= t["inRuns"] <= split["repeats"], "omission setup")
        require(a["unmapped"] == a["double"]["coListed"] == 0, "group results")
        require(a["identity"][0] == test["n"], "fixed test")
        require(a["mask"]["yu"][-1] == 0 and a["mask"]["after"][-1] == a["mask"]["reference"][-1],
                "neighbor dependence")
    require(fit["particleDecisions"] == sum(a["mask"]["reference"][-1] for a in arms.values()), "particle")
    require(fit["reruns"] == 5 * len(fit["cycles"]) and fit["models"] == 4 * fit["reruns"], "fits")
    for name, r in fit["cycles"].items():
        values = r["evaluation"]
        require(all(len(v) == 5 for v in values.values()), "paired runs")
        require(all(0 <= k <= n <= test["n"] for k, n in zip(values["errors"], values["accepted"])),
                "individual decisions")
        if name.endswith("Size"):
            control = fit["cycles"][name[:-4]]
            require(r["fit"][:2] == control["fit"][:2] and r["fit"][2] == fit["before"]
                    and control["fit"][2] == 0, "size comparison")
            require(fit["repeatedWrong"][name[:-4]]["sameCase"] == 5, "one repeated query")
    roles = extra["roles"]
    require(roles["earlier"] == new[1] and roles["earlier"] + roles["gained"] - roles["lost"]
            == roles["corrected"] <= roles["n"], "role changes")
    require(roles["changed"] - roles["gained"] - roles["lost"] == 274, "other role changes")
    for key in ("unfiltered", "edition", "actions"):
        info = roles[key]
        require(0 <= info["robustCorrect"] <= info["robust"] <= info["n"], "role stability")
        require(all(0 <= v <= info["n"] for v in info["hits"].values()), "role checks")
    f = extra["formulas"]
    votes = f["results"]["baseline"][2]
    require(f["repeated"][1:] == [votes * (votes - 1) // 2, 13, 0], "visible comparisons")
    require(f["donors"][0] - f["donors"][1] == 161 and f["results"]["held"][2] == 1, "wording control")
    require(not fit["automaticPromotion"] and extra["confirmedTranslations"] == 0, "decision after review")
    require((ROOT / "notebooks/23-repeated-references.ipynb").is_file(), "notebook")


if __name__ == "__main__":
    check()
    print("Repeated reference and grammar checks passed.")
