"""V7.6 paired outcomes, clustered resampling and cross-script controls.

Run with Python 3.10 or newer from anywhere. No archive, network, or third-party
packages are used. This verifies calculations on released data, not translations.
"""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json
from math import comb
from pathlib import Path
from random import Random
from xml.etree import ElementTree

RESULTS = Path(__file__).resolve().parents[1] / "results"
INPUT = RESULTS / "V7.6.json"
CHART = RESULTS / "V7.6-comparison.svg"
DIGEST = "08cda1fe1e2a909a209c62d04c50bbc2e05417bdc33337abd02e815eed191070"
COLUMNS = "first mean density yin dated series combined plain topology contact blend".split()
PHASES = "development held additional".split()
# Number of strata, both right, old only, new only, neither.
EXPECTED = {
    "site": (174, 886, 45, 306, 257),
    "label": (174, 1351, 40, 70, 33),
    "other": (89, 816, 263, 74, 256),
    "print": (61, 343, 18, 58, 166),
    "newHeading": (61, 129, 5, 14, 73),
    "grammar": (89, 686, 33, 143, 547),
    "bronze": (89, 806, 23, 23, 557),
    "spacing": (89, 819, 10, 17, 563),
}


def load():
    return json.loads(INPUT.read_text(encoding="utf8"))


def require(ok, field):
    if not ok:
        raise ValueError(f"Invalid V7.6 evidence for {field}")


def numbers(row, width):
    return len(row) == width and all(type(x) is int and x >= 0 for x in row)


def paired(blocks):
    """Aggregate paired binary outcomes. Each block is a heading or linked object."""
    require(blocks and all(numbers(row, 4) and sum(row) for row in blocks), "paired blocks")
    both, lost, gained, missed = map(sum, zip(*blocks))
    n = both + lost + gained + missed
    return dict(n=n, old=both + lost, new=both + gained, gained=gained, lost=lost,
                delta=100 * (gained - lost) / n)


def interval(blocks, repeats=4096, seed=173):
    """Percentile bootstrap of the case-weighted change in points, preserving clusters."""
    paired(blocks)
    require(type(repeats) is int and repeats >= 2, "bootstrap size")
    rng = Random(seed)
    steps = [(g - l, a + l + g + b) for a, l, g, b in blocks]
    series = []
    for _ in range(repeats):
        sample = rng.choices(steps, k=len(steps))
        gains, total = map(sum, zip(*sample))
        series.append(100 * gains / total)
    series.sort()
    return [round(series[round((repeats - 1) * p)], 2) for p in (.025, .975)]


def two_sided(gain, loss):
    """Descriptive exact paired sign test, assuming exchangeable discordant cases."""
    require(numbers([gain, loss], 2), "discordances")
    n = gain + loss
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(gain, loss) + 1)) / (2 ** n))


def families(data, phase, before="first", after="mean"):
    """Compare rankings on the same spellings. Zero is an absent answer."""
    require(data["methods"] == COLUMNS, "method order")
    rows = data["controls"][phase]["families"]
    require(all(numbers(row, len(COLUMNS)) and max(row) <= data["fit"]["gallery"]
                and (all(row) or not any(row)) for row in rows), "bronze ranks")
    i, j = COLUMNS.index(before), COLUMNS.index(after)
    examples = [[int((row[i] == 1, row[j] == 1) == flags)
                 for flags in [(True, True), (True, False), (False, True), (False, False)]]
                for row in rows if row[i]]
    counts = paired(examples)
    counts["missing"] = len(rows) - len(examples)
    counts["p"] = two_sided(counts["gained"], counts["lost"])
    return counts


