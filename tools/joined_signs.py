"""Recompute the aggregate checks for adjacent, joined and single sign readings."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(value, message):
    if not value:
        raise ValueError(message)


def outcomes(panel):
    """Return counts in the order neither, marked only, automatic only, both."""
    rows = panel["histogram"]
    require(all(len(row) == 5 and min(row) >= 0 and row[4] > 0 for row in rows), "Bad histogram")
    require(sum(row[4] for row in rows) == panel["groups"], "Bad group count")
    matrix = [sum(row[j] * row[4] for row in rows) for j in range(4)]
    neither, marked, automatic, both = matrix
    require(sum(matrix) == panel["n"], "Missing positions")
    require(automatic + both == panel["right"], "Wrong automatic total")
    require(marked + both == panel["given"], "Wrong marked total")
    return matrix


def check():
    study = json.loads((ROOT / "results/V6-joined-signs.json").read_text(encoding="utf8"))
    require(study["release"] == "V6", "Research phase")
    require(study["train"]["pairsWithEither"] == 0, "Livestock pair in fitting")
    require(study["train"]["classes"] == 195, "Single-character vocabulary")
    first = study["firstModel"]
    require([sum(row) for row in first["known"]] == [1599, 308, 1200], "First test")
    require([sum(row) for row in first["sameSpelling"]] == [0, 109, 292], "Matched cohort")
    require(first["highSpecies"] == [14, 0, 1, 13], "Confident false matches")
    totals = {}
    for part in ("main", "reserve"):
        panels = study[part]
        for name, record in panels.items():
            n = record["n"]
            require(0 < record["groups"] <= n, "Family counts")
            require(0 <= record["right"] <= n and record["sheepOverCattle"] == 0, "Control result")
            if "strongRight" in record:
                require(0 <= record["strongRight"] <= min(record["right"], record["strongPairs"]), "Agreement")
                require(record["right"] <= min(record["upper"], record["lower"]) <= n, "Ordered pair")
                require(record["upper"] + record["lower"] - record["right"] <= n, "Component totals")
        for pair, subset in zip(("isolated", "neighbors", "joined"),
                                ("animalSingle", "animalNeighbors", "animalJoined")):
            require(panels[subset]["n"] <= panels[pair]["n"], "Subset")
        totals[part] = outcomes(panels["neighbors"])
        outcomes(panels["animalNeighbors"])
    require(totals == {"main": [275, 128, 37, 1510], "reserve": [150, 56, 17, 1017]}, "Crop comparison")
    animal = study["animalShape"]
    require(sum(animal["supportCounts"]) == animal["strong"] == 17, "Animal positions")
    require(len(animal["supportCounts"]) == animal["strongGroups"] == 9, "Animal groups")
    require(animal["strong"] <= animal["both"] <= animal["topPair"] <= animal["n"], "Animal agreement")
    bird = study["birdShape"]
    require(bird["strongGroups"] == 3 and bird["strong"] == 4 and bird["tested"] == 17, "Component evidence")
    require(bird["knownBird"] == [2, 5] and bird["knownBase"] == [4, 7], "Component controls")
    require(study["priorInterpretations"] == ["H36003"] and study["openExamples"] == ["H35903"], "Study status")
    require(study["approvedReadings"] == [], "Unexpected promotion")
    print("Checked separate and joined readings, paired crop outcomes and discovery status.")


if __name__ == "__main__":
    check()
