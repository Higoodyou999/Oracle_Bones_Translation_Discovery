"""Reconstruct V7.2 paired comparisons using anonymous trial counts only."""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import json
from math import comb
from pathlib import Path
from xml.etree import ElementTree as ET

if __package__:
    from .bronze import paired, interval, wilson
else:
    from bronze import paired, interval, wilson

RESULTS = Path(__file__).resolve().parents[1] / "results"
SOURCE = RESULTS / "V7.2.json"
FIGURE = RESULTS / "V7.2-context.svg"
METHODS = ["alignment", "singleLine", "samePlate"]
STEPS = [1, 3, 8, "unique"]


def load():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def need(value, key):
    if not value:
        raise ValueError(f"Invalid reading study at {key}")


def exact(gain, loss):
    """Two-sided exact paired sign test, conditional on a change."""
    n = gain + loss
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(gain, loss) + 1)) / 2**n)


def outcomes(data, scope, method, step):
    # Three blocks of four bits per trial. Repeated patterns have a multiplicity.
    field = 4 * METHODS.index(method) + STEPS.index(step)
    for bits, count in data["grammar"]["cases"][scope]:
        need(isinstance(bits, str) and len(bits) == 12 and set(bits) <= set("01"), "trial bits")
        need(type(count) is int and 0 < count <= 48, "pattern count")
        yield from [int(bits[field])] * count


def contrast(data, scope, left, right):
    """Use two paired conditions on the same 48 spellings. Positive favors right."""
    a = list(outcomes(data, scope, *left))
    b = list(outcomes(data, scope, *right))
    need(len(a) == len(b) == 48, "spelling denominator")
    c = Counter(zip(a, b))
    g, l = c[0, 1], c[1, 0]
    return dict(before=sum(a), after=sum(b), gain=g, loss=l, both=c[1, 1], neither=c[0, 0],
                p=round(exact(g, l), 5))


def agreement(data, policy="both"):
    """Descriptive rates. Removing the answer is a repeat on the same queries."""
    rows = data["image"]["agreement"]
    return {k: (v[policy]["agree"], v[policy]["tested"]) for k, v in rows.items()}


def language(data):
    info = data["grammar"]
    need(info["methods"] == METHODS, "method order")
    pool = info["registered"]
    need([pool[k] for k in ("references", "test", "outside")] == [288, 384, 64], "support and query")
    need(sum(pool[k] for k in ("references", "test", "outside")) == pool["holdoutGroups"], "linked groups")
    need(len(info["folds"]) == 2 and info["useCompanion"] is False, "training split")
    for key in ["row", "cold", "all"]:
        cells = info["cases"][key]
        need(len(set(x[0] for x in cells)) == len(cells), "duplicate pattern")
        for method in METHODS:
            ref = info["stats"][key][method]
            hits = [sum(outcomes(data, key, method, step)) for step in STEPS]
            need(hits == ref["first"] and all(0 <= k <= 48 for k in hits), "spelling counts")
            need(0 <= ref["correct"] <= ref["retained"] <= 48, "retained")
            need(all(0 <= v <= 384 for v in ref["offsets"]), "cyclic shifts")
            need(len(ref["seeds"]) == (1 if method == "alignment" else 3), "starts")
        pairs = info["comparisons"][key]
        need({(r["first"], r["second"]) for r in pairs} ==
             {(METHODS[i], METHODS[j]) for i in range(3) for j in range(i)}, "pair set")
        for r in pairs:
            z = contrast(data, key, (r["second"], 8), (r["first"], 8))
            need([z["gain"], z["loss"], z["both"], z["p"], z["both"] + z["neither"]] ==
                 [r["gained"], r["lost"], r["sameCorrect"], r["pairedP"], r["tied"]], "paired test")
    need(info["stats"]["cold"]["singleLine"]["first"] == [14, 23, 32, 30], "registered text test")
    need(info["missing"]["allMethods"] == dict(strictCorrect=4, strictWrong=0,
                                              strictRemoved=0, strictOutsiders=0), "text without answer")


