"""Recompute paired changes for positions, objects and sign labels from anonymous counts."""
import argparse
import csv
import hashlib
import io
import json
from math import fsum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "results"
SAMPLES = ("main", "reserve", "protected")
SCOPES = ("all", "rare", "sui", "single", "several", "holdWord")
BITS = {"previous": 4, "small": 2, "joint": 1}
COLUMNS = ("sample", "unit", "scope", "copies", "none", "joint", "small", "small_joint",
           "previous", "previous_joint", "previous_small", "all")


def require(test, reason):
    if not test:
        raise ValueError(reason)


def paired(table):
    """Expand anonymous object or label histograms without linking the two partitions."""
    result, seen = {}, set()
    reader = csv.reader(io.StringIO(table.decode("ascii")))
    require(tuple(next(reader, ())) == COLUMNS, "Unexpected outcome fields")
    for entry in reader:
        require(len(entry) == len(COLUMNS), "Incomplete outcome vector")
        sample, unit, scope, count, *bins = entry
        require(sample in SAMPLES and unit in ("object", "label") and scope in SCOPES, "Invalid panel")
        require(all(x.isdecimal() for x in entry[3:]), "Counts must be nonnegative integers")
        row = tuple(map(int, bins))
        n = int(count)
        key = (sample, unit, scope)
        require(0 < n <= 6300 and 0 < sum(row) <= 6300, "Invalid histogram size")
        require((key, row) not in seen, "Duplicate vector")
        seen.add((key, row))
        cohort = result.setdefault(key, [])
        require(len(cohort) + n <= 6300, "Invalid number of units")
        cohort.extend([row] * n)
    return result


def combine(rows):
    return tuple(sum(r[k] for r in rows) for k in range(8))


def compare(rows, before="previous", after="joint"):
    """Give each position, then each unit equal weight. A unit is one object or one label."""
    a, b = BITS[before], BITS[after]
    require(a != b and rows, "Supply a cohort and two distinct models")
    def count(row, bit):
        return sum(value for j, value in enumerate(row) if j & bit)
    pooled = combine(rows)
    n = sum(pooled)
    first, last = count(pooled, a), count(pooled, b)
    won = sum(v for j, v in enumerate(pooled) if j & b and not j & a)
    lost = sum(v for j, v in enumerate(pooled) if j & a and not j & b)
    deltas = [count(r, b) - count(r, a) for r in rows]
    change = [d / sum(r) for d, r in zip(deltas, rows)]
    require(last - first == won - lost == sum(deltas), "Inconsistent pairing")
    leave = [(last - first - d) / (n - sum(r)) for r, d in zip(rows, deltas) if n > sum(r)]
    return dict(n=n, earlier=first, now=last, wins=won, losses=lost, units=len(rows),
                up=sum(d > 0 for d in deltas), down=sum(d < 0 for d in deltas),
                tied=deltas.count(0), micro=(last-first)/n, macro=fsum(change)/len(change),
                leave=[min(leave), max(leave)] if leave else None)


def check_summary(t):
    n, inside = t["n"], t["menu"]
    require(all(type(v) is int and v >= 0 for v in t.values()), "Non-integer count")
    require(t["first"] <= t["five"] <= inside <= n, "Impossible answer coverage")
    # The original evaluation records correct reviews and the two kinds
    # of mistaken review as three disjoint counts.
    require(t["inspect"] <= t["first"], "More correct reviews than correct first choices")
    require(t["wrong"] <= inside - t["first"], "Too many incorrect reviews with an available answer")
    require(t["absent"] <= n - inside, "Too many reviews with an absent answer")
    require(t["inspect"] + t["wrong"] + t["absent"] <= n, "Too many reviewed positions")
    require(t["removed"] <= inside and t["threeOut"] <= inside, "Missing-answer denominator")


def verify(summary, rows):
    require(summary["release"] == "V7.8" and summary["totalNew"] == 0, "No new reading confirmed")
    require(set(rows) == {(s, u, b) for s in SAMPLES for u in ("label", "object") for b in SCOPES},
            "Incomplete study panels")
    require(set(summary["samples"]) == set(SAMPLES), "Unexpected study samples")
    for sample in SAMPLES:
        t = summary["samples"][sample]
        for scope in SCOPES:
            x, y = (rows[sample, unit, scope] for unit in ("object", "label"))
            require(combine(x) == combine(y), "Paired outcomes differ between partitions")
            result = compare(x)
            z = t["positions"][scope]
            check_summary(z)
            require((result["earlier"], compare(y, "small")["earlier"], result["now"], result["n"]) ==
                    (z["previous"], z["small"], z["first"], z["n"]), "Published totals differ")
        for unit in ("object", "label"):
            whole = rows[sample, unit, "all"]
            split = rows[sample, unit, "single"] + rows[sample, unit, "several"]
            require(combine(whole) == combine(split), "Neighbour partitions disagree")
            for key in ("rare", "sui", "holdWord"):
                require(all(a <= b for a, b in zip(combine(rows[sample, unit, key]), combine(whole))),
                        "Subset out of bounds")
        require(t["groups"] == len(rows[sample, "object", "all"]), "Linked object count")
        require(t["positions"]["all"]["first"] == t["arms"]["detail"], "Main scorer")
        require(set(t["hidden"]) == set("3 4 5 6 7 8 10 12 14 16".split()), "Missing group size")
        for v in t["hidden"].values():
            check_summary(v)
    main = summary["samples"]["main"]
    require(main["hidden"]["7"]["menu"] == 106 and main["hidden"]["7"]["removed"] == 1,
            "Keep the seven-setting mistake")
    require(main["positions"]["all"]["removed"] == 1, "Keep the single-setting mistake")
    require(summary["samples"]["protected"]["positions"]["all"]["absent"] == 1, "Absent label")
    d = summary["study"]
    require((d["pairs"], d["retrieval"], d["groupRank"], d["focusRank"]) == (71, 72, 216, 89),
            "Shape retrieval and word ranking measure different things")
    require(d["matched"] == main["positions"]["all"]["n"] and d["heldOut"] == main["groups"],
            "Object and position totals")
    require(d["known"] == main["positions"]["sui"]["n"] == 28 and
            0 == d["queryImage"] < d["queryFirstGrammar"] <= d["queryTrials"] == 7, "Sign controls")
    return True


