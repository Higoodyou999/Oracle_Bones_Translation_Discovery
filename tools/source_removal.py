"""Reconstruct the V7.11 rank tests and aggregate comparisons without any private images."""
from hashlib import sha256
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

RESULTS = Path(__file__).resolve().parents[1] / "results"
DATA = RESULTS / "source-removal.json"
CHART = RESULTS / "source-removal.svg"
DIGEST = "49de915b3c0ce8bfba7e807e99de3f3b6ff2decd6659022ec76d84987fbf74cb"
COLUMNS = ["combined", "trim", "wide", "after", "grammar",
           "drawing", "drawing_trim", "drawing_wide", "rubbing", "rubbing_trim",
           "rubbing_wide", "paired", "paired_trim", "paired_wide"]


def require(test, message):
    if not test:
        raise ValueError(message)


def integer(x):
    return type(x) is int and x >= 0


def fraction(n, d):
    require(0 <= n <= d and d > 0, "Invalid denominator")
    return 100 * n / d


def paired(bins):
    """Summarize correlated changes without counting either face of a sign twice."""
    n = gains = losses = both = groups = 0
    for count, up, down, right, times in bins:
        require(all(map(integer, (count, up, down, right, times))) and
                count and times and up + down + right <= count, "Invalid cluster bin")
        n += count * times
        gains += up * times
        losses += down * times
        both += right * times
        groups += times
    require(groups > 1, "Need two or more groups")
    delta = (gains - losses) / n
    residual = sum(times * (up - down - delta * count) ** 2
                   for count, up, down, _, times in bins)
    # Linearized ratio variance for independent clusters, finite cluster correction.
    se = 100 * math.sqrt(groups * residual / (groups - 1)) / n
    return dict(positions=n, groups=groups, gains=gains, losses=losses,
                earlier=both + losses, later=both + gains, points=100 * delta, se=se)


def check_ranks(row):
    """A zero is absence of a score. Only grammar and deletion permit it here."""
    require(len(row) == len(COLUMNS), "Expected fourteen ranks")
    for i, value in enumerate(row):
        require(integer(value) and value <= 467 and (value or i in (3, 4)), "Invalid rank")
    base, trim, wide, left, grammar = row[:5]
    survives = base <= 5 and 1 <= left <= 5
    stable = survives and max(trim, wide) <= 5
    text = 1 <= grammar <= 10
    images = max(row[5:]) <= 20
    return dict(top=base <= 5, source=survives, stable=stable, text=text, images=images,
                local=stable and text and images, strict=text and images and base == trim == wide == left == 1)


def sites(data, group, word):
    keys = [v[0] for v in data["headings_tested"]]
    require(word in keys, "Word is outside the comparison")
    k = keys.index(word)
    output = []
    for item in data["comparisons"][group]["sites"]:
        ranks = item["ranks"][k]
        output.append(dict(plate=item["plate"], source_plate=item["nearest"][k],
                           **dict(zip(COLUMNS, ranks)), **check_ranks(ranks)))
    return output


def shortlist(data, group=0):
    """Recompute the 24-word order from ranks against the complete gallery."""
    summaries = []
    for key, display, pinyin, gloss in data["headings_tested"]:
        rows = sites(data, group, key)
        counts = {name: sum(r[name] for r in rows)
                  for name in ("top", "source", "stable", "text", "images", "local")}
        ranks = [r["combined"] for r in rows]
        summaries.append(dict(word=key, modern=display, pinyin=pinyin, gloss=gloss, n=len(rows),
                              worst=max(ranks), product=math.prod(ranks), **counts))
    # The underlying 467 labels are in the project's catalogue order.
    # All remaining ties in these two lists are checked against the stored order.
    return sorted(summaries, key=lambda x: (-x["local"], -x["stable"], -x["source"],
                                            -x["top"], x["worst"], x["product"], x["word"]))