def visual(data):
    view = data["image"]
    need(view["turnOn"] is False and view["afterMainTest"] is True, "exploratory decision")
    need(view["photos"]["train"] == 10740 and view["classes"] == 429, "image training")
    scored = view["comparisons"]
    for label, m in scored.items():
        need(m["total"] == view["photos"]["calscore" if label == "cal" else label[2:]], label)
        need(0 <= m["present"] <= m["total"], "coverage")
        need(0 <= m["retainedRight"] <= m["retained"] <= m["total"], "positive threshold")
        need(m["retainedRight"] + m["retainedWrong"] == m["retained"], "positive counts")
        need(m["outAccepted"] <= m["total"] - m["present"], "outside list")
        need(0 <= m["forcedAbsent"] <= m["present"], "deletion")
        for k in ("drawing", "rubbing", "paired"):
            need(0 <= m[k] <= m["present"], "first choice")
    for k in ("drawing", "rubbing"):
        hits = paired(view[k+"ToPair"])
        need([hits["families"], hits["n"], hits["first"], hits["second"]] ==
             [48, 384, scored["48query"][k], scored["48query"]["paired"]], "views")
    refs = {"present": ("48query", "retained"), "missing": ("48query", "forcedAbsent"),
            "notListed": ("48other", "outAccepted")}
    for name, (key, metric) in refs.items():
        for policy in ["conditional", "both"]:
            row = view["agreement"][name][policy]
            need(row["tested"] == scored[key]["total"] and row["visual"] == scored[key][metric], name)
            need(0 <= row["agree"] <= row["visual"] <= row["tested"], "shape and text")
            need(row["agree"] + row["rejected"] == row["tested"], "rejections")
            need(row["agree"] == row["correct"] + row["incorrect"], "agreements")
            need(name == "present" or row["correct"] == 0, "unknown option counted as true")
    need(agreement(data) == dict(present=(28, 384), missing=(0, 384), notListed=(0, 64)), "selection")
    need(agreement(data, "conditional")["notListed"] == (1, 64), "weaker selection")
    need([scored[str(k)+"query"]["forcedAbsent"] for k in (48, 64)] == [8, 14], "stress test")
    mixed = data["componentSelector"]
    need(mixed["cold"] == [75, 55, 25] and mixed["turnOn"] is False, "two-part controls")
    need(mixed["both"] == dict(selector=15, pooled=9, rubbing=8, drawing=16, fixed80=17), "weights")


def days(data):
    cal = data["calendar"]
    need(sum(cal["boundaries"].values()) == cal["seen"] == 3282, "day scan")
    need(cal["seen"] - cal["boundaries"]["valid"] == 34 and not cal["replaced"], "irregular")
    need(cal["split"]["train"]["days"] + cal["split"]["unseen"]["days"] == 60, "day types")
    for stage in ("ordinary", "unseen"):
        for mode in ("drawing", "rubbing", "both"):
            sums = paired(cal["outcomes"][stage][mode])
            m = cal["metrics"][stage][mode]
            need(sums["n"] == m["n"] == cal["split"][stage]["cases"], "day count")
            need(sums["families"] == cal["split"][stage]["objects"], "day clusters")
            need([sums[k] for k in ("first", "second", "gain", "loss")] ==
                 [m["plain"], m["legal"], m["gained"], m["lost"]], "day reconstruction")
            need(m["lost"] == 0 and m["legal"] <= m["top3"] <= m["n"], "cycle condition")


def validate(data):
    need(data["release"] == "V7.2" and data["date"] == "2026-12-30", "release")
    need(data["fits"] == [12, 3, 3, 3] and len(data["seeds"]) == 4, "training runs")
    need(all(len(set(row)) == 3 for row in data["seeds"]), "distinct seeds")
    need(data["semanticAssignments"] == [] and [data["passages"], data["plates"]] == [57, 54], "claims")
    src = data["sources"]
    need(src["placedPages"] + src["calendarNew"] == 16 and src["calendarReused"] == 5, "pages")
    need(src["placedBytes"] + src["calendarBytes"] == 5581244, "bytes")
    begin, end = src["heldRange"]
    need(begin == 56189 and end == 56211 and end-begin+1 == src["uncertain"] + len(set(src["directlyLocated"])), "index")
    need(src["liveLabelsChanged"] == 0, "index replacement")
    language(data)
    visual(data)
    days(data)
    t, v = data["textScreen"], data["imageScreen"]
    dropped = sum(count for k, count in t["removals"].items() if k != "unusable")
    need(t["eligiblePositions"] - dropped == t["selected"] == 769, "recurring uses")
    need(t["positions"] == v["paired"] + v["excluded"] == 1914, "image exclusions")
    need([t[k] for k in ("scanned", "eligibleFamilies", "scored", "three", "eight", "eightSix", "eightStrict")]
         == [523, 114, 113, 84, 22, 2, 1], "text screening")
    need([v["shape"], v["enough"], v["agreement"]] == [45, 19, 0], "visual screening")
    rite = data["royal"]
    need([rite[k] for k in ("calendarLabels", "labels", "groups", "independent")] == [41, 11, 33, 21], "royal comparison")
    need(rite["contexts"] == 23 and rite["textAgreement"] == 6 and rite["shapePooled"] == [20, 30], "word group")
    need(rite["shapePosition"] == 1 and rite["earlierProposal"] and rite["sameLineContrast"]
         and not rite["earlierReadingInChoices"], "prior work")
    return True


