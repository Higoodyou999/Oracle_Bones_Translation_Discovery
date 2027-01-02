"""Reconstruct paired results on the same signs. No external packages or archive access."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
import json

RESULTS = Path(__file__).resolve().parents[1] / "results"
DATA = RESULTS / "mark-windows.json"
CHART = RESULTS / "mark-windows.svg"
DIGEST = "0ee563c2e47924ccecc7713eaefbdab6bb846b9b1842c87625a7e278ca489f42"
FIRST = ["early", "compact", "expanded", "balanced", "compact_balanced"]
SECOND = ["image", "context", "two_views", "after_review"]
PANELS = {
    "available": (7955, 1540, [5752, 6491, 6566, 6228, 6187]),
    "unfamiliar": (2250, 1193, [887, 1527, 1592, 1526, 1508]),
    "rare": (294, 261, [18, 47, 63, 124, 117]),
    "both": (267, 241, [15, 46, 59, 115, 109]),
    "endings": (114, 101, [102, 107, 104, 104]),
    "pairs": (1875, 933, [1285, 1290, 1287, 1287]),
    "day": (54, 50, [44, 48, 46, 46]),
    "stem": (60, 52, [58, 59, 58, 58]),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def paired(rows, methods, before, after):
    """One row represents N groups with identical sorted correctness codes.

    Each remaining integer is a single position, with bit j set exactly when
    method j recovers the true heading. Code 0 means every method was wrong.
    """
    require(isinstance(methods, (list, tuple)) and 1 < len(methods) <= 8
            and len(set(methods)) == len(methods), "Invalid method list")
    require(before in methods and after in methods and before != after, "Choose two methods")
    require(isinstance(rows, list) and rows, "No observations")
    left, right = (1 << methods.index(arm) for arm in (before, after))
    seen, bins = set(), Counter()
    equal = [Fraction() for _ in methods]
    n = wins = losses = more = fewer = shared = neither = 0
    for row in rows:
        require(isinstance(row, list) and 1 < len(row), "Invalid length")
        count, *codes = row
        require(type(count) is int and count > 0, "Incorrect group multiplicity")
        require(all(type(k) is int and 0 <= k < (1 << len(methods)) for k in codes),
                "Invalid correctness bit")
        require(codes == sorted(codes) and tuple(codes) not in seen, "Repeated or unsorted group")
        seen.add(tuple(codes))
        diff = 0
        for k in codes:
            a, b = bool(k & left), bool(k & right)
            wins += count * (b and not a)
            losses += count * (a and not b)
            shared += count * (a and b)
            neither += count * (not a and not b)
            diff += b - a
            bins[k] += count
        for j in range(len(methods)):
            equal[j] += Fraction(count * sum(bool(k & (1 << j)) for k in codes), len(codes))
        n += count
        more += count * (diff > 0)
        fewer += count * (diff < 0)
    hits = [sum(v for k, v in bins.items() if k & (1 << j)) for j in range(len(methods))]
    require(wins + losses + shared + neither == sum(bins.values()), "Unpaired result")
    require(hits[methods.index(after)] - hits[methods.index(before)] == wins - losses,
            "Inconsistent paired difference")
    return dict(n=sum(bins.values()), groups=n, hits=hits, gained=wins, lost=losses,
                shared=shared, neither=neither, higher=more, lower=fewer,
                equal=[v / n for v in equal], hist=bins)


def validate(d):
    require(d["release"] == "V7.8" and d["first_methods"] == FIRST and d["second_methods"] == SECOND,
            "Method order changed")
    require(set(d["first"]) == set(list(PANELS)[:4]) and set(d["second"]) == set(list(PANELS)[4:]),
            "Missing or unexpected comparison")
    r = {}
    for family, arms, a, b in (("first", FIRST, "compact", "expanded"),
                               ("second", SECOND, "image", "context")):
        for name, rows in d[family].items():
            m = paired(rows, arms, a, b)
            require((m["n"], m["groups"], m["hits"]) == PANELS[name], "Invalid panel " + name)
            r[name] = m
    bins = [r[k]["hist"] for k in ("available", "unfamiliar", "rare", "both")]
    require(all(0 <= bins[3][k] <= min(bins[1][k], bins[2][k]) and
                bins[1][k] + bins[2][k] - bins[3][k] <= bins[0][k] for k in range(32)),
            "Subsets cannot overlap in that way")
    require(r["day"]["hist"] + r["stem"]["hist"] == r["endings"]["hist"]
            and all(r["pairs"]["hist"][k] >= v for k, v in r["endings"]["hist"].items()),
            "Ending controls do not partition the sample")
    require(d["study"] == dict(held=8279, available=7955, coverage=381, original=6168,
                               expanded=7265, groups=1541, new_groups=745), "Unexpected corpus counts")
    cases = d["cases"]
    require(cases["adjacent"] + cases["single"] + cases["joined"] == cases["windows"] == 1980,
            "Invalid window totals")
    require(cases["adjacent"] - r["pairs"]["n"] == 2 and cases["single"] == 94
            and cases["misleading_pieces"] == 5 and cases["days_called_stem"] == 8
            and cases["stems_called_day"] == 2, "Incomplete negative controls")
    require(d["comparison"] == dict(count=101, errors=1, absent=0, positions=8279),
            "Conservative screen changed")
    require(d["disputed"] == dict(total=9, whole=6, matched=0, confirmed=0,
                                   same_top=[1, 6], stable_top=[1, 6]),
            "Shape evidence does not authorize a translation")
    return r


def figure(results):
    """One denominator per panel. Rates and exact counts survive monochrome printing."""
    root = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": "0 0 1080 596",
                              "role": "img", "aria-labelledby": "title desc",
                              "font-family": "Arial, sans-serif"})
    ET.SubElement(root, "title", id="title").text = "Recognition of complete known signs"
    ET.SubElement(root, "desc", id="desc").text = (
        "Expanded references raise the overall first-choice count by 75 to 6,566. "
        "Count adjustment raises rare first choices by 61 to 124 but costs 338 overall."
    )
    dark, soft, muted = "#163f38", "#ebf1ed", "#44655d"

    def box(x, y, w, h, color, radius=0):
        ET.SubElement(root, "rect", x=str(x), y=str(y), width=str(w), height=str(h),
                      rx=str(radius), fill=color)

    def text(x, y, msg, size=17, fill=dark, weight=400, align="start"):
        ET.SubElement(root, "text", {"x": str(x), "y": str(y), "font-size": str(size),
                                     "font-weight": str(weight), "fill": fill,
                                     "text-anchor": align}).text = msg

    box(0, 0, 1080, 596, "#f6f8f4", 16)
    text(34, 41, "PROJECT ORACLE    /    RECOGNITION ON HELD OBJECTS", 15, muted, 700)
    text(34, 89, "The adjustment helps rare signs and costs accuracy overall", 33, dark, 700)
    text(34, 126, "First choice correct among 381 catalogue headings. Both scales run from zero to 100%.", 19, muted)
    for j, (key, name) in enumerate((("available", "All answerable signs"), ("rare", "Rare references"))):
        x, row = 32 + j * 517, results[key]
        box(x, 153, 499, 321, "#ffffff", 12)
        text(x+21, 193, name, 23, dark, 700)
        text(x+21, 220, f"{row['n']:,} positions on {row['groups']:,} object groups", 17, muted)
        for offset, (title, arm, color) in enumerate((
                ("Original examples", 1, "#688078"),
                ("Expanded examples", 2, "#157458"),
                ("Expanded and adjusted", 3, "#aa542f"))):
            y, hits = 260 + 71 * offset, row["hits"][arm]
            text(x+21, y, title, 18, dark, 600)
            text(x+475, y, f"{hits:,}   ·   {hits/row['n']:.1%}", 18, dark, 700, "end")
            box(x+21, y+12, 454, 15, soft, 6)
            box(x+21, y+12, round(454 * hits/row["n"], 3), 15, color, 6)
    text(34, 517, "The rare group had three to five original examples. It is part of the left panel.", 18, dark, 600)
    text(34, 549, "All three comparisons use the same drawing features. The larger library adds 1,097 examples.", 17, muted)
    text(34, 576, "The 324 positions without a matching heading are excluded. No disputed reading was accepted.", 17, muted)
    return ET.tostring(root, encoding="unicode") + "\n"


def verify_files(render=False):
    raw = DATA.read_bytes().replace(b"\r\n", b"\n")
    require(sha256(raw).hexdigest() == DIGEST, "Unexpected change to the published histograms")
    data = json.loads(raw)
    svg = figure(validate(data))
    if render:
        CHART.write_text(svg, encoding="utf-8", newline="\n")
    require(CHART.read_text(encoding="utf-8") == svg, "Rebuild mark-windows.svg")
    return data


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    verify_files(parser.parse_args().render)
    print("Verified eight panels, group counts, overlapping subsets, paired changes and figure.")
