"""Reproduce the V7.1 paired comparisons and guard the release boundaries.

No network access or additional dependencies. The two group panels describe
the same trials using different units of analysis. Never sum their totals.
"""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

if __package__:
    from .bronze import interval, paired
else:
    from bronze import interval, paired

RESULTS = Path(__file__).resolve().parents[1] / "results"
SOURCE = RESULTS / "V7.1.json"
FIGURE = RESULTS / "V7.1-views.svg"


def load():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def need(ok, description):
    if not ok:
        raise ValueError("Invalid component study at " + description)


def count(matrix):
    """Rows are catalogue conventions. Columns are proposed classes."""
    need(len(matrix) == 3 and all(len(r) == 3 for r in matrix), "division classes")
    need(all(type(n) is int and n >= 0 for r in matrix for n in r), "division cells")
    sizes = list(map(sum, matrix))
    need(all(sizes), "empty class")
    correct = [r[j] for j, r in enumerate(matrix)]
    recall = [k / n for k, n in zip(correct, sizes)]
    return dict(n=sum(sizes), classes=sizes, right=sum(correct), recall=recall,
                macro=sum(recall) / len(recall))


def compare(data, name, key="groups"):
    return paired(data["recognition"]["pairs"][name][key])


def validate(data):
    need(data["release"] == "V7.1" and data["date"] == "2026-12-30", "release")
    need(data["semanticAssignments"] == [] and data["review"] == [29, 26], "review")
    images = data["images"]
    need(images["incoming"] == images["retained"] + images["discardedStage"], "byte balance")
    need((images["images"], images["physicalComparisons"], images["newWitnesses"],
          images["trainingTargets"]) == (5, 3, 0, 0), "independence")
    models = data["models"]
    need(len({r[0] for r in models}) == len(models) == 7, "methods")
    need(all(n > 0 and len(set(seeds)) == len(seeds) == 3 for _, n, seeds in models), "seeds")
    need(models[4][2] == models[5][2] and models[2][2] == models[3][2], "paired fits")
    division = data["division"]
    need(division["groups"] == 1560 and division["maxGapRate"] == .05, "division protocol")
    for label, n in (("all", 29139), ("held", 5747)):
        d = division[label]
        a, b = (count(d[s]) for s in ("original", "trained"))
        need(a["classes"] == b["classes"] and b["n"] == n, label)
        gain, loss = d["changes"]
        need(b["right"] - a["right"] == gain - loss, "division changes")
        need(gain <= n - a["right"] and loss <= n - b["right"], "division flips")
        low, high = d["interval"]
        need(low <= 100 * (b["macro"] - a["macro"]) <= high, "recall bounds")
        test = d["internal"]
        need(len(test) == 3 and len({m for _, m in test}) == 1, "gap totals")
        need(all(m >= x >= 0 for x, m in test), "gap counts")
        need(all(x / m > division["maxGapRate"] for x, m in test), "gap limit")
    need(division["enable"] is False, "automatic division")
    rec = data["recognition"]
    need(rec["hold"] == [5272, 1387, 680, 791, 1421, 701], "held population")
    need(rec["lookup"] == [343, 2001] and rec["fit"] == [10962, 114], "image fit")
    need(rec["blindFit"] == [10380, 114], "excluded rivals")
    expected = {
        "cut": (81, 118, 47, 10), "training": (113, 118, 22, 17),
        "drawing": (118, 181, 89, 26), "rubbing": (118, 64, 11, 65),
        "orientation": (121, 118, 9, 12), "single": (442, 441, 18, 19),
    }
    need(set(rec["pairs"]) == set(expected), "paired tasks")
    for task, answers in expected.items():
        n, groups, labels = (720, 533, 80) if task == "single" else (701, 610, 60)
        for panel, size in (("groups", groups), ("spellings", labels)):
            results = compare(data, task, panel)
            need((results["n"], results["families"]) == (n, size), task + " trial count")
            need(tuple(results[k] for k in ("first", "second", "gain", "loss")) == answers,
                 task + " paired outcomes")
        low, high = rec["pairs"][task]["interval"]
        need(-1 <= low <= (answers[1] - answers[0]) / n <= high <= 1, task + " interval")
    need(118 < rec["either"] == 445 < rec["captured"] == 605 <= 701, "both labels available")
    selected, right, false_after, false_single = rec["gate"]
    need(0 <= right <= selected <= 701 and 0 <= false_after <= 701 and 0 <= false_single <= 720,
         "gate boundaries")
    need(rec["gate"] == [49, 29, 29, 6] and rec["advance"] is False, "component gate")
    anchors = rec["anchors"]
    need(anchors["all"] == [sum(anchors[k][j] for k in ("drawing", "print", "display"))
                            for j in range(3)] == [34, 23, 29], "repeated views")
    g = data["grammar"]
    need(g["methods"][3] == "words" and g["methods"][5] == "wordsNoNear", "language order")
    for key, qty, win in [("new", 1905, 1477), ("newUnique", 197, 156)]:
        sample = g["pair"][key]
        need(sample["n"] == qty and sample["wins"][3] == win, "frame comparison")
        need(len(sample["wins"]) == len(sample["ties"]) == len(sample["rates"]) == 6, "six arms")
        for hits, ties, rate in zip(sample["wins"], sample["ties"], sample["rates"]):
            need(0 <= hits <= hits + ties <= qty, "grammar tally")
            need(math.isclose((hits + ties / 2) / qty, rate, abs_tol=5.1e-7), "tie adjustment")
    decisions = g["individual"]
    need(decisions["missing"] == decisions["intact"] == g["pair"]["new"]["n"], "restore totals")
    need((decisions["correctInsert"][3], decisions["extraInsert"][3]) == (408, 28), "restores")
    for nums in (decisions["correctInsert"], decisions["extraInsert"]):
        need(len(nums) == 6 and all(0 <= x <= decisions["missing"] for x in nums), "counts")
    two = data["twoChoices"]
    need(two["alternatives"] == ["犬", "求", "tie"], "alternatives")
    for label in ("known", "family"):
        d = two[label]
        for row in d.values():
            need(0 <= row["across"] <= row["robust"] <= row["beats"] <= row["n"], "removal")
            need(0 <= row["allLabels"] <= row["beats"] and row["groups"] <= row["n"], "open")
    need([sum(r[k] for r in two["known"].values()) for k in ("n", "beats", "robust", "allLabels")]
         == [32, 29, 28, 11], "two choices")
    need([two["family"][k]["beats"] for k in "犬求"] == two["pool"][1][:2], "crop choice")
    need(two["allow"] is False and two["joined"] == {"犬": 1, "求": 0}, "part support")
    ten = data["tenDays"]
    need(ten["all"] == [112, 55, 27] and ten["phrase"] == [77, 38, 12], "formula frequency")
    need(all(sum(s) == ten["all"][0] for s in two["pool"]), "boundaries")
    need(ten["crop"]["midpoint"][0] == two["family"]["求"]["allLabels"] == 38, "link")
    need(ten["crop"]["both"] == [13, 12, 4] and ten["crop"]["final"] == [0, 0, 0], "stability")
    need(ten["rightRank"] == [1, 2] and ten["use"]["against"] == [2, 1], "transfer")
    later = data["earlierDrawings"]
    need(later["controls"] == {"wins": 9, "five": 10, "n": 11}, "before comparing")
    need(set(later["variants"]) == {"H36875", "H36935"}, "parallel sources")
    both = all(top >= n * .7 and five >= n * .9 for n, _, top, five in later["variants"].values())
    need(later["passBoth"] == both is False, "drawing threshold")
    offer = data["offering"]
    need((offer["windows"], offer["separate"], offer["firstPair"]) == (9, 8, 5), "ritual")
    need(len(set(offer["visual"])) == 3 and len(offer["grammar"]) == 4, "eligible")
    agree = set(offer["visual"]) & {x for x, v in offer["grammar"].items() if v == 3}
    need(len(agree) == offer["accept"] == 0, "unsupported insertion")
    return True


