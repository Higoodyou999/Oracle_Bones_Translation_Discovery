"""Audit V7.4 from anonymous counts using standard Python.

The input contains outcomes, not observations. It supports independent recalculation
of the published comparisons. Training and image extraction require source access.
Run python -B tools/lower_marks.py from the repository root.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from copy import deepcopy
import json
from math import comb
from pathlib import Path
from xml.etree import ElementTree as ET

if __package__:
    from .bronze import wilson
    from .checks import exact
else:
    from bronze import wilson
    from checks import exact

DIR = Path(__file__).resolve().parents[1] / "results"
SOURCE = DIR / "V7.4.json"
FIGURE = DIR / "V7.4-comparison.svg"


def need(value, field):
    if not value:
        raise ValueError(f"Invalid V7.4 at {field}")


def load():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def unpack(rows, n, width):
    """Restore bit patterns with their multiplicities. The order has no meaning."""
    records, seen = [], set()
    for code, count in rows:
        need(type(code) is str and set(code) <= set("01") and len(code) == width, "code")
        need(code not in seen and type(count) is int and 0 < count <= n, "multiplicity")
        records.extend([tuple(map(int, code))] * count)
        seen.add(code)
    need(len(records) == n, "denominator")
    return records


def quantiles(pmf):
    """Central interval of a discrete distribution with no random seed."""
    need(abs(sum(pmf.values()) - 1) < 1e-8, "probability mass")
    cdf, answer = 0.0, []
    for x, p in sorted(pmf.items()):
        cdf += p
        while len(answer) < 2 and cdf >= (0.025, 0.975)[len(answer)]:
            answer.append(round(100 * x, 3))
    return answer


def resample_directions(rows):
    """Exact empirical-bootstrap interval for the average change over both directions.

    An observation contributes an integer from -2 to +2. Reuse both directions
    as a single draw every time an entry is selected.
    """
    delta = Counter(r[4] + r[5] - r[0] - r[1] for r in rows)
    n = len(rows)
    increments = {k: count / n for k, count in delta.items()}
    mass = {0: 1.0}
    for _ in range(n):
        updated = defaultdict(float)
        for a, value in mass.items():
            for b, q in increments.items():
                updated[a+b] += value * q
        mass = updated
    return quantiles({s / (2*n): q for s, q in mass.items()})


def paired(rows, left, right):
    a = [r[left] for r in rows]
    b = [r[right] for r in rows]
    plus = sum(x < y for x, y in zip(a, b))
    minus = sum(x > y for x, y in zip(a, b))
    return dict(n=len(a), baseline=sum(a), combined=sum(b), gained=plus, lost=minus,
                p=round(exact(plus, minus), 6))


def cross(data, k="first"):
    rows = unpack(data["images"]["cross"][k], 382, 6)
    return [[sum(r[j] for r in rows), sum(r[j+1] for r in rows),
             sum(r[j]*r[j+1] for r in rows)] for j in (0, 2, 4)]


def agreement(data):
    a = unpack(data["images"]["held"], 61, 5)
    return dict(n=len(a), oracle=sum(r[0] for r in a), bronze=sum(r[1] for r in a),
                combined=sum(r[2] for r in a), agree=sum(r[3] for r in a),
                right=sum(r[2]*r[3] for r in a), absent_agree=sum(r[4] for r in a))


def variant(data):
    a = unpack(data["images"]["alternate"], 35, 7)
    return dict(first=list(map(sum, zip(*a))), passed=sum(v[4]*v[5] for v in a),
                strict=sum(v[4]*v[6] for v in a))


def balanced(data, scope, field="fields"):
    """Equal class weight. A common label cannot swamp the rarer label."""
    d = data["actions"]
    keys = [s for s in d["columns"] if s in d[scope]["totals"]]
    col = keys.index(field) + 1
    cells = d[scope]["strata"]
    need(all(len(row) == len(keys)+1 and type(row[0]) is int and row[0] > 0 and
             all(type(v) is int and 0 <= v <= row[0] for v in row[1:]) for row in cells), "strata")
    avg = sum(r[col]/r[0] for r in cells)/len(cells)
    return sum(r[col] for r in cells), sum(r[0] for r in cells), round(avg, 6)


def binary_interval(data, scope, field="fields"):
    """Enumerate both empirical binomial resamplings, holding the references fixed."""
    need(scope in ("pair", "band"), "binary task")
    d = data["actions"][scope]
    index = [s for s in data["actions"]["columns"] if s in d["totals"]].index(field)+1
    def law(row):
        n = row[0]
        p = row[index]/n
        return n, [comb(n, k) * p**k * (1-p)**(n-k) for k in range(n+1)]
    (n, a), (m, b) = [law(c) for c in d["strata"]]
    pmf = defaultdict(float)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            pmf[(i*m+j*n)/(2*n*m)] += x*y
    return quantiles(pmf)


def residue(data):
    """Examples once accepted that remain after an extra disagreement flag."""
    positive, wrong = data["images"]["damage"]
    return [passed-flag for passed, flag in [positive, wrong]]


def validate(data):
    need(data["release"] == "V7.4" and data["semanticAssignments"] == [], "release")
    u = data["acquisition"]
    p = data["samples"]["paper"]
    need(u["both"] == 764 and u["folders"] == 970 and
         u["images"] == 2*sum(p.values()) == 968, "retained")
    # The screen records every reason for an exclusion. Reasons can overlap.
    omitted = u["both"] - u["images"]//2
    need(u["excluded"] == [16, 269, 11] and
         max(u["excluded"]) <= omitted == 280 <= sum(u["excluded"]), "screen")
    need(u["objects"] == 0 and u["comparison"] == [122995, 600, 600, 599], "artwork")
    need(u["bytes"] == 7059190 and u["private"] == [5, 4043207], "storage")
    need(sum(p.values()) == 484 and [p[q] for q in ("fit", "development", "overlap", "cold")] ==
         [48, 46, 8, 382], "source split")
    need([(s["fits"], s["steps"]) for s in data["training"]] ==
         [(3, 1700), (6, 1350), (6, 1750)] and all(s["maximumRestore"] == 0 for s in data["training"]), "fits")
    need(data["samples"]["alternate"] == [6825, 3188, 205, 91], "variant study")
    need(data["samples"]["small"]["heldGroups"] == 12*10+16*12, "language registry")
    x, y = cross(data), cross(data, "five")
    need(x == [[130,119,92], [129,117,96], [141,126,105]], "pair first")
    need(y[-1][:2] == [215,213] and all(a <= b for u0,v0 in zip(x,y) for a,b in zip(u0,v0)), "pair fifth")
    need(data["images"]["cross"]["cutoff"] == [[43,35,12],[44,31,13]], "cutoff")
    need(agreement(data) == dict(n=61, oracle=32, bronze=24, combined=34, agree=25, right=18, absent_agree=15),
         "agreement")
    need(variant(data) == dict(first=[24,17,6,26,27,18,4], passed=16, strict=4), "variant")
    need(residue(data) == [12,0] and data["images"]["rules"] == dict(
         alternate=[35,18,4], alternateDropped=[35,3,0], foreign=[20,3,1]), "omission")
    l = data["images"]["layout"]
    for k, n, first in [("single", 35, [12,3,1]), ("stack", 369, [23,162,0]),
                         ("stack_near",366,[22,161,0]), ("comparison",79,[15])]:
        block = l[k]
        need(block["n"] == n and block["first"] == first, "layout trial")
        need(all(a <= b <= n for a,b in zip(first,block["five"])), "layout ranks")
        if k != "comparison":
            need(0 <= block["retained"] <= min(first[:2]) <= n and
                 block["retained"] <= block["unchanged"] <= n, "boundary")
    need(sum(l[n]["n"] for n in ["single", "stack", "comparison"]) == 483, "unique objects")
    for arm in ["bare", "role"]:
        for side in ["full", "single", "blind"]:
            sheet = data["words"][arm+"-"+side]
            for group in (1, 6):
                a = sheet[str(group)]
                need(a["n"]*group == 144 and a["outsiders"]*group == 48 and a["binaryN"]*group == 24, "size")
                need(0 <= a["cleanCorrect"] <= min(a["clean"],a["first"]) and
                     a["outsideStrong"] <= a["outsiders"] and a["binary"] <= a["binaryN"], "threshold")
    t = data["words"]["role-full"]["1"]
    need(t["first"] == 37 and t["binary"] == 12 and t["outsideStrong"] == 8, "small library")
    for section, n, m in [("library",997,12), ("pair",256,2), ("band",60,2)]:
        labels = data["actions"][section]
        need(len(labels["strata"]) == m, "label count")
        for method, result in labels["totals"].items():
            need(balanced(data, section, method) == (result["first"],result["n"],result["balanced"]), "mean")
            need(result["first"] <= result["third"] <= result["n"] == n, "aggregate")
    library = data["actions"]["library"]["totals"]["fields"]
    need(library["n"]+library["outside"] == data["samples"]["newSites"] == 1260, "all groups")
    need([library[k] for k in ["first","atOne","correctAtOne","missingAtOne","outsideAtOne"]] ==
         [458,902,440,608,223], "outside vocabulary")
    need(balanced(data,"pair") == (213,256,.825630) and balanced(data,"band") == (43,60,.700000), "stress")
    need(binary_interval(data,"band")[0] < 65 < binary_interval(data,"pair")[0], "uncertainty")
    for name,n,covered,hits in [("Yin",0,0,[0,0]), ("Western_Zhou",90,84,[52,4]),
                                ("later_dictionary",412,388,[353,1])]:
        h = data["sound"][name]
        need([(r["n"],r["covered"],r["hits"]) for r in h] == [(n,covered,z) for z in hits], "sound")
    lead = data["lead"]
    need([lead[k] for k in ("unmapped","long","passed")] == [158,27,0], "screen")
    need(lead["source"] == [9,7,6] and sum(lead["wins"]) == lead["stable"] == 6, "lead")
    need(lead["nearest"] == [5,0,3] and lead["trials"] == [[1,9,279],[6,2,234],[1,2,268]], "ablation")
    need(data["reader"] == dict(passages=31,plates=29,groups=28,revised=15), "reader")


def chart(data):
    """Self-contained, accessible SVG built from released counts only."""
    a, _, b = cross(data)
    rows = unpack(data["images"]["cross"]["first"], 382, 6)
    lo, hi = resample_directions(rows)
    diff = 100*(sum(b[:2])-sum(a[:2]))/(2*len(rows))
    graphics = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="624" '
        'viewBox="0 0 1000 624" role="img" aria-labelledby="title desc">',
        '<title id="title">Transferring between scripts and across collections</title>',
        f'<desc id="desc">With layout features the model recovered {b[0]} bronze '
        f'and {b[1]} oracle drawings among 382 choices in each direction. '
        'In a separate grammar trial, balanced accuracy fell when a whole catalogue range '
        'was excluded from the examples. Whiskers show conditional central 95% intervals.</desc>',
        '<rect width="1000" height="624" rx="18" fill="#f8f7f1"/>',
        '<g fill="#183b39" font-family="DejaVu Sans,Arial,sans-serif">',
    ]
    def label(x, y, t, size=17, bold=False, color="#183b39", align="start"):
        graphics.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                        f'font-weight="{700 if bold else 400}" text-anchor="{align}">{t}</text>')

    def box(x, y, w, h, c, r=0):
        graphics.append(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" '
                        f'fill="{c}" rx="{r}"/>')

    teal, ochre, grey, ink = "#08645a", "#974a1d", "#5c7371", "#183b39"
    label(38, 44, "Two tests of generalization", 28, True)
    label(958, 42, "V7.4    /    KNOWN SIGNS", 16, True, teal, "end")
    box(38, 64, 924, 1, "#c9d4ce")
    label(38, 99, "01    Drawing retrieval", 20, True)
    label(38, 128, "Correct first choices in a library of 382 pairs", 17, False, grey)
    for x, name, color in [(600, "Image only", grey), (774, "With layout", teal)]:
        box(x, 111, 15, 15, color, 2)
        label(x+24, 125, name, 16, True, color)
    for i, title in enumerate(["Find the bronze", "Find the oracle", "Both directions"]):
        y = 161+52*i
        label(38, y+12, title, 17, True)
        # Both count bars use the same 0 to 382 scale.
        box(255, y-11, 544, 29, "#e5ebe7", 4)
        for j, (total, color) in enumerate([(a[i], grey), (b[i], teal)]):
            box(255, y-10+j*15, 544*total/382, 12, color, 2)
            label(851+75*j, y+12, str(total), 20, True, color, "middle")
    label(38, 316, f"Mean change  {diff:+.2f} pp     ·     Paired 95% interval  {lo:+.2f} to {hi:+.2f} pp", 17, True, ochre)
    box(38, 337, 924, 1, "#c9d4ce")
    label(38, 374, "02    Two ritual actions", 20, True)
    label(38, 402, "Equal weight for each action. The references stay fixed during resampling.", 17, False, grey)
    x0, width = 256, 527
    for t in (0, 25, 50, 75, 100):
        x = round(x0+width*t/100, 1)
        box(x, 433, 1, 93, "#cbdad3")
        label(x, 547, f"{t}%", 14, False, grey, "middle")
    for i, (k, title, c) in enumerate([("pair", "Across groups", teal), ("band", "Range held out", ochre)]):
        y = 456+i*52
        score, n, rate = balanced(data, k)
        l, r = binary_interval(data, k)
        start, end = [round(x0+width*s/100, 1) for s in (l, r)]
        label(38, y+6, title, 17, True)
        box(start, y-2, end-start, 4, c)
        for x in (start, end):
            box(x-1.5, y-9, 3, 18, c)
        graphics.append(f'<circle cx="{x0+width*rate:.1f}" cy="{y}" r="9" fill="{c}"/>')
        label(820, y+6, f"{rate:.1%}", 19, True, c)
        label(959, y+6, f"{score}/{n}", 16, False, ink, "end")
    label(38, 591, "Whiskers show 95% intervals. Counts on the right give unweighted totals.", 16, False, grey)
    graphics.extend(["</g>", "</svg>"])
    return "\n".join(graphics)+"\n"


def verify_files():
    data = load()
    validate(data)
    out = chart(data)
    ET.fromstring(out)
    need(out == FIGURE.read_text(encoding="utf-8"), "figure")
    need(resample_directions(unpack(data["images"]["cross"]["first"], 382, 6)) ==
         [-.131, 4.843], "paired interval")
    need(binary_interval(data, "pair") == [77.667, 87.287], "pooled interval")
    need(binary_interval(data, "band") == [55.556, 83.333], "range interval")
    for name, change in [
        ("count", lambda d: d["images"]["cross"]["first"][0].__setitem__(1, 0)),
        ("malformed", lambda d: d["images"]["held"][0].__setitem__(0, "10A00")),
        ("label stratum", lambda d: d["actions"]["band"]["strata"][0].__setitem__(2, 0)),
        ("wrong grouping", lambda d: d["samples"]["paper"].update(cold=383)),
        ("promotion", lambda d: d["semanticAssignments"].append("unverified")),
        ("objects", lambda d: d["acquisition"].update(objects=484)),
    ]:
        wrong = deepcopy(data)
        change(wrong)
        try:
            validate(wrong)
        except ValueError:
            continue
        raise ValueError(f"Accepted invalid {name}")
    return True


if __name__ == "__main__":
    verify_files()
    print("V7.4 verified: 382 drawing pairs, 61 application controls, 1,260 contexts.")
    print("Candidate readings remain hypotheses. No sign has been assigned.")
