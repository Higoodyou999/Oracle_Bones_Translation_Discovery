"""Recompute paired losses and the cost of withholding a written form.

The public table contains anonymous aggregate count patterns. No catalogue codes,
full inscriptions, scan pixels, fitting data, or image embeddings are needed.
"""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
from random import Random
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parents[1] / "results"
DATA = HERE / "form-transfer.json"
CHART = HERE / "form-transfer.svg"
DIGEST = "737b179eaecd3af6e2d47113d4b894c3cf637261ac0a310fcc244275d460ba22"
FIELDS = ["forms", "positions"] + [
    f"{k}_{field}" for k in ("first", "five")
    for field in ("kept", "lost", "gained", "random_total", "linked")
]
ORDER = ["intact", "random", "form", "linked"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def expand(counts, draws=16, threshold=1):
    """Yield one aggregate for each subtype, preserving ties in the count patterns."""
    require(threshold in (1, 5) and type(draws) is int and draws > 0, "Invalid threshold or draw count")
    for row in counts:
        require(len(row) == len(FIELDS), "Unexpected columns")
        require(all(type(x) is int and x >= 0 for x in row), "Expected nonnegative integer counts")
        copies, n, *fields = row
        require(copies > 0 and n > 0, "Zero weight")
        results = {}
        for k, start in ((1, 0), (5, 5)):
            keep, lost, gain, total, linked = fields[start:start+5]
            require(keep + lost + gain <= n, "Disjoint outcomes exceed sample")
            require(total <= draws * n and linked <= n, "Excess reference successes")
            results[k] = dict(n=n, intact=keep + lost, random=total / draws,
                              form=keep + gain, linked=linked, lost=lost, gain=gain)
        for key in ORDER:
            require(results[1][key] <= results[5][key], "First outside first five")
        require(fields[0] <= fields[5], "Retained first outside retained five")
        for _ in range(copies):
            yield results[threshold].copy()


def summary(counts, threshold=1, draws=16):
    """Compute totals with one vote per position and rates with one vote per form."""
    rows = list(expand(counts, draws, threshold))
    require(bool(rows), "Empty comparison")
    total = {k: sum(r[k] for r in rows) for k in rows[0]}
    total["forms"] = len(rows)
    total["balanced"] = {k: math.fsum(r[k] / r["n"] for r in rows) / len(rows)
                         for k in ORDER}
    total["change"] = total["gain"] - total["lost"]
    total["extra_loss"] = total["random"] - total["form"]
    return total


def without_one(counts, against="random", draws=16):
    """Return extreme changes, in percentage points, after deleting one form at a time."""
    require(against in ("intact", "random"), "Unknown baseline")
    rows = list(expand(counts, draws))
    require(len(rows) > 1, "More than one form is required")
    n = sum(r["n"] for r in rows)
    total = sum(r["form"] - r[against] for r in rows)
    x = [100 * (total - r["form"] + r[against]) / (n - r["n"]) for r in rows]
    return min(x), max(x)


def resample(counts, repetitions=4000, seed=7803, draws=16):
    """Independent replay over anonymized subtypes, with all positions within each kept together."""
    require(type(repetitions) is int and repetitions >= 100, "Use at least 100 draws")
    rows = list(expand(counts, draws))
    require(len(rows) > 1, "Too few clusters")
    rng = Random(seed)
    values = []
    for _ in range(repetitions):
        batch = rng.choices(rows, k=len(rows))
        values.append(100 * sum(r["form"] - r["random"] for r in batch) / sum(r["n"] for r in batch))
    values.sort()
    def quantile(p):
        idx = (repetitions - 1) * p
        i = int(idx)
        return values[i] + (idx - i) * (values[i+1] - values[i])
    return quantile(0.025), quantile(0.975)


def decision(data):
    """Recalculate changes for the four-context model. A positive first-place gain is required."""
    h = data["held"]
    def diff(part, name="first"):
        return h[part]["common"][name] - h[part]["original"][name]
    c = data["challenge"]
    wrong = data["false_leaders"]
    return dict(first=diff("all"), five=diff("all", "five"), rare=diff("rare"),
                clean=diff("clean"), novel=diff("novel"),
                form=c["common"]["first"] - c["original"]["first"],
                wrong_avoided=wrong["original"] - wrong["common"])


def audit(data):
    """Check the released summary using paired outcomes, disjoint subsets and zero-as-unavailable ranks."""
    d = data
    require(d["release"] == "V7.12" and d["confirmed"] == 0 and d["updated"] is False, "Release claim")
    require(d["columns"] == FIELDS and d["domains"] == ORDER, "Schema mismatch")
    require(d["draws"] == 16 and d["replicates"] == 4000, "Trial sizes")
    require(d["rows"] >= d["eligible"] >= d["offered"] >= d["scored"], "Cohort bounds")
    require(d["overlap"] == 1212 and d["shared_positions"] == 0, "Independence disclosure")
    left = summary(d["counts"], 1, d["draws"])
    top = summary(d["counts"], 5, d["draws"])
    c = d["cohorts"]
    require(left["n"] == d["scored"] == c["all"]["n"], "Held positions")
    require(left["forms"] == c["all"]["forms"] == d["forms"], "Held forms")
    require([left[k] for k in ORDER] == c["all"]["first"], "Intact and altered counts")
    require(left["change"] == -1733 and left["extra_loss"] == 1342, "Net loss")
    require(left["lost"] == 1774 and left["gain"] == 41, "Paired changes")
    for part, a, b in (("all", "natural", "removed"), ("all", "default", "other"),
                        ("unfamiliar", "unfamiliar_natural", "unfamiliar_removed")):
        require(c[part]["n"] == c[a]["n"] + c[b]["n"], "Cohort size")
        require(all(x == y + z for x, y, z in zip(c[part]["first"], c[a]["first"], c[b]["first"])), "Partition")
    for part in ("natural", "unfamiliar_natural"):
        require(len(set(c[part]["first"])) == 1, "Nothing available to remove")
    for row in d["by_heading"].values():
        summary([[1] + row])
    for arm, pairs in d["intervals"].items():
        require(arm in ("source", "query", "truth"), "Cluster type")
        for j, key in enumerate(("intact", "random")):
            delta = (left["form"] - left[key]) / left["n"]
            require(-1 <= pairs[0][j] < delta < pairs[1][j] < 0, "Unstable withdrawal result")
    base = d["model"]["original"]
    require(base["challenge"]["first"] == left["form"] and base["challenge"]["five"] == top["form"], "Cross-study scores")
    for block in [*d["held"].values(), d["challenge"]]:
        b = block["original"]
        for a in block.values():
            require(b["n"] == a["n"] and 0 <= a["first"] <= a["five"] <= a["n"], "Context score")
            require(b["first"] + a["gain"] - a["lost"] == a["first"], "Context gains")
    for k, v in d["model"]["selected"].items():
        require(v["first"] == base[k]["first"] + v["gain"] - v["lost"], "Variant model gains")
    require(d["model"]["selected"]["challenge"]["first"] < left["form"], "Variant guard")
    require(decision(d) == d["gain"] and d["gain"]["form"] < 0, "Context guard")
    require(d["checks"]["previous"] == d["checks"]["context"], "Retained matches")
    for check in d["checks"].values():
        require(check["qualified"] == 0 and check["positions"] <= check["pairs"] <= 62, "Unsupported confirmation")
    require(d["checks"]["strict_different"]["positions"] == 5, "Five local cases")
    for rec in d["contexts"].values():
        require(len(rec["cloze"]) == 4, "Text comparison width")
        for r in rec["words"].values():
            require(len(r["joint"]) == len(r["wording"]) == 4, "Context width")
            require(all(1 <= x <= d["choices"] for x in [r["initial"], *r["joint"], *r["wording"]]), "Rank range")
            require(all(0 <= x <= d["choices"] for x in [r["removed"], r["form"], r["second"]]), "Withdrawal rank")
            require((r["form"] == 0) == (r["alternative"] is None) == (r["second"] == 0), "Unavailable rank")
    require(d["stroke"]["H30765"]["registered"] == 0 and d["stroke"]["H10765"]["stable"] == 2, "Contrasting endpoints")
    return left

def chart(data):
    """Accessible, self-contained figure. Percentages share a common 0–100 scale."""
    score = audit(data)
    navy, green, muted = "#183a36", "#096c60", "#496660"
    amber, paper, rule = "#a34823", "#fbfaf5", "#d9e3dc"
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": "0 0 1080 730",
                             "role": "img", "aria-labelledby": "title description"})
    ET.SubElement(svg, "title", id="title").text = "Recognizing a familiar word in another form"
    ET.SubElement(svg, "desc", id="description").text = (
        "Of 7,977 test positions the reader recovered 6,340 with all references, 5,949 on average "
        "with an equal number of random removals and 4,607 without the target catalogue form. "
        "Results are also shown for strike, capture, report and burn an offering."
    )

    def text(x, y, value, size=20, color=navy, weight=400, align="start", face="Arial, sans-serif"):
        attrs = {"x": str(x), "y": str(y), "fill": color, "text-anchor": align,
                 "font-family": face, "font-weight": str(weight), "font-size": str(size)}
        ET.SubElement(svg, "text", attrs).text = value

    def rect(x, y, w, h, fill, r=0):
        ET.SubElement(svg, "rect", x=str(x), y=str(y), width=str(w), height=str(h), rx=str(r), fill=fill)

    rect(0, 0, 1080, 730, paper)
    rect(0, 0, 8, 730, green)
    text(44, 46, "PROJECT ORACLE     /     V7.12     /     KNOWN SIGNS", 15, green, 700)
    text(44, 96, "What changes when a familiar form is gone", 39, navy, 500, face="Georgia, serif")
    text(44, 132, "Correct first choices on the same 7,977 positions across 2,723 linked sources", 21, muted)
    for j, (key, label, color) in enumerate([
        ("intact", "All references", green), ("random", "Random removal", "#66837c"),
        ("form", "Matching form removed", amber)
    ]):
        y, s = 184 + j * 57, score[key]
        text(44, y, label, 20, navy, 600)
        rect(306, y - 20, 475, 22, rule, 4)
        rect(306, y - 20, round(475 * s / score["n"], 3), 22, color, 4)
        text(902, y, f"{s:,.0f}", 23, color, 700, "end")
        text(1036, y, f"{s / score['n']:.2%}", 23, color, 700, "end")
    rect(44, 323, 992, 54, "#f6e9d9", 8)
    text(59, 357, f"{score['extra_loss']:,.0f} fewer correct choices than the average of 16 random removals of the same size.", 20, "#713916", 600)
    text(44, 424, "Some words depend more on a familiar form", 28, navy, 500, face="Georgia, serif")
    for x, label in [(44, "Catalogue comparison"), (453, "Full set"), (676, "Form removed"), (936, "Change")]:
        text(x, 462, label, 17, muted, 700)
    for j, (word, label) in enumerate([
        ("伐", "fá  /  strike"), ("擒", "qín  /  capture"), ("尞", "liáo  /  burn an offering"), ("告", "gào  /  report")
    ]):
        y = 500 + j * 42
        v = summary([[1] + data["by_heading"][word]])
        rect(44, y - 28, 992, 1, rule)
        text(44, y, word, 24, navy, 600, face="Microsoft YaHei, Noto Sans CJK TC, sans-serif")
        text(84, y, label)
        text(453, y, f"{v['intact']} / {v['n']}", 20, green, 600)
        text(676, y, f"{v['form']} / {v['n']}", 20, amber, 600)
        text(936, y, f"{v['change']:+d}", 20, amber, 600)
    rect(44, 647, 992, 1, rule)
    text(44, 680, "A subtype is a catalogue grouping. The spelling can have different uses in different passages.", 18, muted)
    text(44, 706, "These are internal recognition checks. No new translation is confirmed.", 18, muted)
    return ET.tostring(svg, encoding="utf-8") + b"\n"


def verify_files(render=False):
    raw = DATA.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Published counts differ from verified export")
    data = json.loads(raw)
    figure = chart(data)
    if render:
        CHART.write_bytes(figure)
    require(figure == CHART.read_bytes(), "Figure differs from data")
    return data


if __name__ == "__main__":
    results = verify_files()
    print("First choices", summary(results["counts"]))
    print("Within five", summary(results["counts"], 5))
    print("Leave one form out", without_one(results["counts"]))
    print("Resampled interval", resample(results["counts"]))
