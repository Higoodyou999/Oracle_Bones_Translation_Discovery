"""Recompute paired sign recovery and the cost of false leads, with the standard library."""
from collections import Counter
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIELDS = ("sample", "settings", "menu", "rarity", "labels")
BINS = ("none", "frequency", "balanced", "both_new", "earlier", "earlier_frequency", "earlier_balanced", "all_three")
BITS = {"earlier": 4, "balanced": 2, "frequency": 1}
SIZES = (1, 2, 3, 4, 7, 8)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def decode(raw):
    """Expand each repeated outcome vector into one vector per anonymous known sign."""
    stream = csv.DictReader(io.StringIO(raw.decode("ascii")))
    require(tuple(stream.fieldnames or []) == FIELDS + BINS, "Unexpected columns")
    values = {}
    groups = set()
    for r in stream:
        require(None not in r and None not in r.values(), "Incomplete row")
        tag = (r["sample"], int(r["settings"]), int(r["menu"]), r["rarity"])
        copies = int(r["labels"])
        bins = tuple(int(r[k]) for k in BINS)
        require(tag[0] in ("main", "separate") and tag[1] in SIZES, "Unknown evaluation set")
        require(tag[2] in (60, 445) and tag[3] in ("common", "rare"), "Unknown menu or stratum")
        require(0 < copies <= tag[2] and min(bins) >= 0 and sum(bins) > 0, "Invalid counts")
        require((tag, bins) not in groups, "Repeated aggregate row")
        groups.add((tag, bins))
        values.setdefault(tag, []).extend([bins] * copies)
        require(len(values[tag]) <= tag[2], "More labels than choices")
    return values


def load():
    info = json.loads((RESULTS / "across-bones.json").read_bytes())
    data = (RESULTS / "across-bones.csv").read_bytes().replace(b"\r\n", b"\n")
    require(hashlib.sha256(data).hexdigest() == info["fixedDigest"], "Counts changed")
    return info, decode(data)


def cohort(data, sample="main", settings=8, menu=445, rarity="rare"):
    require(sample in ("main", "separate") and settings in SIZES, "Check sample and number of settings")
    require(menu in (60, 445) and rarity in ("all", "rare", "common"), "Check menu and rarity")
    choices = ("common", "rare") if rarity == "all" else (rarity,)
    return [a for r in choices for a in data.get((sample, settings, menu, r), ())]


def compare(rows, base="earlier", new="balanced"):
    """Paired differences on identical trials, and a sensitivity range over exclusions."""
    require(base in BITS and new in BITS and base != new, "Select two distinct methods")
    first, second = BITS[base], BITS[new]
    n = stable = gain = loss = both_wrong = 0
    effects = []
    for row in rows:
        require(len(row) == 8 and min(row) >= 0 and sum(row) > 0, "Invalid label group")
        cases = sum(row)
        g = sum(v for mask, v in enumerate(row) if mask & second and not mask & first)
        l = sum(v for mask, v in enumerate(row) if mask & first and not mask & second)
        b = sum(v for mask, v in enumerate(row) if mask & first and mask & second)
        n += cases
        stable += b
        gain += g
        loss += l
        both_wrong += cases - g - l - b
        effects.append((cases, g - l))
    remaining = [(gain - loss - delta) / (n - count) for count, delta in effects if n > count]
    direction = Counter("gained" if delta > 0 else "lost" if delta < 0 else "same" for _, delta in effects)
    return dict(trials=n, labels=len(rows), earlier=stable + loss, later=stable + gain, both=stable,
                gained=gain, lost=loss, neither=both_wrong, directions=dict(direction),
                net=(gain - loss) / n if n else None,
                macro=sum(delta / count for count, delta in effects) / len(rows) if rows else None,
                leaveOne=[min(remaining), max(remaining)] if remaining else None)