def chart(data):
    """Draw the three measured views on the same scale. Every row has 701 cases."""
    results = compare(data, "drawing")
    rub = compare(data, "rubbing")
    n = results["n"]
    rows = [("Drawing alone", results["second"], "#116652"),
            ("Both views", results["first"], "#285878"),
            ("Rubbing alone", rub["second"], "#976338")]
    text = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 400" width="920" height="400" role="img" aria-labelledby="title desc">',
            '<title id="title">Recognizing both components on 701 unfamiliar joined signs</title>',
            '<desc id="desc">' + '. '.join(f'{k} recovered {v} of {n}' for k, v, _ in rows) + '.</desc>',
            '<rect width="920" height="400" rx="18" fill="#f8f7f0"/>',
            '<g font-family="system-ui, sans-serif" fill="#173b35">',
            '<text x="38" y="49" font-size="26" font-weight="700">Recovering both parts of a joined sign</text>',
            '<text x="38" y="82" font-size="17">Same 701 test cases across all views · higher is better</text>']
    for j in range(4):
        x = 230 + 160 * j
        text.append(f'<path d="M{x} 104v198" stroke="#cbd6cb"/>')
        text.append(f'<text x="{x}" y="323" text-anchor="middle" font-size="15">{j*10}%</text>')
    for j, (label, hits, color) in enumerate(rows):
        y = 138 + j * 64
        text.extend([f'<text x="38" y="{y+6}" font-size="18">{label}</text>',
                     f'<rect x="230" y="{y-15}" width="{hits/n*1600:.3f}" height="30" rx="4" fill="{color}"/>',
                     f'<text x="885" y="{y+6}" text-anchor="end" font-size="18" font-weight="650">{hits}  ({hits/n:.1%})</text>'])
    text.append('<path d="M38 348H882" stroke="#cbd6cb"/>')
    text.append(f'<text x="38" y="379" font-size="16">Adding a rubbing to the drawing fixed {results["loss"]} answers and lost {results["gain"]} on these known signs.</text>')
    return "\n".join(text+["</g>", "</svg>", ""])


def verify_files():
    data = load()
    validate(data)
    need(FIGURE.read_text(encoding="utf8") == chart(data), "chart differs")
    ET.fromstring(chart(data))
    for keys, replacement in [
        (["semanticAssignments"], ["fake"]), (["division", "enable"], True),
        (["recognition", "pairs", "cut", "groups", 0], [1, 1, 1, 0, 1]),
        (["grammar", "pair", "new", "ties", 3], 30),
        (["twoChoices", "allow"], True), (["tenDays", "crop", "final", 0], 1),
        (["earlierDrawings", "passBoth"], True), (["offering", "grammar", "H32645"], 3),
    ]:
        bad = copy.deepcopy(data)
        row = bad
        for key in keys[:-1]:
            row = row[key]
        row[keys[-1]] = replacement
        try:
            validate(bad)
        except ValueError:
            continue
        raise ValueError(f"Invalid alteration passed validation at {keys}")
    return True


if __name__ == "__main__":
    verify_files()
    v = load()
    for name, p in v["recognition"]["pairs"].items():
        print(name, compare(v, name), interval(p["groups"], draws=1999))