def validate(data):
    require(data["release"] == "V7.6" and data["semanticAssignments"] == 0, "release")
    d = data["intake"]
    p, q = d["pages"], d["previews"]
    require(p["new"] + p["reused"] == p["rows"] == sum(p["roles"].values()) == 796
            and p["rows"] + p["omitted"] == p["sourcePages"] == 814, "source intake")
    require(p["modelLabels"] == p["independentVotes"] == q["fullCopies"] == 0, "rights")
    require(q["pdf"] == q["reused"] + q["previews"] == 629
            and d["earlier"] + d["extra"] == d["plannedSheets"] == 1767, "previews")
    pos = data["position"]
    require(pos["positives"] == pos["restored"] == 61 and pos["errors"] == 0
            and pos["negatives"] == 122 and pos["reprints"] >= pos["reciprocal"], "alignment")
    for key, total in [("review", 192), ("wider", 582)]:
        group = pos[key]
        require(group["positions"] == total == group["fragmentAligned"] + group["noAlignment"]
                and group["inside"] + group["outside"] == group["fragmentAligned"]
                and group["placement"] + group["missed"] == group["inside"], "coverage")
        require(group["repeatVotes"] == 0 and group["strict"] <= group["sameCitation"]
                <= group["nominatedAndPlaced"] <= group["placement"], "same object")
    require(pos["review"]["strict"] == data["reader"]["strict"] == 2, "strict reference")
    fit = data["fit"]
    more = fit["extra"]
    require((fit["networks"], fit["references"], fit["gallery"]) == (12, 376, 3256)
            and more["start"] - sum(more["omitted"].values()) == more["positions"] == 894
            and more["unusedGroups"] and not more["trainingFamilies"], "training")
    require(set(data["strata"]) == set(EXPECTED), "contrasts")
    for field, blocks in data["strata"].items():
        paired(blocks)
        require((len(blocks), *map(sum, zip(*blocks))) == EXPECTED[field], field)
    require(set(data["controls"]) == set(PHASES), "partitions")
    for k, name in enumerate(PHASES):
        c = data["controls"][name]
        n, known = c["positions"], c["available"]
        require((n, known, c["objects"]) == [(1494, 1409, 1494), (1494, 1409, 1494),
                                             (894, 444, 527)][k], "answer supply")
        for view in [*c["firsts"].values(), *c["cross"].values()]:
            require(0 <= view["first"] <= view["five"] <= view["available"] <= n, "ranks")
        stages = c["stages"]
        require([row[0] for row in stages] == "standard both stable syntax bronze".split(), "gates")
        last = [known, known, n - known, n]
        for _, *counts in stages:
            require(numbers(counts, 4) and sum(counts[:2]) <= known
                    and all(x <= y for x, y in zip(counts, last)), "nested counts")
            last = counts
        require(stages[0][-1] == [14, 25, 11][k] and last[3] == [2, 1, 0][k], "removed answers")
        require(last[0] == [26, 17, 1][k] and c["accepted"] == [1, 0, 0][k]
                and not c["absent"], "coverage cost")
        moved = families(data, name)
        require([moved[j] for j in ("n", "missing", "old", "new", "lost")] ==
                [[57, 10, 8, 18, 1], [54, 13, 14, 21, 0], [16, 3, 0, 4, 0]][k], "repeats")
    held = data["controls"]["held"]["firsts"]
    for key, left, right in [("grammar", "shape", "context"), ("bronze", "context", "metal"),
                             ("spacing", "metal", "space")]:
        r = paired(data["strata"][key])
        require(r["old"] == held[left]["first"] and r["new"] == held[right]["first"]
                and r["n"] == held[right]["available"], "method totals")
    b = data["bronze"]
    require(sum(b["totals"].values()) == b["admitted"] == 127
            and b["matched"]["Yin"]["passed"] == b["voted"] == 0, "historical evidence")
    research = data["research"]
    for key, row in research["populations"].items():
        require(row[0] == pos["review" if key == "residual" else key]["positions"]
                and not row[-1] and row == sorted(row, reverse=True), "unknown positions")
    require(research["families"]["allChecks"] == research["families"]["text"] == 0
            and research["mean"]["used"] == 7 and research["contact"]["used"] == 8
            and research["shapes"]["metalPositive"] == 0, "shared exemplar")
    require(research["marks"][-1] == [19, 15, 4, 3] and research["trials"] == 35 and
            all(0 <= x <= 35 and y == (34 if key == "clean" else 0)
                for key, (x, y) in research["damage"].items()), "surface controls")
    return True


