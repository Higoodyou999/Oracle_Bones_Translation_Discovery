"""Check the public V7.8 comparison and draw its figure, using only the standard library."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "results"
FILE = ROOT / "paired-evidence.json"
PLOT = ROOT / "paired-evidence.svg"
METHODS = ("previous", "plain", "weighted")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def count(value):
    require(type(value) is int and value >= 0, "Expected a non-negative integer")
    return value


def check_counts(x):
    if isinstance(x, dict):
        for v in x.values():
            check_counts(v)
    elif isinstance(x, list):
        for v in x:
            check_counts(v)
    elif not isinstance(x, str):
        count(x)


def paired(bins, source=0, target=2):
    """Eight bins encode the joint correctness of three decisions on the same input."""
    require(len(bins) == 8 and source in range(3) and target in range(3), "Invalid three-model table")
    require(source != target, "Expected different model indices")
    old = new = won = lost = 0
    for i, n in enumerate(bins):
        count(n)
        a, b = bool(i & (1 << source)), bool(i & (1 << target))
        old += n * a
        new += n * b
        won += n * (b and not a)
        lost += n * (a and not b)
    return dict(n=sum(bins), before=old, after=new, won=won, lost=lost)


def balance(table, bit):
    require(set(table) == {"time", "ritual"}, "Incomplete set of roles")
    acc = []
    for bins in table.values():
        z = paired(bins, bit, (bit+1) % 3)
        require(z["n"] > 0, "An empty role cannot be equally weighted")
        acc.append(z["before"] / z["n"])
    return sum(acc) / 2


def compare(r):
    a, b = r["before"], r["after"]
    n, w, l = r["eligible"], r["gained"], r["lost"]
    require(a <= r["fiveBefore"] <= n and b <= r["fiveAfter"] <= n, "Impossible top-five count")
    require(a + w - l == b and l <= a and w <= n-a, "Impossible paired change")
    require(n + r["absent"] == r["total"], "Missing questions")
    require(max(r["withdrawnMistakes"], r["stricterPassed"]) <= r["total"], "Invalid review count")
    return dict(both=a-l, gained=w, lost=l, neither=n-a-w)


def control(record):
    require(set(record["classes"]) == {"TT", "TR", "RT", "RR"}, "Missing control type")
    correct = total = 0
    for a, b in record["classes"].values():
        require(count(a) <= count(b), "Control hits exceed attempts")
        correct += a
        total += b
    return correct, total


def validate(d):
    check_counts(d)
    require(d["phase"] == "V7.8" and d["confirmed"] == 0, "These experiments accept no translation")
    r = d["reference"]
    require(r["inspect"] <= r["stable"] <= r["forms"], "Impossible source stability")
    require([t["total"] for t in r["studies"]] == [280, 132], "Incomplete form tests")
    for t in r["studies"]:
        compare(t)
    require([x["drop"] for x in r["trial"]] == ["none", "twin", "H10685", "both"], "Missing exclusion test")
    for x in r["trial"]:
        require(all(1 <= x[k] <= x["labels"] for k in ("sui", "fen")), "Rank outside menu")
        require((x["first"] == "焚") == (x["fen"] == 1), "Rank and leading match disagree")
    require(len(r["sui"]) == 4 and r["sui"][-1] == r["trial"][0]["sui"], "Rank mismatch")
    require(all(1 <= a <= r["trial"][0]["labels"] for a in r["sui"]), "Invalid component rank")
    g = d["retrieval"]
    p = g["known"]
    require(p["eligible"] + p["absent"] == p["total"] == 1735, "Link denominator")
    require(p["baseline"] + p["wins"] - p["losses"] == p["first"], "Link change")
    require(p["losses"] <= p["baseline"] and p["wins"] <= p["eligible"]-p["baseline"], "Invalid changes")
    for t in (p, p["variants"]):
        require(t["correct"] <= t["first"] <= t["five"] <= t["eligible"] <= p["eligible"], "Link count")
        require(t["baseline"] <= t["eligible"] and t["incorrect"] <= p["total"]-t["first"], "Link errors")
    require(p["wrong"] <= p["incorrect"] and p["mutual"]-p["wrong"] <= p["correct"], "Bad reciprocal links")
    require(0 <= p["wrong"] <= p["mutual"] and p["mutual"] % 2 == p["wrong"] % 2 == 0, "Unpaired directions")
    require(p["falseMissing"] <= p["total"], "Missing-code denominator")
    t = g["panels"]
    require(t["n"] == p["total"] and max(t["first"], t["baseline"]) <= t["enough"] <= t["n"], "Panel size")
    require(t["passing"] == t["true"] + t["wrong"] <= t["n"], "Bad inspection count")
    require(t["clearedCodes"] <= t["true"] <= t["first"] and t["falseAbsent"] <= t["n"], "Panel errors")
    require(t["falseInsertion"] <= t["tried"] <= t["first"], "Inserted outsiders")
    v = g["compounds"]
    require(max(v["first"], v["baseline"]) <= v["eligible"] <= v["total"] <= p["total"], "Compound subset")
    u = g["pool"]
    require(u["quality"]+u["protected"]+u["withdrawn"]+u["kept"] == u["candidate"], "Uncoded inventory")
    require(u["mutual"] <= u["directed"] <= u["kept"] and u["uncodedGroups"] <= u["kept"], "Uncoded links")
    require(max(u["greedy"], u["allUncoded"]) <= u["panels"] and u["atLeastTwo"] <= u["kept"], "Overlaps")
    z = d["roles"]
    table = z["positions"]
    require([paired(table[k])["n"] for k in ("time", "ritual")] == [14, 203], "Unpaired role tests")
    for i in range(3):
        balance(table, i)
    require([x["method"] for x in z["both"]] == [*METHODS, "hidden"], "Incomplete mixed controls")
    for x in z["both"]:
        a, b, c = x["first"], x["second"], x["both"]
        require(c <= min(a, b) and max(a, b, x["order"]) <= x["count"] == 20, "Mixed line")
        require(a + b - c + x["neither"] == x["count"], "Both or neither miscounted")
        require(c <= x["order"], "A correct pair implies correct relative ordering")
    require([x["method"] for x in z["control"]] == ["plain", "weighted", "hidden"], "Incomplete controls")
    for x in z["control"]:
        require(control(x)[1] == 113, "Additional object count")
        require([x["classes"][j][1] for j in ("TT", "RR", "TR", "RT")] == [82, 22, 7, 2], "Control mix")
    o = z["open"]
    require(max(o["oldAction"], o["newAction"]) <= o["eligible"] <= o["total"] == 9, "Target roster")
    require(o["accepted"] == d["confirmed"], "Change in decision")
    return d


def read():
    return validate(json.loads(FILE.read_text(encoding="utf8")))


def figure(d):
    """Compare the original and phrase-weighted models on the same examples."""
    z = d["roles"]
    pairs = {r["method"]: r for r in z["both"]}
    t = paired(z["positions"]["time"])
    r = paired(z["positions"]["ritual"])
    rows = [("Time words", t["before"], t["after"], t["n"]),
            ("Ritual terms", r["before"], r["after"], r["n"]),
            ("Both on one object", pairs["previous"]["both"], pairs["weighted"]["both"], pairs["previous"]["count"])]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="416" viewBox="0 0 900 416" role="img" aria-labelledby="a b">',
             '<title id="a">The harder test changes the decision</title>',
             '<desc id="b">' + ' '.join(f'{name} changed from {a} to {b} out of {n}.' for name, a, b, n in rows) + '</desc>',
             '<rect width="900" height="416" rx="15" fill="#f8f6ef"/>',
             '<g fill="#153e38" font-family="Arial,sans-serif" font-size="17">',
             '<text x="34" y="43" font-size="25" font-weight="bold">More ritual terms recovered, fewer complete pairs</text>',
             '<text x="34" y="72">The first two rows score individual signs. The last row scores a separate set of mixed passages.</text>']
    for j, (color, name) in enumerate([("#52738c", "Earlier model"), ("#03685e", "Phrase-weighted model")]):
        start = 230 + 195*j
        parts.extend([f'<rect x="{start}" y="94" width="20" height="13" rx="3" fill="{color}"/>',
                      f'<text x="{start+30}" y="106">{name}</text>'])
    for i, (label, a, b, n) in enumerate(rows):
        top = 138 + i*83
        parts.append(f'<text x="34" y="{top+29}" font-weight="bold">{label}</text>')
        for j, (val, col) in enumerate([(a, "#52738c"), (b, "#03685e")]):
            y = top + j*26
            parts.extend([f'<rect x="230" y="{y}" width="480" height="17" rx="3" fill="#e2e8e3"/>',
                          f'<rect x="230" y="{y}" width="{480*val/n:.1f}" height="17" rx="3" fill="{col}"/>',
                          f'<text x="736" y="{y+15}" font-weight="bold">{val} / {n}</text>'])
    parts.extend(['<text x="34" y="389" font-size="16">The last row requires two correct decisions on the same passage. No translation was accepted.</text>',
                  '</g></svg>'])
    return '\n'.join(parts)+'\n'


def verify_files(render=False):
    info = read()
    if render:
        PLOT.write_text(figure(info), encoding="utf8", newline="\n")
    require(PLOT.read_text(encoding="utf8") == figure(info), "The saved figure is out of date")
    return info


if __name__ == "__main__":
    result = verify_files()
    for label, bins in result["roles"]["positions"].items():
        print(label, paired(bins))
    print("Accepted translations", result["confirmed"])
