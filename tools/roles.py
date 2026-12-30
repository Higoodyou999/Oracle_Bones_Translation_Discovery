"""Recompute the public V7.3 tables with Python's standard library.

The released data contain compressed outcomes. They cannot retrain the networks.
No file is written by this module. Run from the repository root with
python -B tools/roles.py
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
from xml.etree import ElementTree as ET

if __package__:
    from .bronze import interval, paired, wilson
    from .checks import exact
else:
    from bronze import interval, paired, wilson
    from checks import exact

RESULTS = Path(__file__).resolve().parents[1] / "results"
SOURCE = RESULTS / "V7.3.json"
FIGURE = RESULTS / "V7.3-roles.svg"


def need(ok, field):
    if not ok:
        raise ValueError(f"Invalid V7.3 table at {field}")


def load():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def trials(data, cohort="all"):
    """One outcome tuple per spelling, in anonymous order."""
    blocks = data["language"]["trials"][cohort]
    width = {"all": 9, "clear": 6}[cohort]
    seen = set()
    items = []
    for code, count in blocks:
        need(type(code) is str and len(code) == width and set(code) <= {"0", "1"}, "trial encoding")
        need(code not in seen and type(count) is int and 1 <= count <= 97, "trial multiplicity")
        seen.add(code)
        items.extend([tuple(int(v) for v in code)] * count)
    need(len(items) == {"all": 97, "clear": 52}[cohort], "trial denominator")
    return items


def summary(data, cohort="all"):
    records = trials(data, cohort)
    return dict(n=len(records), hits=[sum(r[k] for r in records) for k in range(5)],
                stable=sum(r[5] for r in records), stableRight=sum(r[5] * r[4] for r in records))


def contrast(data, cohort="all", a=0, b=3):
    """Pair two of the 1, 3, 5, 8, all-group columns within each spelling."""
    need(0 <= a < 5 and 0 <= b < 5, "prefix columns")
    steps = Counter((r[a], r[b]) for r in trials(data, cohort))
    return [[1, x * y, y * (1 - x), x * (1 - y), n] for (x, y), n in sorted(steps.items())]


def missing(data):
    rows = trials(data)
    before = sum(r[5] * r[4] for r in rows)
    # Removing the answer makes correctness impossible by construction.
    return dict(ordinary=[sum(r[5] for r in rows), before],
                unrelated=[sum(r[6] for r in rows), sum(r[6] * r[7] for r in rows)],
                absent=[sum(r[8] for r in rows), 0],
                stableTwice=sum(r[5] * r[8] for r in rows),
                formerlyRight=sum(r[5] * r[4] * r[8] for r in rows))


def counts(table):
    need(all(len(row) == 5 and all(type(n) is int and 0 <= n <= 6000 for n in row)
             for row in table), "outcome bins")
    need(len({tuple(row[:4]) for row in table}) == len(table), "non-unique bins")
    need(sum(row[-1] for row in table) <= 6000, "group count")
    stat = paired(table)
    return [stat[k] for k in ("n", "families", "first", "second", "gain", "loss")]


def check_language(data):
    g = data["language"]
    need(g["training"] == 17991 and g["roles"] == 10, "supervision")
    need(g["sizes"] == [1, 3, 5, 8] and g["items"] == {"all": 7348, "clear": 2514}, "reserve")
    for method, ans in [("blind", 338), ("local", 359), ("neighbor", 364),
                        ("replaced", 362), ("alone", 367)]:
        row = g["initial"][method]
        need([row[k] for k in ("n", "groups", "items", "first")] == [1067, 679, 32, ans], method)
        need(row["right"] <= row["qualified"] <= 1067 and row["right"] <= ans <= row["top3"], method)
    row = g["initial"]["neighbor"]
    need([row["right"], row["qualified"]] == [276, 607], "cut")
    need(g["next100"] == [1757, 1653, 1789], "extra words")
    for key, n in [("byGroup", 1452), ("byLabel", 100)]:
        need(counts(g[key]) == [5219, n, 1757, 1789, 434, 402], key)
    for name, totals, expected, change in [
        ("all", [32, 40, 51, 53, 59], [46, 35], [97, 97, 32, 53, 28, 7]),
        ("clear", [18, 23, 28, 30, 31], [25, 20], [52, 52, 18, 30, 14, 2]),
    ]:
        row = summary(data, name)
        need(row["hits"] == totals and [row["stable"], row["stableRight"]] == expected, name)
        need(counts(contrast(data, name)) == change, name + " pairs")
    need(missing(data) == dict(ordinary=[46, 35], unrelated=[48, 37], absent=[35, 0],
                               stableTwice=26, formerlyRight=15), "missing answers")


def check_vision(data):
    v = data["vision"]
    need(v["choices"] == [291, 3224], "inventories")
    need([v["extra"], v["groups"]] == [13692, 1898], "additional reserve")
    for key, want in [
        ("whole", [719, 515, 501, 494, 35, 42]), ("later", [721, 516, 55, 89, 53, 19]),
        ("joined", [136, 117, 17, 20, 4, 1]), ("separate", [474, 363, 308, 298, 20, 30]),
    ]:
        t = v["first"][key]
        need([t["n"], t["groups"], *t["both"], t["gain"], t["loss"]] == want, key)
        need(t["both"] == [r[2] for r in t["views"]], key + " paired")
        need(t["both"][1] - t["both"][0] == t["gain"] - t["loss"], key + " changes")
    need(v["placement"] == [[900, 1593], [1, 160], [9, 1593]], "placement negatives")
    for name, n, totals in [
        ("local", 27, [2118, 1141, 1537, 1567, 105, 75]),
        ("omit", 27, [2118, 1141, 1451, 1491, 113, 73]),
        ("bronze", 30, [2115, 1145, 194, 342, 179, 31]),
    ]:
        t = v["tables"][name]
        need(t["labels"] == n and counts(t["bins"]) == totals, name)
        need([r[2] for r in t["views"]] == totals[2:4], name + " paired")
    need(v["stock"] == [[57, 103], [2, 13589]], "species probes")
    need(sum(r[1] for r in v["stock"]) == v["extra"], "species denominator")


def validate(data):
    need(data["release"] == "V7.3" and data["date"] == "2026-12-30", "identity")
    need(data["device"] == "NVIDIA GeForce RTX 5070 Ti", "accelerator")
    need(data["semanticAssignments"] == [], "unverified translation")
    need(data["acquisition"] == {"registered": [14, 2], "new": [5, 2], "bytes": [1529553, 591560]}, "pages")
    need(data["reader"] == dict(passages=76, plates=59, components=51, revised=12, printed=20), "reader")
    batches = data["training"]
    need([[t["fits"], t["steps"], t["batch"]] for t in batches] ==
         [[6, 2880, 152], [6, 2772, 152], [9, 1420, 240], [33, 1420, 240]], "training schedule")
    need(all(len(set(t["seeds"])) == 3 for t in batches), "seeds")
    need([[t["oracle"], t["heads"], t["bronze"]] for t in batches[:2]] ==
         [[12119, 352, 4729], [11676, 346, 4685]], "retained training inputs")
    check_language(data)
    check_vision(data)
    later = data["later"]
    need(sum(later["intake"].values()) == 122, "text lines")
    need(later["context"] == [13692, 616, 368, 11] and later["sight"] == [9341, 4614], "bronze search")
    need(later["overlap"] == [1, 1] and later["images"]["polarityCorrections"] == 9544, "bronze")
    need(later["sound"] == dict(rows=4688, duplicateOrMismatch=6, heads=3859, unambiguous=3626), "sound")
    need(later["comparisons"] == dict(absent=5, compatible=11, different=5, indeterminate=2), "sound statuses")
    review = data["search"]
    need([review[k] for k in ["positions", "selected", "contextual", "earlierPieces"]] ==
         [903, 815, 1402, 18], "review scopes")
    need(review["animals"] == [36, 18] and review["vessels"] == [15, 12, 4, 3, 1, 1], "cohorts")
    need(review["thresholds"] == dict(paired=[20, 9], metal=[6, 5], together=[4, 3], bothViews=[7, 5],
         viewsAndDrop=[4, 3], viewsAndMetal=[2, 2], stableAndMetal=[2, 2], strict=[0, 0]), "view disagreement")


def chart(data):
    steps = summary(data)["hits"][:4]
    stress = missing(data)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 542" role="img" aria-labelledby="title desc">',
           '<title id="title">Repeated evidence and the cost of a missing answer</title>',
           '<desc id="desc">In 97 known spellings, correct role calls rise from 32 to 53. '
           'With the correct answer removed, 35 wrong calls still meet all stability checks.</desc>',
           '<rect width="960" height="542" rx="16" fill="#fbfaf5"/>',
           '<g font-family="system-ui, sans-serif" fill="#153f39">',
           '<text x="36" y="41" font-size="14" font-weight="700" letter-spacing="2">V7.3 · MASKED GRAMMAR</text>',
           '<text x="36" y="84" font-size="27" font-weight="650">More passages help. A missing choice still fools the model.</text>',
           '<text x="36" y="116" font-size="17">97 known spellings · one vote per spelling · ten possible roles</text>',
           '<path d="M36 144H924M488 172V444M36 463H924" stroke="#bdccc4"/>',
           '<text x="36" y="184" font-size="18" font-weight="650">Correct roles by number of groups</text>',
           '<text x="520" y="184" font-size="18" font-weight="650">Stable calls after a choice is removed</text>']
    # Each panel spans the full 97 units. Counts accompany all bars.
    for j, (groups, n) in enumerate(zip(data["language"]["sizes"], steps)):
        y = 216 + j * 55
        label = "1 group" if groups == 1 else f"{groups} groups"
        svg += [f'<text x="36" y="{y+21}" font-size="16">{label}</text>',
                f'<rect x="124" y="{y}" width="291" height="28" rx="3" fill="#e4ebe6"/>',
                f'<rect x="124" y="{y}" width="{3*n}" height="28" rx="3" fill="#186455"/>',
                f'<text x="448" y="{y+21}" font-size="17" text-anchor="end">{n}</text>']
    for j, (key, desc) in enumerate([("ordinary", "All choices"), ("unrelated", "Unrelated choice removed"),
                                      ("absent", "Correct role removed")]):
        n, hits = stress[key]
        y = 237 + j * 78
        svg += [f'<text x="520" y="{y-9}" font-size="16">{desc}</text>',
                f'<rect x="520" y="{y}" width="291" height="26" rx="3" fill="#e4ebe6"/>',
                f'<rect x="520" y="{y}" width="{3*hits}" height="26" fill="#186455"/>',
                f'<rect x="{520+3*hits}" y="{y}" width="{3*(n-hits)}" height="26" fill="#a4472e"/>',
                f'<text x="918" y="{y+20}" font-size="16" text-anchor="end">{n-hits} wrong</text>']
    svg += ['<rect x="36" y="492" width="15" height="15" fill="#186455"/>',
            '<text x="60" y="505" font-size="16">Correct</text>',
            '<rect x="147" y="492" width="15" height="15" fill="#a4472e"/>',
            '<text x="171" y="505" font-size="16">Wrong</text>',
            '<text x="280" y="505" font-size="16">The right panel uses all eligible groups and reruns the stability tests.</text>',
            '</g></svg>', '']
    return "\n".join(svg)


def verify_files():
    data = load()
    validate(data)
    svg = chart(data)
    ET.fromstring(svg)
    need(FIGURE.read_text(encoding="utf-8") == svg, "chart")
    for fields, value in [
        (["semanticAssignments"], ["untested"]), (["acquisition", "new", 0], 14),
        (["training", 0, "bronze"], 0), (["training", 3, "fits"], 36),
        (["language", "trials", "all", 0, 0], "11111111x"),
        (["language", "trials", "all", 0, 1], True),
        (["language", "trials", "clear", 0, 1], 0),
        (["language", "trials", "all", 0, 0], data["language"]["trials"]["all"][1][0]),
        (["language", "byLabel", 0, 4], 0),
        (["language", "byGroup", 0, 3], 1001),
        (["vision", "tables", "bronze", "bins", 0, 2], -1),
        (["vision", "first", "whole", "both", 1], 510),
        (["vision", "stock", 1, 0], 0), (["later", "context", 3], 368),
        (["later", "comparisons", "absent"], 0), (["search", "thresholds", "strict", 0], 1),
        (["search", "vessels", 5], 0), (["reader", "components"], 59),
    ]:
        bad = deepcopy(data)
        part = bad
        for field in fields[:-1]:
            part = part[field]
        part[fields[-1]] = value
        try:
            validate(bad)
        except ValueError:
            continue
        raise ValueError(f"Regression survived at {fields}")
    return True


if __name__ == "__main__":
    verify_files()
    data = load()
    for scope in ("all", "clear"):
        table = contrast(data, scope)
        numbers = paired(table)
        print(scope, summary(data, scope), interval(table), exact(numbers["gain"], numbers["loss"]))
    print("Stable decisions", missing(data))
    for key in ("byGroup", "byLabel"):
        rows = data["language"][key]
        print(key, paired(rows), interval(rows))
    for name, row in data["vision"]["tables"].items():
        print(name, paired(row["bins"]), interval(row["bins"]))