def render(data):
    """Produce an accessible static comparison. Every pair uses its own denominator."""
    rows = [
        ("site", "Exact rubbing for the drawing", "174 sign groups"),
        ("other", "Same sign on a different bone", "89 sign groups"),
        ("print", "Same spot in an early print", "61 linked objects"),
        ("grammar", "Adding Shang context", "89 sign groups"),
        ("bronze", "Adding bronze image scores", "89 sign groups"),
    ]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 692" width="1024" '
             'height="692" role="img" aria-labelledby="title description">',
             '<title id="title">Where first place changed in five paired tests</title>',
             '<desc id="description">The trace model improved exact matching but reduced recognition '
             'on other bones. Grammar recovered 110 more positions overall. Bronze scores tied.</desc>',
             '<rect width="1024" height="692" fill="#fbfaf5"/>',
             '<g font-family="Segoe UI,Arial,sans-serif" fill="#193930">']

    def label(x, y, text, size=17, color="#193930", weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
                     f'font-size="{size}" font-weight="{weight}">{text}</text>')

    label(36, 42, "PROJECT ORACLE    /    V7.6     •     HELD POSITIONS", 14, "#53635d", 600)
    label(36, 87, "Finding the same cut and reading another bone", 32, weight=650)
    label(36, 120, "Each row compares two methods on the same examples. Labels count first-place matches.", 18)
    label(36, 165, "TEST", 14, "#53635d", 600)
    label(352, 165, "EARLIER", 14, "#646e77", 600)
    label(445, 165, "LATER", 14, "#006b5c", 600)
    label(828, 165, "FIRST / TESTED", 14, "#53635d", 600, "end")
    label(986, 165, "CHANGE", 14, "#53635d", 600, "end")
    for j, (key, desc, note) in enumerate(rows):
        stats = paired(data["strata"][key])
        y = j * 84 + 179
        parts.append(f'<path d="M36 {y}h950" stroke="#cbd4cf"/>')
        label(36, y + 34, desc, 19, weight=600)
        label(36, y + 59, note, 15, "#53635d")
        for i, (key2, shade) in enumerate([("old", "#69767e"), ("new", "#007466")]):
            v, n = stats[key2], stats["n"]
            ty = y + 22 + i * 26
            parts.append(f'<rect x="352" y="{ty}" width="330" height="13" rx="3" fill="#e7e9e3"/>')
            parts.append(f'<rect x="352" y="{ty}" width="{330*v/n:.2f}" height="13" rx="3" fill="{shade}"/>')
            label(828, ty + 12, f"{v:,} / {n:,}", 16, shade, 600, "end")
        delta = stats["delta"]
        color = "#a5361d" if delta < 0 else "#006559" if delta > 0 else "#53635d"
        label(986, y + 49, f"{delta:+.1f} pp" if delta else "0.0 pp", 22, color, 600, "end")
    parts.append('<path d="M36 599h950" stroke="#cbd4cf"/>')
    label(36, 631, "Bars run from 0 to 100%. Changes are in percentage points (pp).", 16)
    label(36, 658, "The first three rows test the trace model. The last two add evidence in sequence. No new reading passed.", 16)
    return "\n".join([*parts, "</g>", "</svg>", ""])


def verify_files():
    data = load()
    require(sha256(INPUT.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == DIGEST, "snapshot")
    validate(data)
    drawing = render(data)
    require(CHART.read_text(encoding="utf8") == drawing, "chart")
    ElementTree.fromstring(drawing)
    require(two_sided(0, 0) == 1 and two_sided(7, 0) == 0.015625, "exact tail")
    require(interval([[3, 0, 0, 3]], repeats=2) == [0.0, 0.0], "no change")
    for case, change in [
        ("zero length", lambda d: d["strata"]["site"].clear()),
        ("invalid block", lambda d: d["strata"]["print"][0].append(0)),
        ("denominator", lambda d: d["strata"]["other"][3].__setitem__(1, -1)),
        ("reprint", lambda d: d["position"]["review"].update(repeatVotes=1)),
        ("answer", lambda d: d["controls"]["held"]["families"][-1].__setitem__(0, 0)),
        ("methods", lambda d: d["methods"].reverse()),
        ("unsupported", lambda d: d["controls"]["additional"]["stages"][-1].__setitem__(-1, 1)),
        ("chronology", lambda d: d["bronze"]["matched"]["Yin"].update(passed=1)),
        ("damage", lambda d: d["research"]["damage"].update(leftOnly=[35, 1])),
        ("unknown", lambda d: d["research"]["populations"]["wider"].__setitem__(-1, 1)),
        ("interpretation", lambda d: d.update(semanticAssignments=1)),
    ]:
        faulty = deepcopy(data)
        change(faulty)
        try:
            validate(faulty)
        except ValueError:
            continue
        raise ValueError(f"Failed to detect change in {case}")
    bands = {k: interval(rows) for k, rows in data["strata"].items()}
    require(bands["site"][0] > 0 > bands["other"][1] and bands["grammar"][0] > 0
            and bands["bronze"][0] <= 0 <= bands["bronze"][1], "paired uncertainty")
    return bands


if __name__ == "__main__":
    intervals = verify_files()
    print("V7.6 paired controls, evidence tables and chart verified.")
    print("Bootstrap sensitivity in percentage points", intervals)
    print("No proposal passed the lexical checks.")