def chart(data):
    """Render a standalone accessible figure. The independent unit is the spelling."""
    items = [("One use", 1), ("Three uses", 3), ("Eight uses", 8), ("After removing repeats", "unique")]
    text = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 930 455" role="img" aria-labelledby="t desc">',
            '<title id="t">Hidden spellings matched from text</title>',
            '<desc id="desc">Among 24 possible choices, the single-passage model matched 14, 23 and 32 of 48 spellings. After removing repeated masked patterns it matched 30.</desc>',
            '<rect width="930" height="455" rx="18" fill="#f5f7f3"/>',
            '<g font-family="system-ui,sans-serif" fill="#143f37">',
            '<text x="40" y="52" font-size="28" font-weight="700">One sign in several passages</text>',
            '<text x="40" y="88" font-size="17">First choice among 24 held-out spellings · same 48 answers at each step</text>']
    for j in range(5):
        x = 254 + 132*j
        text.extend([f'<path d="M{x} 112v222" stroke="#c8d7cd"/>',
                     f'<text x="{x}" y="358" font-size="16" text-anchor="middle">{j*12}</text>'])
    for j, (name, key) in enumerate(items):
        count = sum(outcomes(data, "cold", "singleLine", key))
        y = 141+55*j
        color = ["#598079", "#598079", "#126250", "#aa6032"][j]
        text.extend([f'<text x="40" y="{y+6}" font-size="17">{name}</text>',
                     f'<rect x="254" y="{y-15}" width="{11*count}" height="30" rx="4" fill="{color}"/>',
                     f'<text x="880" y="{y+6}" font-size="18" font-weight="700" text-anchor="end">{count} / 48</text>'])
    text.extend(['<path d="M40 383H890" stroke="#c8d7cd"/>',
                 '<text x="40" y="418" font-size="16">Removing repeated text patterns can shrink both the query set and the comparison set.</text>',
                 '</g></svg>', ''])
    return "\n".join(text)


def verify_files():
    data = load()
    validate(data)
    need(FIGURE.read_text(encoding="utf-8") == chart(data), "chart")
    ET.fromstring(chart(data))
    for path, value in [
        (["semanticAssignments"], ["unsupported"]), (["grammar", "cases", "cold", 0, 1], 0),
        (["grammar", "stats", "cold", "singleLine", "first", 2], 33),
        (["grammar", "comparisons", "row", 0, "gained"], 42),
        (["image", "agreement", "missing", "both", "correct"], 1),
        (["image", "comparisons", "48query", "forcedAbsent"], 7),
        (["componentSelector", "turnOn"], True),
        (["calendar", "outcomes", "ordinary", "both", 0, 0], 2_000),
        (["calendar", "replaced"], ["fake"]), (["royal", "earlierReadingInChoices"], True),
        (["sources", "uncertain"], 0), (["imageScreen", "agreement"], 1),
    ]:
        bad = deepcopy(data)
        row = bad
        for k in path[:-1]:
            row = row[k]
        row[path[-1]] = value
        try:
            validate(bad)
        except ValueError:
            continue
        raise ValueError(f"Bad data passed validation at {path}")
    return True


if __name__ == "__main__":
    verify_files()
    doc = load()
    line = lambda step: ("singleLine", step)
    for a, b in ((1, 8), (8, "unique")):
        print("Grammar", a, b, contrast(doc, "cold", line(a), line(b)))
    for m in ["drawingToPair", "rubbingToPair"]:
        print(m, paired(doc["image"][m]), interval(doc["image"][m]))
    for key in ["drawing", "rubbing", "both"]:
        print("held-out day pairs", key, paired(doc["calendar"]["outcomes"]["unseen"][key]))
    print("After agreement", agreement(doc))
