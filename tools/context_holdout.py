"""Reconstruct paired gains on supplied boxes using anonymous, whole-object outcomes."""
from hashlib import sha256
from pathlib import Path
from random import Random
from xml.etree import ElementTree as ET
import json

RESULTS = Path(__file__).resolve().parents[1] / "results"
DATA = RESULTS / "context-holdout.json"
CHART = RESULTS / "context-holdout.svg"
DIGEST = "68ce4ef240e466838442b57475eda49f75a7aa4256c78cb8dfd055b6df51a798"
ARMS = ["images", "images_counts", "images_counts_context"]
# objects, positions, three exact first-choice counts, fixed and newly wrong
EXPECTED = {
    "difficult": (1269, 2710, 1208, 1559, 1742, 584, 50),
    "fresh": (628, 2496, 1888, 2048, 2136, 273, 25),
    "long": (157, 1008, 818, 883, 916, 102, 4),
    "main": (1540, 7955, 6846, 7193, 7274, 572, 144),
    "neighbours": (222, 270, 213, 219, 222, 14, 5),
    "other": (308, 763, 572, 602, 607, 36, 1),
    "rare": (261, 294, 154, 160, 165, 32, 21),
    "refit": (647, 2922, 2208, 2394, 2492, 310, 26),
    "shortlist": (15, 15, 3, 3, 3, 1, 1),
    "supplemental": (1625, 12392, 9280, 9936, 10194, 1148, 234),
    "thin": (239, 287, 115, 123, 117, 24, 22),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def groups(rows):
    """Expand only multiplicity. A tuple of eight cell counts stays on the same object."""
    seen = set()
    for row in rows:
        require(type(row) is list and len(row) == 9, "Eight outcomes and a multiplicity required")
        require(all(type(z) is int and z >= 0 for z in row), "Only nonnegative integer counts")
        number, *values = row
        counts = tuple(values)
        require(number > 0 and sum(counts) > 0, "Empty object")
        require(counts not in seen, "Duplicate histogram row")
        seen.add(counts)
        for _ in range(number):
            yield counts


def paired(rows, before=0, after=2):
    """Sum all first-choice recoveries. Report positions and object groups separately."""
    require(type(before) is int and type(after) is int and
            before in range(3) and after in range(3) and before != after, "Distinct methods required")
    hits = [0, 0, 0]
    n = gained = lost = improved = worsened = tied = 0
    units = []
    for counts in groups(rows):
        length = sum(counts)
        n += length
        change = 0
        for code, size in enumerate(counts):
            for j in range(3):
                hits[j] += size * ((code >> j) & 1)
            delta = ((code >> after) & 1) - ((code >> before) & 1)
            change += delta * size
            gained += size * (delta > 0)
            lost += size * (delta < 0)
        improved += change > 0
        worsened += change < 0
        tied += change == 0
        units.append((length, change))
    require(n > 0 and hits[after] - hits[before] == gained - lost, "Inconsistent paired changes")
    return dict(n=n, hits=hits, groups=len(units), units=units, gained=gained, lost=lost,
                improved=improved, worsened=worsened, tied=tied, delta=(gained - lost) / n)


def resample(result, repeats=2000, seed=79):
    """Resample entire anonymous objects with replacement, preserving each sign pair."""
    units = result["units"]
    require(len(units) > 1 and type(repeats) is int and repeats >= 100, "Too few resamples or groups")
    draw = Random(seed).choices
    ratios = []
    for _ in range(repeats):
        n = delta = 0
        for size, change in draw(units, k=len(units)):
            n += size
            delta += change
        ratios.append(delta / n)
    ratios.sort()
    return ratios[int(.025 * repeats)], ratios[int(.975 * repeats) - 1]


def validate(data):
    require(set(data) == {"study", "histograms", "columns", "known", "cautions", "h32673", "petition"},
            "Unexpected release fields")
    require(data["study"] == "V7.9" and data["columns"] == ARMS, "Method order")
    samples = data["histograms"]
    require(samples.keys() == EXPECTED.keys(), "Group histogram set")
    results = {}
    for name, expected in EXPECTED.items():
        trial = paired(samples[name])
        actual = (trial["groups"], trial["n"], *trial["hits"], trial["gained"], trial["lost"])
        require(actual == expected, "Changed outcomes for " + name)
        results[name] = trial
    require(data["known"] == [14, 11430, 0], "Control, deletion or approval count")
    require(data["cautions"] == dict(unresolved=16, image_checks=0, offered=381, restricted=20, unchanged=0),
            "Claim status")
    require(data["known"][1] == (14 + data["cautions"]["unresolved"]) * 381, "Deletion count")
    petition = data["petition"]
    require(len(petition) == 6 and all(len(g) == 2 and 1 <= g[1] <= g[0] <= 381
                                       and g[1] <= 20 for g in petition), "Rank filter")
    require([sum(row[j] == 1 for row in petition) for j in (0, 1)] == [1, 4], "Filter counts")
    rank = data["h32673"]
    require(set(rank) == set("𠬝尞告歲焚禱"), "Compared headings")
    require(all(len(v) == 7 and all(type(k) is int and 1 <= k <= 381 for k in v)
                for v in rank.values()), "Invalid rank")
    require(rank["𠬝"][0::5] == [1, 5] and rank["尞"][0::5] == [2, 2], "Separate removals")
    require(rank["歲"][2:5] == [1, 323, 217], "Image disagreement")
    return results


def figure(results):
    """One denominator per panel. Rates and exact counts survive monochrome printing."""
    root = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": "0 0 1080 596",
                              "role": "img", "aria-labelledby": "title desc",
                              "font-family": "Arial, sans-serif"})
    ET.SubElement(root, "title", id="title").text = "Images, neighbour counts and masked context"
    ET.SubElement(root, "desc", id="desc").text = (
        "The combined model adds 428 correct answers on the main test. "
        "On separate rare signs the counts recover 123 and the complete model recovers 117 of 287."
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
    text(34, 89, "Context helps overall. Counts win on a rare subset.", 34, dark, 700)
    text(34, 126, "First choices with the correct label available. Both scales run from zero to 100 percent.", 19, muted)
    for j, (key, name) in enumerate((("main", "Main test"), ("thin", "Rare signs on additional objects"))):
        x, row = 32 + j * 517, results[key]
        box(x, 153, 499, 321, "#ffffff", 12)
        text(x+21, 193, name, 23, dark, 700)
        text(x+21, 220, f"{row['n']:,} positions on {row['groups']:,} object groups", 17, muted)
        for offset, (title, color) in enumerate((("Images", "#617a84"), ("Images + counts", "#a85231"),
                                                 ("Images + counts + context", "#12674e"))):
            y, hits = 260 + 71 * offset, row["hits"][offset]
            text(x+21, y, title, 18, dark, 600)
            text(x+475, y, f"{hits:,}   ·   {hits/row['n']:.1%}", 18, dark, 700, "end")
            box(x+21, y+12, 454, 15, soft, 6)
            box(x+21, y+12, round(454 * hits/row["n"], 3), 15, color, 6)
    text(34, 515, "The combined model fixes 572 answers and loses 144 on the left. On the right it fixes 24 and loses 22.", 18, dark, 600)
    text(34, 548, "Rare labels have at most five image examples. Counts use the words immediately before and after a sign.", 17, muted)
    text(34, 577, "Both tests supply the sign box, order and neighbouring labels. No disputed sign received a new translation.", 17, muted)
    return ET.tostring(root, encoding="unicode") + "\n"


def verify_files(render=False):
    raw = DATA.read_bytes().replace(b"\r\n", b"\n")
    require(sha256(raw).hexdigest() == DIGEST, "Unexpected change to the published histograms")
    data = json.loads(raw)
    svg = figure(validate(data))
    if render:
        CHART.write_text(svg, encoding="utf-8", newline="\n")
    require(CHART.read_text(encoding="utf-8") == svg, "Rebuild context-holdout.svg")
    return data


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    verify_files(parser.parse_args().render)
    print("Verified eleven tests, paired changes, candidate comparisons and chart.")
