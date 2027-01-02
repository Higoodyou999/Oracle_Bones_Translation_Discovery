"""Check the public open-choice results and render the figure. Standard library only."""
from fractions import Fraction
from pathlib import Path
import json
from xml.etree import ElementTree as ET

RESULTS = Path(__file__).resolve().parent.parent / "results"
DATA = RESULTS / "open-options.json"
CHART = RESULTS / "open-options.svg"
METHODS = ("previous", "visual", "combined")
EXPECTED = {
    "first":      (429, 353, [381, 388, 387]),
    "kept":       (429, 353, [102, 213, 169]),
    "removed":    (429, 353, [3, 4, 0]),
    "outside":   (2297, 738, [13, 22, 6]),
    "unfamiliar": (370, 291, [0, 5, 1]),
}


def require(ok, text):
    if not ok:
        raise ValueError(text)


def count(x):
    require(type(x) is int and x >= 0, "Expected a nonnegative integer")
    return x


def summarize(rows, a=0, b=2):
    """A row gives its multiplicity then eight joint outcome counts for one family.

    Bit values 1, 2, 4 belong to the previous rule, visual learner and combined
    learner. The active event means a hit on positive tests, an error on negatives.
    """
    require(type(a) is int and type(b) is int and a in range(3) and b in range(3)
            and a != b, "Select two distinct methods")
    require(isinstance(rows, list) and rows, "Empty group table")
    seen = set()
    bins = [0] * 8
    micro = [0] * 3
    families = [0] * 3
    macro = [Fraction()] * 3
    population = increase = decrease = 0
    for row in rows:
        require(type(row) is list and len(row) == 9, "Invalid group row")
        n, *v = map(count, row)
        require(n and sum(v) and tuple(v) not in seen, "Empty or repeated family pattern")
        seen.add(tuple(v))
        population += n
        size = sum(v)
        total = [0] * 3
        for k, m in enumerate(v):
            bins[k] += n*m
            for j in range(3):
                if k & (1 << j):
                    total[j] += m
        for j, x in enumerate(total):
            micro[j] += n*x
            families[j] += n*(x > 0)
            macro[j] += Fraction(n*x, size)
        increase += n*(total[b] > total[a])
        decrease += n*(total[b] < total[a])

    def select(s, t):
        return sum(x for k, x in enumerate(bins)
                   if bool(k & (1 << a)) == s and bool(k & (1 << b)) == t)

    return dict(positions=sum(bins), groups=population, events=micro,
                groups_with_events=families, equal_family=[float(r/population) for r in macro],
                both=select(True, True), neither=select(False, False),
                added=select(False, True), lost=select(True, False),
                higher=increase, lower=decrease, bins=bins)


def validate(d):
    require(d["release"] == "V7.8" and d["methods"] == list(METHODS), "Study version or bit order")
    require(set(d["groups"]) == set(EXPECTED), "Unexpected tests")
    reports = {}
    for k, target in EXPECTED.items():
        v = reports[k] = summarize(d["groups"][k])
        require((v["positions"], v["groups"], v["events"]) == target, "Incorrect totals for " + k)
        require(sum(v[n] for n in ("both", "neither", "added", "lost")) == target[0], "Pair accounting")
    for x, y in zip(reports["unfamiliar"]["bins"], reports["outside"]["bins"]):
        require(x <= y, "Subset exceeds parent")
    for k, expected in {"kept": (87, 20, 78, 20), "outside": (4, 11, 4, 11),
                        "first": (17, 11, 15, 11), "removed": (0, 3, 0, 3)}.items():
        require(tuple(reports[k][n] for n in ("added", "lost", "higher", "lower")) == expected,
                "Pairing or grouping changed for " + k)
    require(len(d["per_word"]) == 23, "Vocabulary size")
    for heading, row in d["per_word"].items():
        require(len(heading) == 1 and len(row) == 3, "Expected one sign and three counts")
        n, best, kept = map(count, row)
        require(kept <= best <= n, "Inconsistent per-word counts")
    require(list(map(sum, zip(*d["per_word"].values()))) == [429, 387, 169], "Word totals")
    require(d["per_word"]["焚"] == [4, 1, 0] and d["per_word"]["追"] == [0, 0, 0], "Weak support")
    expected = {
        "rare": dict(positions=47, families=43, first=27, kept=6),
        "errors": {"田": 5, "禱": 1},
        "less_selective": dict(right=252, wrong=1, removed=11, outside=34),
        "open": dict(inspected=12, ranked=8, confirmed=0, changed=0, no_match=12,
                     totals=[[9, 6, 4, 5], [4, 2, 2, 2]]),
    }
    for key, item in expected.items():
        require(json.dumps(d[key], sort_keys=True) == json.dumps(item, sort_keys=True), key)
    require(sum(d["errors"].values()) == reports["outside"]["events"][2], "Negative outcomes")
    return reports