def validate(data):
    require(data["release"] == "V7.11" and data["confirmed"] == 0, "Decision changed")
    require(data["headings"] == [381, 467] and data["columns"] == COLUMNS, "Scoring scheme")
    require(data["library"] == {"views": 2, "references": 7745, "sources": 2800,
                                 "can_remove": 418, "trials": 467 * 24260}, "Object counts")
    c = data["comparison"]
    for k, group in c.items():
        for label in ("old", "new"):
            offered, first, five, ten, twenty = group[label]
            require(0 <= first <= five <= ten <= twenty <= offered <= group["n"], "Ranks " + k)
        for name, i in (("first", 1), ("ten", 3)):
            up, down = group[name]
            require(integer(up) and integer(down) and up - down == group["new"][i] - group["old"][i]
                    and down <= group["old"][i] and group["old"][i] + up <= group["n"], "Paired " + k)
    for name in ("n", "first", "ten", "new", "old"):
        parts = [c[k][name] for k in ("earlier", "addition", "missing")]
        combined = sum(parts) if name == "n" else list(map(sum, zip(*parts)))
        require(c["all"][name] == combined, "Coverage partition " + name)
    require(c["addition"]["first"] == [161, 0] and c["earlier"]["first"] == [0, 37], "Coverage trades")
    require(c["unseen_added"]["first"] == [75, 0] and c["rare"]["first"] == [0, 2], "Small samples")
    require(set(data["histograms"]) == {"source", "word"}, "Independent resampling axes")
    for label, b in data["histograms"].items():
        q = paired(b["counts"])
        block = b["bootstrap"]
        lo, hi = block["bounds"]
        require(q["groups"] == block["clusters"] == {"source": 2970, "word": 813}[label], "Cluster count")
        require(q["positions"] == block["n"] == c["all"]["n"] == 22476, "Known positions")
        require([q["earlier"], q["later"]] == [18022, 18146] and
                [q["gains"], q["losses"]] == c["all"]["first"], "Reconstructed changes")
        require(lo < q["points"] < hi and abs(q["points"] - block["points"]) < 1e-10, "Paired change")
    for k in ("all", "rare"):
        guard = data["guard"]
        real, hidden = guard["normal"][k], guard["hidden"][k]
        for block in [*real.values(), hidden]:
            require(block["n"] == c[k]["n"], "Filter denominator")
            require(0 <= block["only"] == block["sole_correct"] + block["sole_incorrect"]
                    <= block["any"] <= block["n"], "Subset accounting")
            require(block["pairs"] >= block["any"] >= block["correct"] >= block["sole_correct"],
                    "Multiplicity")
        require(real["strict"]["any"] == real["strict"]["only"] <= real["checked"]["any"]
                <= real["source"]["any"], "Nested selection")
        require(real["source"]["correct"] <= c[k]["new"][2], "Retained top-five ranks")
        require(hidden["any"] == hidden["sole_incorrect"] and not hidden["correct"], "Hidden truth")
    require(data["guard"]["hidden"]["all"]["any"] == 753, "Wrong words")
    require(data["guard"]["groups"] == dict(n=259, right=254, retained=22, correct=22,
                                             primary_hidden=1, listed_hidden=0), "Group challenge")
    screen = data["screen"]
    require(screen["sources"] == 726 < screen["plates"] == 738 < screen["matched"] == 797
            < screen["positions"] == 1914, "Source identity")
    require(screen["metadata"]["included"] == 0 and screen["metadata"]["positions"] == 96,
            "Existing entries must be excluded")
    require(screen["sites"]["checked"] == dict(n=58, distinct=58, options=62) and
            screen["sites"]["strict"]["n"] == 30 and screen["eligible"] == 12
            and screen["groups"]["checked"] == screen["groups"]["strict"] == 0, "Insufficient support")
    require(len({r[0] for r in data["headings_tested"]}) == len(data["headings_tested"]) == 24,
            "Candidate list")
    require(len(data["comparisons"]) == 2, "Expected two groups")
    for g, expected in enumerate([["H30940", "H32645", "H32673"], ["H4493", "H8032"]]):
        group = data["comparisons"][g]
        require([r["plate"] for r in group["sites"]] == expected, "Plate roster")
        for r in group["sites"]:
            require(len(r["ranks"]) == len(r["nearest"]) == 24, "Incomplete table")
            require(r["plate"] not in r["nearest"], "Self reference")
            for j in (0, 1, 2):
                require(len(set(a[j] for a in r["ranks"])) == 24, "Tied original rank")
        computed = shortlist(data, g)
        require([r["word"] for r in computed] == group["order"], "Rank mismatch")
        require(all(r["local"] == 0 for r in computed), "Local agreement changed")
    return data


