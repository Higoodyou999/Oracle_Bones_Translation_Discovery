"""Recompute the V7.5 counts, paired uncertainty and chart from anonymous outcomes.

Run from the repository root with Python 3.10 or newer. No third-party dependency.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import json
from math import comb, isfinite
from pathlib import Path
from random import Random
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1] / "results"
INPUT = ROOT / "V7.5.json"
CHART = ROOT / "V7.5-comparison.svg"
METHODS = ["earlier", "syntax", "layout", "rotation"]


def load():
    return json.loads(INPUT.read_text(encoding="utf8"))


def need(condition, label):
    if not condition:
        raise ValueError(f"Invalid V7.5 evidence for {label}")


def rate(a, b):
    return a / b if b else 0.0


def unpack(rows, size, width):
    """Expand a permutation-free frequency table. The page order is never used."""
    items = []
    seen = set()
    for row in rows:
        need(len(row) == width+1, "width")
        need(all(type(n) is int and n >= 0 for n in row), "integer counts")
        count, *key = row
        need(1 <= count <= size and tuple(key) not in seen, "frequency")
        seen.add(tuple(key))
        items.extend([tuple(key)]*count)
        need(len(items) <= size, "oversize")
    need(len(items) == size, "sample size")
    return items


def page_rows(data):
    need(data["order"]["methods"] == METHODS, "method order")
    out = unpack(data["order"]["vectors"], 706, 20)
    for row in out:
        multi, ref, both, turns = row[:4]
        need(multi in (0, 1) and turns <= ref and both <= ref, "test denominator")
        for col in range(4, 20, 4):
            right, wrong, cross, moved = row[col:col+4]
            need(moved <= min(right, turns) and right <= both and cross <= wrong, "flow")
            # The flag requires two passages with three known signs each.
            # A shorter second line can still produce a cross-passage error.
    return out


def score(rows, method):
    """Sum the counts first. Each directed link gets one unit in the micro score."""
    pos = 4 + 4*METHODS.index(method)
    vals = [sum(row[i] for row in rows) for i in [1, 2, 3, pos, pos+1, pos+2, pos+3]]
    total, both, turns, linked, wrong, cross, moved = vals
    return dict(realLinks=total, both=both, turns=turns, linked=linked, wrongLinks=wrong,
                cross=cross, turnsRight=moved, breaks=both-linked,
                linkF1=rate(2*linked, total+linked+wrong),
                precision=rate(linked, linked+wrong), recall=rate(linked, total),
                turnRecall=rate(moved, turns))


def direction(rows):
    tally = Counter("higher" if r[8] > r[4] else "same" if r[8] == r[4] else "lower" for r in rows)
    return {k: tally[k] for k in ["higher", "same", "lower"]}


def sign_probability(up, down):
    """Exact two-sided sign test on page-level wins. Ties are dropped."""
    sample = up+down
    return min(1.0, 2*sum(comb(sample, i) for i in range(min(up, down)+1))/(2**sample))


def order_decision(earlier, new):
    return (new["linkF1"] > earlier["linkF1"] and new["cross"] <= earlier["cross"]
            and new["wrongLinks"] <= earlier["wrongLinks"])


def bit_table(entries, n, fields):
    rows = unpack(entries, n, fields)
    need(all(v in (0, 1) for row in rows for v in row), "binary hit")
    a, b = fields-2, fields-1
    return dict(counts=list(map(sum, zip(*rows))),
                gains=sum(r[b] > r[a] for r in rows), losses=sum(r[b] < r[a] for r in rows))


def sensitivity(rows, count=4000, seed=61597):
    """Independent bootstrap after anonymization, with a fresh deterministic draw order.

    Return percentile limits in percentage points. One resampling unit is a
    page and its linked physical group. Both policies always use the same draw.
    """
    if not rows or count < 2:
        raise ValueError("Provide observations and at least two draws")
    rng = Random(seed)
    cells = [(p[1], p[4], p[5], p[8], p[9], p[12], p[13]) for p in rows]
    samples = [[], []]
    for _ in range(count):
        n, old, bad, new, err, geo, miss = map(sum, zip(*rng.choices(cells, k=len(cells))))
        a = rate(2*old, old+bad+n)
        b = rate(2*new, new+err+n)
        c = rate(2*geo, geo+miss+n)
        samples[0].append(100*(b-a))
        samples[1].append(100*(b-c))

    def band(v):
        v.sort()
        return [round(v[int((len(v)-1)*p)], 3) for p in [.025, .975]]
    return [band(x) for x in samples]


def verify_group(rows, expected):
    for k, v in rows.items():
        if k in ("precision", "recall", "turnRecall"):
            continue
        need(k in expected and round(v, 6) == expected[k], "regenerated "+k)
    need(0 <= expected["unclearLinks"] <= expected["wrongLinks"]-expected["cross"], "uncertain")


def validate(data):
    need(data["release"] == "V7.5" and data["semanticAssignments"] == [], "status")
    need(data["device"].startswith("NVIDIA "), "hardware")
    e = data["training"]["edgeCounts"]
    need(e["positive"]+e["negative"]+e["ignored"] == e["candidates"] == 173586, "link observations")
    need((e["positive"], e["ignored"]) == (10935, 10378), "ambiguous pairs")
    splits = data["splits"]
    need([splits[k]["n"] for k in ("fit", "dev", "held", "extra")] ==
         [3298, 1410, 1494, 706], "frozen groups")
    need([splits[k]["main"] for k in ("fit", "held", "extra")] == [20994, 12663, 6132], "positions")
    for a, v in data["visual"].items():
        need(v["unseen"] == 507 and v["total"] == splits["held"]["main"], "held denominator")
        need(round(rate(2*v["found"], v["total"]+v["found"]+v["extras"]), 6) == v["f1"], "box F1")
        need(round(rate(2*v["linked"], v["realLinks"]+v["adjacent"]), 6) == v["linkF1"], "link F1")
        need(v["wrongLinks"]+v["linked"] == v["adjacent"], "strict links")
        need(a in ("linked", "boxes"), "visual method")
    a, b = (data["visual"][k] for k in ("boxes", "linked"))
    need([b[k]-a[k] for k in ("found", "extras", "coldHit", "linked", "cross")] ==
         [-112, -197, -6, 551, -272], "detector tradeoff")
    rows = page_rows(data)
    multi = [v for v in rows if v[0]]
    need(len(multi) == splits["extra"]["long"] == 199, "multiple passages")
    primary = data["order"]["primary"]
    scores = {k: score(rows, k) for k in METHODS}
    for k in METHODS:
        verify_group(scores[k], primary[k])
    for k, row in zip(METHODS[:2], primary["multi"]):
        verify_group(score(multi, k), row)
    need(primary["changes"]["pages"] == direction(rows), "page changes")
    for label, name in [("changes", "earlier"), ("vsLayout", "layout")]:
        d = primary[label]
        for k in ["linkF1", "precision", "turnRecall", "linked", "wrongLinks", "cross", "breaks", "turnsRight"]:
            value, low, high = d[k]
            need(isfinite(value) and low <= value <= high, "sampling interval")
            need(round(scores["syntax"][k]-scores[name][k], 7) == value, "paired difference")
    need(order_decision(scores["earlier"], scores["syntax"]), "fixed decision")
    for k in ["primary", "earlierTest"]:
        t = data["order"][k]
        moves = t["moves"]
        need(t["earlier"]["linked"] == moves["retained"]+moves["lost"], "link losses")
        need(t["syntax"]["linked"] == moves["retained"]+moves["gained"], "recoveries")
        for row in [*t["secondary"], *t["multi"], *[t[m] for m in METHODS]]:
            need(row["both"] == row["linked"]+row["breaks"] <= row["realLinks"], "observed ends")
            need(row["turnsRight"] <= row["turns"], "column turn")
            need(row["linkF1"] == round(rate(2*row["linked"], row["realLinks"]+row["linked"]+row["wrongLinks"]), 6),
                 "recomputed F1")
    for k in ("linked", "wrongLinks", "cross", "breaks"):
        need(data["order"]["earlierTest"]["earlier"][k] == b[k], "test origin")
    q = data["lookup"]
    need(bit_table(q["first"], 60, 4) == dict(counts=[5, 26, 27, 33], gains=6, losses=0), "search")
    need((q["targets"], q["available"], q["withoutFrame"]) == (56, 55, [19, 19]), "negative control")
    need(q["targets"]+q["frames"] == 60, "preface")
    x, y = q["pairs"]["paired"], q["pairs"]["different"]
    need((x["right"], x["common"], x["n"], y["any"], y["n"]) == (14, 20, 30, 77, 1740), "intersection")
    need(x["exact"]+x["other"]+x["ambiguous"] == x["pairs"], "shared cells")
    p = data["printed"]
    need(bit_table(p["rank1"], 585, 3) == dict(counts=[303, 389, 393], gains=11, losses=7), "print order")
    t = p["observed"]
    need((t["knownGroups"], t["printedSites"], t["located"], t["regions"], t["sites"]) ==
         (61, 585, 477, 3512, 46310), "historical locations")
    need(t["links"] == p["links"]["before"] == 251 and t["trueLinks"] == p["links"]["total"] == 432, "reprint links")
    need(251+p["links"]["gained"]-p["links"]["lost"] == p["links"]["after"] == 258, "changes")
    need(p["guard"]["falseHits"] == 0 and p["guard"]["recovered"] == 61 and p["guard"]["shifted"] == 122,
         "alignment control")
    u = p["unresolved"]
    need(u["directions"] == 2*u["newPairs"] == 672 and u["accepted"] == 0, "reflections")
    need((u["sources"], u["objects"], u["reprints"], u["projections"], u["half"], u["top"], u["excluded"]) ==
         (31, 29, 32, 35, 22, 19, 28), "reprint exclusion")
    need(p["queried"] == 177 and u["newWords"] == p["knownJoin"]["addedObjects"] == 0, "independence")
    a = data["intake"]
    need(a["views"] == 409 and a["files"] == 28 and a["lexicalVotes"] == 0, "museum")
    need(sum(a["channel"].values()) == a["groups"] == 202, "photo groups")
    need(a["groups"]-a["channel"]["metadata"] == a["files"], "retained photos")
    r = data["reader"]
    need((r["passages"], r["plates"], r["groups"], r["revised"], r["copies"]) == (53, 49, 47, 37, 33), "reader")
    need((r["scans"], r["photos"], r["printLocations"]) == (t["sheets"], a["files"], u["projections"]), "assets")
    s = data["stroke"]
    need(s["cases"] == s["supported"]+s["outside"] == 433 and s["eligible"] == 0, "coverage")
    return True


def chart(data):
    """Inline SVG for both light and dark GitHub themes. Every label includes a unit."""
    rows = page_rows(data)
    a, b = [score(rows, k) for k in METHODS[:2]]
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 644" width="1060" height="644" '
        'role="img" aria-labelledby="title desc">',
        '<title id="title">Reading order on 706 additional rubbings</title>',
        '<desc id="desc">Compared with the earlier order, the new policy reduces cross-passage links '
        'from 164 to 120. It gains 145 correct links and loses 159. On 199 multi-passage tests '
        'correct links fall from 1176 to 1145.</desc>',
        '<rect width="1060" height="644" rx="18" fill="#f7f8f2"/>',
        '<g font-family="DejaVu Sans,Arial,sans-serif">',
    ]
    ink, grey, green, rust = "#183d39", "#5c6d77", "#076a57", "#934216"

    def text(x, y, title, size=18, color=ink, bold=False, align="start"):
        weight = 700 if bold else 400
        lines.append(f'<text x="{x}" y="{y}" font-weight="{weight}" font-size="{size}" '
                     f'fill="{color}" text-anchor="{align}">{title}</text>')

    def bar(x, y, w, h, fill, r=3):
        lines.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="{r}" fill="{fill}"/>')

    text(42, 47, "PROJECT ORACLE    /    V7.5     •     706 ADDITIONAL RUBBINGS", 16, green, True)
    text(42, 96, "Fewer false links, with a cost in coverage", 33, ink, True)
    text(42, 131, "Both methods start from the same detected signs. The bars use a 0 to 100 percent scale.", 17)
    bar(663, 160, 16, 16, grey)
    text(687, 175, "Earlier", 17, grey, True)
    bar(791, 160, 16, 16, green)
    text(815, 175, "Learned order", 17, green, True)
    for y, label, key, den, note in [
            (213, "Precision", "precision", None, "Correct / proposed"),
            (291, "Recall", "recall", "realLinks", "Correct / reference"),
            (369, "Column turns", "turnRecall", "turns", "Correct / marked moves")]:
        text(42, y+11, label, 21, ink, True)
        text(42, y+36, note, 16, grey)
        for j, (cell, col) in enumerate([(a, grey), (b, green)]):
            qty = cell["turnsRight" if key == "turnRecall" else "linked"]
            total = cell[den] if den else cell["linked"]+cell["wrongLinks"]
            bar(285, y+j*24, 480., 15, "#e0e6e0")
            bar(285, y+j*24, 480.*cell[key], 15, col)
            text(915, y+14+j*24, f"{qty:,} / {total:,}", 16, col, False, "end")
            text(1010, y+14+j*24, f"{cell[key]:.1%}", 17, col, True, "end")
    bar(40, 441, 980, 2, "#d3ddd5")
    for j, (label, key) in enumerate([("Cross passages", "cross"), ("Wrong or unverified", "wrongLinks"),
                                      ("Missed between found signs", "breaks")]):
        x = [42, 348, 668][j]
        text(x, 485, label, 18, ink, True)
        text(x, 529, f'{a[key]:,} → {b[key]:,}', 31, green if b[key] < a[key] else rust, True)
    text(42, 584, "Of 4,127 directed links, 2,347 were recovered both ways. The new order gained 145 and lost 159.", 17)
    text(42, 613, "Cross-passage errors are included in the wrong or unverified count. Reference readings remain intact.", 16, grey)
    lines.extend(["</g>", "</svg>"])
    return "\n".join(lines)+"\n"


def verify_files():
    data = load()
    validate(data)
    figure = chart(data)
    ElementTree.fromstring(figure)
    need(CHART.read_text(encoding="utf8") == figure, "plot")
    rows = page_rows(data)
    need(direction(rows) == dict(higher=97, lower=95, same=514), "paired page directions")
    need(sign_probability(0, 0) == 1 and sign_probability(4, 0) == .125, "edge cases")
    need(sensitivity([(0,)*20], 10) == [[0., 0.], [0., 0.]], "empty observation")
    need(score([], "syntax")["linkF1"] == 0, "empty input")
    # Each damaged copy has to fail for its own reason.
    for key, damage in [
        ("frequency", lambda d: d["order"]["vectors"][0].__setitem__(0, 0)),
        ("label", lambda d: d["order"]["methods"].reverse()),
        ("inconsistent counts", lambda d: d["order"]["primary"]["moves"].update(lost=0)),
        ("column turn", lambda d: d["order"]["vectors"][0].__setitem__(8, 9)),
        ("uncertain link", lambda d: d["order"]["primary"]["syntax"].update(unclearLinks=1000)),
        ("diviner control", lambda d: d["lookup"]["withoutFrame"].__setitem__(1, 25)),
        ("objects", lambda d: d["printed"]["unresolved"].update(objects=31)),
        ("image", lambda d: d["printed"]["knownJoin"].update(addedObjects=1)),
        ("gloss", lambda d: d["semanticAssignments"].append("proposed")),
        ("photo", lambda d: d["intake"].update(lexicalVotes=1)),
    ]:
        faulty = deepcopy(data)
        damage(faulty)
        try:
            validate(faulty)
        except ValueError:
            continue
        raise ValueError(f"Accepted invalid {key}")
    revised = sensitivity(rows)
    lo, hi = revised[0]
    need(-.25 < lo < .4 and 1.4 < hi < 2.15, "independent paired resampling")
    need(revised[1][0] < 0 < revised[1][1], "geometry alone")
    return revised


if __name__ == "__main__":
    bands = verify_files()
    print("V7.5 verified for 706 pages, 60 queries, 585 reprint positions and 53 reviewed passages.")
    print("Paired bootstrap in points against the earlier method and against learned geometry", bands)