def load():
    raw = (PATH / "missing-answer.csv").read_bytes().replace(b"\r\n", b"\n")
    meta = json.loads((PATH / "missing-answer.json").read_bytes())
    require(hashlib.sha256(raw).hexdigest() == meta["csvSha256"], "Changed outcome data")
    rows = paired(raw)
    verify(meta, rows)
    return meta, rows

def figure(data):
    """Plot paired differences using a common horizontal scale in percentage points."""
    panels = (("All positions", "all", "micro", "object"), ("Each object equally", "all", "macro", "object"),
              ("Each label equally", "all", "macro", "label"), ("Rare positions", "rare", "micro", "object"),
              ("Rare labels equally", "rare", "macro", "label"))
    x, step = 563, 39
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 508" role="img" aria-labelledby="title description">',
             '<title id="title">A gain on frequent signs can hide a loss on rare ones</title>',
             '<desc id="description">Paired changes in correct first choices on held-out objects. Detailed numbers follow.</desc>',
             '<rect width="920" height="508" fill="#FCFBF7"/>',
             '<g font-family="Arial, sans-serif" fill="#183A39">',
             '<text x="32" y="39" font-size="14" letter-spacing="2">KNOWN SIGNS   /   MATCHED COMPARISON</text>',
             '<text x="32" y="80" font-size="28" font-weight="bold">A gain on frequent signs can hide a loss on rare ones</text>',
             '<text x="32" y="112" font-size="17">Change in first-choice accuracy, in percentage points</text>']
    for p in range(-6, 7, 2):
        line = "#607D79" if p == 0 else "#D8DFD9"
        parts.append(f'<path stroke="{line}" d="M{x + p * step} 156V438"/>')
        parts.append(f'<text x="{x + p * step}" y="147" text-anchor="middle" font-size="14">{p:+d}</text>'.replace(">+0<", ">0<"))
    for j, (name, scope, metric, unit) in enumerate(panels):
        r = compare(data["main", unit, scope])
        y = 182 + 56 * j
        v = r[metric] * 100
        color = "#0E695F" if v >= 0 else "#A34525"
        label = (f'{r["n"]:,} positions' if metric == "micro" else f'{r["units"]:,} {unit}s')
        left = x + step * min(0, v)
        width = abs(v)*step
        parts.extend([f'<text x="32" y="{y}" font-size="18" font-weight="bold">{name}</text>',
                      f'<text x="32" y="{y+19}" font-size="14" fill="#475D5C">{label}</text>',
                      f'<rect x="{left:.3f}" y="{y-10}" width="{width:.3f}" height="22" fill="{color}"/>',
                      f'<text x="880" y="{y+7}" text-anchor="end" font-size="18" fill="{color}" font-weight="bold">{v:+.2f}</text>'])
    parts.extend(['<text x="32" y="462" font-size="15">Both models rank 748 labels on the same examples. Equal weighting changes the conclusion.</text>',
                  '<text x="32" y="486" font-size="15">Rare labels have at most 16 examples in the protected grammar training set.</text>', '</g>', '</svg>'])
    return "\n".join(parts) + "\n"


def verify_files(render=False):
    info, data = load()
    chart = PATH / "missing-answer.svg"
    expected = figure(data)
    if render:
        chart.write_text(expected, encoding="utf8", newline="\n")
    require(chart.read_text(encoding="utf8") == expected, "Unexpected chart content")
    return info, data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--render", action="store_true")
    p.add_argument("--sample", choices=SAMPLES, default="main")
    p.add_argument("--scope", choices=SCOPES, default="all")
    p.add_argument("--before", choices=["previous", "small"], default="previous")
    a = p.parse_args()
    meta, data = verify_files(a.render)
    for name in ("object", "label"):
        q = compare(data[a.sample, name, a.scope], a.before)
        if name == "object":
            print("First choices {earlier}/{n} to {now}/{n}. Gained {wins}, lost {losses}.".format(**q))
            print("Position-weighted change {:+.2f} percentage points".format(100*q["micro"]))
        print("Equal weight by {} ({:,})  {:+.2f} percentage points".format(name, q["units"], 100*q["macro"]))
