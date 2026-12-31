"""Recompute V7.7 aggregate comparisons and demonstrate the coverage rule.

Standard library only. Run python tools/shared_sources.py from any folder.
--render recreates the public SVG. --resample independently checks the
published cluster intervals from the anonymous frequency tables. The fixed
gallery is never redrawn. No private text, model weights or images are needed.
"""
from __future__ import annotations

import argparse
from html import escape
import json
import math
from pathlib import Path
import random
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
CHART = RESULTS / "V7.7-comparison.svg"
SET_NAMES = {
    "held": "Initial test",
    "supplement": "Additional groups",
    "hard": "Difficult passages",
    "short": "Limited context",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def choose(local, evidence, allowed=None):
    """Return the local and protected first indices. Never infer acceptance.

    evidence[j] is the centered reference score or None when the heading is
    unavailable. Set allowed[j] to False for every removed family member.
    Recompute any indirect signals before calling this routine after removal.
    Each label appears once. The function does not take a correct answer.
    """
    size = len(local)
    flags = [True] * size if allowed is None else list(allowed)
    require(size == len(evidence) == len(flags) and size > 0, "Dimensions")
    require(all(isinstance(x, bool) for x in flags), "Non-boolean mask")
    require(all(math.isfinite(x) for x in local), "Invalid local score")
    require(all(x is None or math.isfinite(x) for x in evidence), "Invalid evidence")
    order = sorted((i for i in range(size) if flags[i]), key=lambda i: -local[i])
    require(order, "No candidates left")
    first = order[0]
    if (len(order) < 2 or evidence[first] is None
            or local[first] - local[order[1]] <= 1e-6):
        return first, first
    available = [i for i in order if evidence[i] is not None]
    if len(available) < 2:
        return first, first
    revised = sorted(((local[i] + 0.24 * evidence[i], i) for i in available), reverse=True)
    if revised[0][0] - revised[1][0] <= 1e-6:
        return first, first
    return first, revised[0][1]


def counts(hist):
    """Each row counts clusters that share a paired outcome pattern."""
    total = [0] * 4
    require(hist and hist == sorted(hist), "Empty or unordered histogram")
    patterns = set()
    for row in hist:
        require(len(row) == 5 and all(type(v) is int and v >= 0 for v in row), "Bad row")
        *pattern, repeats = row
        require(sum(pattern) and repeats and tuple(pattern) not in patterns, "Bad pattern")
        patterns.add(tuple(pattern))
        for j, v in enumerate(pattern):
            total[j] += v * repeats
    gain, loss, both, neither = total
    return dict(n=sum(total), first=loss + both, second=gain + both,
                gain=gain, loss=loss, both=both, neither=neither)


def delta(q):
    return (q["second"] - q["first"]) / q["n"]


def resample(hist, draws=10000, seed=777702):
    """Query-weighted percentile limits with replacement across whole clusters.

    Cluster names and their ordering are suppressed. We use a different RNG
    and sorted patterns, so endpoints have small Monte Carlo differences.
    """
    counts(hist)
    require(draws >= 100, "Insufficient draws")
    clusters = [(a - b, a + b + c + d) for a, b, c, d, f in hist for _ in range(f)]
    rng = random.Random(seed)
    sample = []
    for _ in range(draws):
        top, bottom = 0, 0
        for change, size in rng.choices(clusters, k=len(clusters)):
            top += change
            bottom += size
        sample.append(top / bottom)
    sample.sort()

    def percentile(frac):
        v = frac * (len(sample) - 1)
        j = math.floor(v)
        return sample[j] + (v - j) * (sample[j + 1] - sample[j])
    return [percentile(.025), percentile(.975)]


def check_hist(q):
    for key, limit in (("byHeading", "headingCI"), ("byGroup", "groupCI")):
        t = counts(q[key])
        require(all(q[k] == t[k] for k in ("n", "first", "second", "gain", "loss")), key)
        lo, hi = q[limit]
        require(-1 <= lo <= hi <= 1, limit)
    require(math.isclose(delta(q), (q["gain"] - q["loss"]) / q["n"]), "Net change")


def load():
    return tuple(json.loads((RESULTS / f"V7.7{suffix}.json").read_text("utf-8"))
                 for suffix in ("", "-pairs"))


def check_numbers(m, p):
    require(m["version"] == p["version"] == "V7.7", "Edition")
    require(not m["confirmed"] and m["useDecision"] == "original", "Deployment")
    a = m["sharedSources"]
    require(a["identified"] + a["unnamed"] == 140053, "HUST indexing")
    require(a["retained"] == 57277 and a["headings"] == 1761, "Screened comparisons")
    require(a["detection"]["equivalentBytes"] == a["detection"]["overlaps"] == 853, "Overlap")
    require(sum(r["counters"]["new"] for r in a["inspected"]) == 21, "New scans")
    require(len(p["training"]) == m["extraFits"] == 6, "Source training")
    require({v["headings"] for v in p["training"]} == {71}, "Headings used")
    require(sum(r["encoder"] == "joint" and r["weight"] == .24 and r["first"] == 1076
                for r in p["development"]) == 1, "Development selection")
    runs = p["imageTests"]
    require(runs["regular0"]["individual"] == m["benchmark"]["individual"], "Image sample")
    for v in runs.values():
        t = v["individual"]
        require(t["one"] <= t["five"] <= t["ten"] <= t["images"], "Image retrieval ranks")
        require(round(t["one"] / (t["images"] + v["missing"]), 7) == v["endToEnd"], "Image coverage")
    require(runs["editions"]["missing"] == 7998, "Cross-edition unrepresented set")
    for key in ("held", "supplement"):
        baseline = m["combined"][key]["original"]
        for name in ("joint", "fit", "reference"):
            outcome = p["counts"][key][name]
            check_hist(outcome)
            require(outcome["first"] == baseline["first"], "Local baseline")
            require(outcome["n"] == baseline["available"], "Available answers")
            if name != "fit":
                require(outcome["second"] == m["combined"][key][name]["first"], name)
            present, missing = (outcome["presence"][t] for t in ("covered", "missing"))
            require([x + y for x, y in zip(present, missing)] ==
                    [outcome[k] for k in ("n", "first", "second")], "Availability strata")
    for side in ("forward", "reverse"):
        d = m["contrast"][side]
        require(len(d["deltas"]) == 6 and d["different"] == 1681, "Paired fits")
        for kind, name in (("exact", "same"), ("other", "other")):
            q = p["counts"]["paired"][side][kind]
            check_hist(q)
            require(q["n"] == d["different"] - d["single"], "Singleton accounting")
            require(d["scores"]["word"][name]["first"] == q["first"], "Word control")
            require(d["scores"]["cut"][name]["first"] == q["second"], "Cut control")
            actual = counts(q["byHeading"])
            expected = d["changes"][kind]
            require(all(actual[k] == expected[k] for k in ("both", "gain", "loss", "neither")),
                    "Paired contingency")
            require(round(delta(q), 7) == expected["difference"], "Cut difference")
            require(expected["byLabel"] == q["headingCI"] and expected["byObject"] == q["groupCI"],
                    "Resampling limits")
    require(all(x > 0 > y for x, y in m["contrast"]["forward"]["deltas"]), "Direction")
    require(m["lowerBox"]["n"] == 9 and m["lowerBox"]["both"] == 3, "Boundary checks")
    require(m["omissions"]["open"]["normal"]["after"]["cases"] == 2, "Open matches")
    policy = p["policy"]
    require(policy["weight"] == 0.24 and not policy["translations"] and
            not policy["approvals"] and not policy["modelChange"], "Policy")
    panels = policy["results"]
    require(sum(v["objects"] for v in panels.values()) == policy["groups"] == 3972, "Groups")
    for key in SET_NAMES:
        d = panels[key]
        require(d["queries"] == d["available"] + d["missing"], "Local reference coverage")
        require(d["unsupportedMoves"] == d["removal"]["votes"] == 0, "Unsupported move")
        for which in ("protected", "additive"):
            q = d["comparisons"][which]
            check_hist(q)
            require(q["n"] == d["available"], "Scored count")
            require(sum(v[-1] for v in q["byGroup"]) == d["eligibleGroups"], "Group count")
            require([u + v for u, v in zip(q["covered"], q["outside"])] ==
                    [q[k] for k in ("n", "first", "second")], "Coverage partitions")
        q = d["comparisons"]["protected"]
        require(q["outside"][1] == q["outside"][2], "Coverage preservation")
        require(q["first"] == d["comparisons"]["additive"]["first"], "Paired baseline")
    hard = panels["hard"]["comparisons"]["protected"]
    passed = all(delta(v["comparisons"]["protected"]) >= 0 for v in panels.values())
    passed = passed and min(hard["headingCI"][0], hard["groupCI"][0]) > 0
    require(passed == policy["prioritize"] is False, "Adoption rule")


def chart(m, p):
    """An accessible two-panel chart. Dots and ranges use percentage points."""
    ink, green, rust, sub = "#142f30", "#096957", "#a13b1d", "#46635d"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 819" role="img" aria-labelledby="title desc">',
        '<title id="title">V7.7. Comparing source drawings and identifying the same word.</title>',
        '<desc id="desc">Protecting missing headings produced small gains. Three of four heading '
        'intervals cross zero. A separate training objective improved exact matching and reduced '
        'transfer in the drawing-to-rubbing direction. All examples are known signs.</desc>',
        '<rect width="1100" height="819" rx="20" fill="#fafbf8"/>',
        '<g font-family="Arial, Helvetica, sans-serif" font-variant-numeric="tabular-nums">',
    ]

    def txt(x, y, label, size=18, fill=ink, weight=400, align="start"):
        svg.append(f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{align}">{escape(str(label))}</text>')

    def line(x1, y1, x2, y2, color="#cedbd3", width=1):
        svg.append(f'<line x1="{x1:.2f}" y1="{y1}" x2="{x2:.2f}" y2="{y2}" '
                   f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def point(x, y, color):
        svg.append(f'<circle cx="{x:.2f}" cy="{y}" r="7" fill="{color}" stroke="white" stroke-width="2"/>')

    txt(39, 43, "PROJECT ORACLE    /    V7.7", 16, green, 700)
    txt(1058, 43, "KNOWN-SIGN TESTS", 16, green, 700, "end")
    txt(39, 90, "A missing reference can change the answer", 34, ink, 700)
    txt(39, 126, "Keep the local leader if the added collection does not contain it. Compare other leaders within that collection.", 18, sub)
    line(40, 150, 1058, 150)
    txt(40, 181, "SAMPLE", 15, sub, 700)
    txt(255, 181, "CORRECT / SCORED", 15, sub, 700)
    txt(505, 181, "CHANGE IN FIRST CHOICES  ·  PERCENTAGE POINTS", 15, sub, 700)
    x = lambda pts: 515 + (pts + 1) * 109
    for val in (-1, 0, 1, 2, 3):
        line(x(val), 203, x(val), 406, "#7d9992" if not val else "#dbe4dc", 2 if not val else 1)
        txt(x(val), 432, "0" if not val else f"{val:+d}", 16, sub, 400, "middle")
    for i, (k, heading) in enumerate(SET_NAMES.items()):
        r = p["policy"]["results"][k]["comparisons"]["protected"]
        v = delta(r) * 100
        lo, hi = (100 * z for z in r["headingCI"])
        y = 227 + 53 * i
        txt(40, y+6, heading, 19, ink, 600)
        txt(255, y+6, f'{r["first"]:,} → {r["second"]:,} / {r["n"]:,}', 18)
        color = green if lo > 0 else sub
        line(x(lo), y, x(hi), y, color, 3)
        for end in (lo, hi):
            line(x(end), y-5, x(end), y+5, color, 2)
        point(x(v), y, color)
        txt(1054, y+6, f"{v:+.2f}", 19, color, 700, "end")
    txt(39, 465, "Lines show 95% intervals from resampling headings. The difficult set crosses zero and misses the adoption rule.", 18, sub)
    line(40, 493, 1058, 493)
    txt(39, 538, "Training for an exact match has a cost", 29, ink, 700)
    txt(39, 570, "Separate test on the same 1,599 drawings with a counterpart elsewhere. The target gallery contains rubbings.", 18, sub)
    for j, (key, label) in enumerate([("exact", "Same carving"), ("other", "Sign on another bone")]):
        record = p["counts"]["paired"]["forward"][key]
        y = 623 + 67 * j
        color = green if delta(record) > 0 else rust
        start = 622
        end = start + 1450 * delta(record)
        txt(40, y+5, label, 19, ink, 600)
        txt(295, y+5, f'{record["first"]:,} → {record["second"]:,}', 18)
        line(473, y, 936, y, "#e4ebe4", 10)
        line(start, y, end, y, color, 10)
        point(end, y, color)
        txt(1054, y+6, f"{100 * delta(record):+.2f}", 19, color, 700, "end")
    line(622, 598, 622, 711, "#68867a", 2)
    for t in (-10, 0, 10, 20):
        txt(622 + t * 14.5, 735, f"{t:+d}" if t else "0", 16, sub, 400, "middle")
    txt(39, 782, "Bottom panel uses percentage points for exact-target training minus word-target training. No reading was accepted.", 18, sub)
    svg.extend(["</g>", "</svg>"])
    return "\n".join(svg) + "\n"


def verify_files(render=False):
    m, p = load()
    check_numbers(m, p)
    figure = chart(m, p).encode("utf-8")
    ElementTree.fromstring(figure)
    if render:
        CHART.write_bytes(figure)
    require(CHART.read_bytes() == figure, "Chart differs. Rebuild with --render.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--resample", action="store_true")
    args = ap.parse_args()
    verify_files(args.render)
    m, p = load()
    for k in SET_NAMES:
        r = p["policy"]["results"][k]["comparisons"]["protected"]
        print(f'{k:12} {r["first"]:4} to {r["second"]:4} of {r["n"]:4}  {100*delta(r):+.2f} pp')
        if args.resample:
            ci = resample(r["byHeading"])
            print("  Heading resample", [round(100 * x, 2) for x in ci], "pp")
    print("V7.7 checks passed. Source-based reranking stays experimental.")


if __name__ == "__main__":
    main()