def chart(data):
    """Generate a readable table of the three crop results, removal and grammar."""
    validate(data)
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="1140", height="784",
                     viewBox="0 0 1140 784", role="img", **{"aria-labelledby":"title caption"})
    ET.SubElement(svg, "title", id="title").text = "The apparent match for prayer depends on what the model sees"
    ET.SubElement(svg, "desc", id="caption").text = (
        "The proposed word for prayer ranks in the first five on three plates. A wider crop leaves "
        "only H30940 in the first five. It misses the grammar criterion on all three. The libation "
        "reading on H4493 falls from 14 to 109. A different rite is third on H8032 but 207th on H4493.")
    green, ink, muted, orange = "#0a6455", "#163b35", "#4b625d", "#8b4218"

    def rect(x, y, w, h, color, r=0):
        ET.SubElement(svg, "rect", x=str(x), y=str(y), width=str(w), height=str(h), rx=str(r), fill=color)

    def text(x, y, value, size, color=ink, align="start", weight=400):
        attrs = {"font-size":str(size), "font-weight":str(weight), "text-anchor":align,
                 "font-family":"Arial, 'Microsoft JhengHei', 'Noto Sans CJK TC', sans-serif"}
        ET.SubElement(svg, "text", x=str(x), y=str(y), fill=color, **attrs).text = str(value)

    rect(0, 0, 1140, 784, "#f9f8f2", 12)
    rect(40, 32, 31, 5, "#ac5924")
    text(85, 40, "PROJECT ORACLE    /    V7.11    /    WORD COMPARISONS", 14, orange, weight=700)
    text(40, 91, "Three apparent matches for prayer become one", 36, weight=700)
    text(40, 130, "Change the crop, remove one source or use the surrounding words alone. Lower ranks are better.", 20)
    rect(40, 156, 22, 22, green, 4)
    text(73, 173, "Within the cutoff", 17)
    rect(244, 156, 22, 22, "#e6ebe4", 4)
    text(277, 173, "Outside the cutoff", 17)
    text(1094, 173, "Same two views of each position", 17, muted, "end")
    text(40, 232, "Word under test", 17, weight=700)
    text(262, 232, "Plate", 17, weight=700)
    columns = ("combined", "trim", "wide", "after", "grammar")
    for j, heading in enumerate(("Original", "Trim 4%", "Widen 6%", "Source out", "Grammar")):
        x = 444 + j * 144
        text(x, 219, heading, 18, align="middle", weight=700)
        text(x, 242, "Top 10" if j == 4 else "Top 5", 15, muted, "middle")
    y = 264
    for g, key, label in [(0, "禱", "禱  dǎo"), (1, "祼", "祼  guàn"), (1, "歲", "歲  suì")]:
        rows = sites(data, g, key)
        for i, row in enumerate(rows):
            if i == 0:
                text(40, y + 23, label, 23, weight=700)
                text(40, y + 48, {"禱":"pray or petition", "祼":"pour a libation",
                                  "歲":"a sacrificial rite"}[key], 17, muted)
            text(262, y + 32, row["plate"], 20, weight=600)
            for j, col in enumerate(columns):
                value = row[col]
                inside = 0 < value <= (10 if j == 4 else 5)
                x = 444 + j * 144
                rect(x - 66, y, 132, 48, green if inside else "#e6ebe4", 5)
                text(x, y + 33, value or "–", 23, "#fff" if inside else ink, "middle", 700)
            y += 55
        y += 12
    rect(40, 687, 1056, 1, "#c7d3c9")
    text(40, 720, "Each word loses its own closest visual source. The trained language model stays fixed.", 18, weight=700)
    text(40, 751, "Drawing and rubbing checks also apply. None of these readings passes the complete test.", 18, muted)
    return ET.tostring(svg, encoding="utf-8") + b"\n"


def verify_files(render=False):
    raw = DATA.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Published data differ from verified export")
    data = json.loads(raw)
    image = chart(data)
    if render:
        CHART.write_bytes(image)
    require(CHART.read_bytes() == image, "Chart differs from data")
    return data


if __name__ == "__main__":
    report = verify_files()
    print("Paired changes", paired(report["histograms"]["source"]["counts"]))
    for number, group in enumerate(report["comparisons"]):
        print(group["name"], shortlist(report, number)[0])