def verify(info, data):
    require(info["modelOrder"] == list(BITS) and info["outcomes"] == list(BINS), "Column order")
    require(info["rareTrainingRange"] == [3, 16], "Rare group")
    require(set(info["checks"]) == {"main", "separate"}, "Evaluation sets")
    for split, panel in info["checks"].items():
        require(set(panel["masks"]) == set(map(str, SIZES)), "Incomplete test")
        for size, result in panel["masks"].items():
            r = result["review"]
            require(r["n"] <= panel["rows"] // int(size), "An observation was counted twice")
            if size == "1":
                require(r["n"] == panel["rows"], "Missing individual trials")
            require(r["n"] == r["inside"] + r["excluded"], "Review denominators")
            require(r["inside"] == result["menus"]["60"]["eligible"], "Wrong menu")
            require(0 <= r["right"] + r["wrong"] <= r["inside"], "Review passes")
            require(0 <= r["outside"] <= r["excluded"] and 0 <= r["omitted"] <= r["inside"], "Omission test")
            require(0 < r["threshold"] < 100 and r["threshold"] == info["checks"]["main"]["masks"][size]["review"]["threshold"],
                    "Calibration must not change on the separate group")
            for menu in (60, 445):
                t = result["menus"][str(menu)]
                require(0 <= t["eligible"] <= r["n"], "Eligible targets")
                require(len(t["first"]) == len(t["rare"]) == len(t["topFive"]) == len(BITS), "Method columns")
                for name, col in (("all", "first"), ("rare", "rare")):
                    q = cohort(data, split, int(size), menu, name)
                    counts = [sum(v for row in q for mask, v in enumerate(row) if mask & bit) for bit in BITS.values()]
                    require(counts == t[col], "Anonymous counts disagree with headline")
                    n = sum(map(sum, q))
                    require(n == t["eligible" if name == "all" else "rareTrials"], "Trial total")
                    if name == "all":
                        require(len(q) == t["labels"], "Label total")
                        require(all(h <= five <= n for h, five in zip(counts, t["topFive"])), "Top five")
    rare = compare(cohort(data))
    require([rare[k] for k in ("trials", "labels", "earlier", "later", "gained", "lost")] == [181, 92, 18, 75, 57, 0],
            "Eight-setting rare group")
    separate = compare(cohort(data, "separate", 1))
    require((separate["earlier"], separate["later"], separate["trials"]) == (18, 28, 88), "Separate test")
    require(not cohort(data, "separate", 8), "No rare transfer cases at eight")
    x = info["h32673"]
    rows = x["settings"]
    require(len(rows) == len({q["plate"] for q in rows}) == 7 and x["extraVotes"] == 0, "Repeated wording")
    require(x["extra"] not in {q["plate"] for q in rows} and x["sameFrameAs"] in {q["plate"] for q in rows}, "Formula")
    require([sum(r[k] for r in rows) for k in ("earlier", "balanced", "earlierWithout", "balancedWithout")] == [1, 4, 6, 7],
            "Pooled contexts")
    require(x["score"] < x["threshold"] == info["checks"]["main"]["masks"]["7"]["review"]["threshold"], "Lead below cutoff")
    require(x["assigned"] is False and info["confirmed"] == info["changedTranslations"] == x["completeShapePasses"] == 0,
            "No translation approved")
    v = info["images"]
    require(v["search"]["added"] + v["search"]["previous"] == v["search"]["combined"] == 74071, "Image regions")
    require(v["printSui"] == 0 and v["printEligible"] == 137, "Printed controls")
    require([v["local"][k]["top"] for k in ("ink", "rubbing", "paired")] == [1558, 4706, 5072], "Retrieval")


def figure(data):
    colors = ["#657885", "#09695E", "#B25429"]
    rows = [("Main test", "1 setting", "main", 1), ("Main test", "4 settings", "main", 4),
            ("Main test", "8 settings", "main", 8), ("Separate objects", "1 setting", "separate", 1)]
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 605" width="910" height="605" role="img" aria-labelledby="ttl detail">',
             '<title id="ttl">Rare words recovered among 445 possible answers</title>',
             '<desc id="detail">The balanced model leads in each displayed group. The separate group has no eight-setting rare trials.</desc>',
             '<rect width="910" height="605" rx="10" fill="#FAFAF5"/>',
             '<g fill="#173730" font-family="Segoe UI,Arial,sans-serif">',
             '<text x="32" y="44" font-size="27" font-weight="bold">Recovering rare words from their neighbours</text>',
             '<text x="32" y="75" font-size="17">First choice among 445 words · 3 to 16 training objects per rare label</text>']
    for j, tag in enumerate(("Earlier model", "Balanced", "By frequency")):
        x = 32 + j * 195
        lines.extend([f'<rect x="{x}" y="99" width="16" height="16" fill="{colors[j]}"/>',
                      f'<text x="{x+24}" y="113" font-size="16">{tag}</text>'])
    for k, (title, text, sample, size) in enumerate(rows):
        q = cohort(data, sample, size)
        a = compare(q)
        n = a["trials"]
        y = 139 + k * 104
        if k == 3:
            lines.append(f'<path d="M30 {y-11}H880" stroke="#B1C4BE"/>')
        lines.extend([f'<text x="32" y="{y+29}" font-size="18" font-weight="bold">{title}</text>',
                      f'<text x="32" y="{y+56}" font-size="16">{text}</text>'])
        for j, hit in enumerate([a["earlier"], a["later"], compare(q, new="frequency")["later"]]):
            p = y + 26 * j
            lines.extend([f'<rect x="221" y="{p}" width="455" height="16" fill="#E2E8E3"/>',
                          f'<rect x="221" y="{p}" width="{455*hit/n:.2f}" height="16" fill="{colors[j]}"/>',
                          f'<text x="696" y="{p+14}" font-size="16">{hit:,} / {n:,}   ({hit/n:.1%})</text>'])
    lines.extend(['<text x="32" y="582" font-size="15">The separate group has no rare trials at eight settings. Different sizes share observations.</text>',
                  '</g>', '</svg>'])
    return "\n".join(lines) + "\n"


def verify_files(render=False):
    info, data = load()
    verify(info, data)
    expected = figure(data)
    dest = RESULTS / "across-bones.svg"
    if render:
        dest.write_text(expected, encoding="utf-8", newline="\n")
    require(expected == dest.read_text(encoding="utf-8"), "Chart differs from paired counts")
    return info, data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--render", action="store_true", help="Regenerate just the study chart")
    p.add_argument("--settings", type=int, choices=SIZES, default=8)
    p.add_argument("--sample", choices=["main", "separate"], default="main")
    p.add_argument("--menu", choices=[60, 445], type=int, default=445)
    p.add_argument("--rarity", choices=["rare", "common", "all"], default="rare")
    args = p.parse_args()
    metadata, evidence = verify_files(args.render)
    result = compare(cohort(evidence, args.sample, args.settings, args.menu, args.rarity))
    if not result["trials"]:
        print("No eligible trials in this group.")
    else:
        print("Earlier {earlier}/{trials}   Balanced {later}/{trials}   Gains {gained}   Losses {lost}".format(**result))
        print("By label", result["directions"])
        if result["leaveOne"]:
            print("Net change after removing one label   {:.1%} to {:.1%}".format(*result["leaveOne"]))