def figure(reports):
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="1016", height="534",
                      viewBox="0 0 1016 534", role="img", attrib={"aria-labelledby": "title desc"})
    ET.SubElement(root, "title", id="title").text = "Answering when the right word is missing"
    ET.SubElement(root, "desc", id="desc").text = (
        "The combined model retained 169 of 429 correct answers. It made 6 false matches "
        "on 2,297 other positions. The previous rule retained 102 and made 13 false matches.")
    g = ET.SubElement(root, "g", attrib={"font-family": "Segoe UI,Arial,sans-serif"})

    def rect(x, y, w, h, fill, radius=6):
        ET.SubElement(g, "rect", x=str(x), y=str(y), width=str(w), height=str(h),
                      rx=str(radius), fill=fill)

    def label(x, y, s, size=16, weight=400, ink="#193c37", anchor="start"):
        ET.SubElement(g, "text", x=str(x), y=str(y), fill=ink,
                      attrib={"font-size": str(size), "font-weight": str(weight),
                              "text-anchor": anchor}).text = str(s)

    rect(0, 0, 1016, 534, "#f8f7ef", 13)
    label(32, 38, "PROJECT ORACLE    /    V7.8", 14, 700, "#995128")
    label(32, 82, "When the right word is missing", 33, 680)
    label(32, 115, "The same three methods face two different tests. Each bar starts at zero.", 18)
    rect(24, 140, 968, 267, "#ffffff", 12)
    label(42, 184, "Model", 16, 650)
    for x, k, title, subtitle, limit, ink in [
        (231, "kept", "Correct answers kept", "Out of 429 known positions", 240, "#18665d"),
        (622, "outside", "Wrong answers kept", "Out of 2,297 outside the list", 24, "#ad5227"),
    ]:
        label(x, 176, title, 20, 680)
        label(x, 200, subtitle, 15, 400, "#526e68")
        for j, v in enumerate(reports[k]["events"]):
            y = 232 + j*55
            rect(x, y, 296, 18, "#eef0eb", 3)
            rect(x, y, round(296*v/limit, 2), 18, ink, 3)
            label(x+344, y+15, v, 18, 680, ink, "end")
        label(x, 389, "0", 14)
        label(x+296, 389, limit, 14, 400, "#526e68", "end")
    for j, text in enumerate(["Previous rule", "Image features", "Images and text"]):
        label(42, 247+j*55, text, 17, 650 if j == 2 else 400)
    label(32, 449, "Compared with the previous rule, images and text recovered 87 positions and lost 20.", 19, 620)
    label(32, 482, "In the subset of 370 positions with unfamiliar labels, the combined model made one error.", 16)
    label(32, 506, "All 12 unresolved positions remained open. These are repeated internal tests.", 16)
    return ET.tostring(root, encoding="unicode") + "\n"


def verify_files(render=False):
    d = json.loads(DATA.read_text(encoding="utf-8"))
    reports = validate(d)
    svg = figure(reports)
    if render:
        CHART.write_text(svg, encoding="utf-8", newline="\n")
    require(CHART.read_text(encoding="utf-8") == svg, "Rebuild the open-options figure")
    return d


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    verify_files(parser.parse_args().render)
    print("Verified all five comparison tables, 23 headings, exclusions and chart.")
