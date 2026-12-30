"""Reconstruct V7 comparisons from paired, anonymous spelling-family counts.

Run with Python 3.10 or newer. No network, weights or additional dependencies.
A row is [trials, both correct, second only, first only, number of families].
"""
from __future__ import annotations

import json
import random
from math import sqrt
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "results" / "V7.json"


def load():
    return json.loads(SOURCE.read_text(encoding="utf-8"))


def need(condition, location):
    if not condition:
        raise ValueError(f"Invalid V7 evidence at {location}")


def expand(rows):
    for row in rows:
        need(len(row) == 5 and all(type(x) is int and x >= 0 for x in row), "paired row")
        n, both, gained, lost, copies = row
        need(n > 0 and copies > 0 and both + gained + lost <= n, "family outcomes")
        for _ in range(copies):
            yield n, both, gained, lost


def paired(rows):
    n = both = gain = loss = families = 0
    macro = 0.0
    for count, same, plus, minus in expand(rows):
        n += count
        both += same
        gain += plus
        loss += minus
        macro += (plus - minus) / count
        families += 1
    return dict(n=n, first=both + loss, second=both + gain, gain=gain, loss=loss,
                families=families, macro_points=round(100 * macro / families, 3) if families else None)


def interval(rows, draws=4999, seed=70113):
    """Resample entire families, preserving the two answers on each example."""
    units = [(gain - loss, n) for n, _, gain, loss in expand(rows)]
    need(units and draws >= 100, "resampling sample or draws")
    generator = random.Random(seed)
    estimates = []
    for _ in range(draws):
        num = denom = 0
        for diff, cases in generator.choices(units, k=len(units)):
            num += diff
            denom += cases
        estimates.append(100 * num / denom)
    estimates.sort()
    return tuple(round(estimates[round((draws - 1) * p)], 2) for p in (0.025, 0.975))


def wilson(hits, n, z=1.959963984540054):
    """Illustrative binomial precision interval, ignoring dependence and selection."""
    need(0 <= hits <= n and n > 0, "observed fraction")
    p = hits / n
    scale = 1 + z * z / n
    center = (p + z * z / (2 * n)) / scale
    delta = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / scale
    return tuple(round(100 * v, 1) for v in (max(0, center - delta), min(1, center + delta)))


def check_panels(data):
    for name, panel in data["retrieval"].items():
        total, inside, missing = [panel[t] for t in ("all", "inside", "outside")]
        need(inside["size"] + missing["size"] == total["size"], name + " sizes")
        need(missing["scores"]["narrow"] == [0, 0], name + " unavailable")
        for group, obs in panel.items():
            n = obs["size"]
            for method, (one, five) in obs["scores"].items():
                need(0 <= one <= five <= n, f"{name}/{group}/{method}")
                if group == "all":
                    want = [sum(p["scores"][method][i] for p in (inside, missing)) for i in (0, 1)]
                    need([one, five] == want, f"{name}/{method} subgroup totals")
            for i, method in enumerate(("wide", "wideWithBronze")):
                need(obs["scores"][method][1] <= obs["inPool"][i] <= n, method + " coverage")
            for pair, rows in obs["changes"].items():
                r = paired(rows)
                before, after = pair.split("-")
                need((n, obs["scores"][before][0], obs["scores"][after][0]) ==
                     (r["n"], r["first"], r["second"]), f"{name}/{group}/{pair}")
        for pair, rows in total["changes"].items():
            for col in ("gain", "loss"):
                need(paired(rows)[col] == sum(paired(t["changes"][pair])[col] for t in (inside, missing)),
                     f"{name}/{pair}/{col}")


def check(data=None):
    d = load() if data is None else data
    need(d["release"] == "V7" and not d["semanticAssignments"], "translation status")
    s = d["sources"]["bronzes"]
    need(sum(s["periods"].values()) == s["admitted"] == s["retained"] - s["ambiguous"] == 122,
         "bronze texts")
    need(s["editorialFooters"] == 2 and s["bodySigns"] == 8578 and s["windowsUnchanged"] == 6376, "two editorial footers")
    need(d["sources"]["oracle"]["additional"] == 0, "same-object accounting")
    for name, v in d["vision"]["sets"].items():
        p = paired(v["changes"])
        need((p["n"], p["first"], p["second"]) ==
             (v["size"], v["stats"]["matched"][0], v["stats"]["bridge"][0]), name + " images")
        for one, five, available in v["stats"].values():
            need(0 <= one <= five <= available <= p["n"], "image coverage")
        n, hit, wrong, absent = v["gate"]
        need(hit + wrong == n and 0 <= absent <= v["size"], "image abstention")
        if name == "test":
            enabled = n >= 10 and hit >= .85 * n and absent <= .01 * p["n"]
            need(enabled == d["vision"]["enabled"] is False, "image decision")
            need((p["gain"], p["loss"], p["families"]) == (30, 16, 250), "paired image effect")
    check_panels(d)
    m = d["grammarRoles"]
    mat = m["matrix"]
    need(len(mat) == len(m["labels"]) == 4 and all(len(row) == 4 for row in mat), "dimensions")
    need(sum(map(sum, mat)) == m["known"]["cnn_full"]["n"] == 1028, "word-group total")
    diag = [r[j] for j, r in enumerate(mat)]
    need(sum(diag) == m["known"]["cnn_full"]["one"] == 488, "word-group matches")
    avg = sum(diag[k] / sum(mat[k]) for k in range(4)) / 4
    need(round(avg, 4) == m["known"]["cnn_full"]["macro"], "macro recall")
    bound, _, _, minimum, precision = m["firmPolicy"]
    pass_rule = [avg >= bound and n >= minimum and h >= precision * n for h, n in m["firm"]]
    need(pass_rule == m["enabled"] and not any(pass_rule), "role decision")
    need(sum(m["outside"]["heads"]) == m["outside"]["above"] <= m["outside"]["n"], "other words")
    act = m["action"]["cnn_full"]
    need([sum(p[i] for p in m["actionWords"].values()) for i in (0, 1)] ==
         [act["one"], act["n"]] == [230, 527], "action matches")
    c = d["case"]
    need(c["lookups"] == sum(c[k] for k in ("wrongStructure", "tooFragmentary", "paired", "drawingOnly")),
         "distinct H4493 leads")
    need(all(c["verbComparison"][k] == m["actionWords"][k] for k in ("尞", "宜")), "two verbs")
    need(c["paired"] + c["drawingOnly"] < 8 and not c["identifiedAction"], "H4493 status")
    need(sum(p["records"] for p in c["offerProfile"].values()) == 9, "bronze use")
    need(sum(p["quantity"] for p in c["offerProfile"].values()) == 0, "no matching count")
    r = d["repetition"]["all"]
    need(r["objects"] == 8 * r["n"] and r["right"] == r["accepted"] == 10
         and r["whenMissing"] == 0, "eight-source check")
    u = d["openReview"]
    need(0 == u["meetingAll"] < u["eightDistinct"] <= u["eightPhysical"] <= u["recurring"]
         <= u["uids"] <= u["imageGroups"] and u["frames"] <= u["pairs"], "open funnel")
    for k, n in [("test", 557), ("reviews", u["frames"])]:
        need(sum(r["count"] for r in d["sound"][k].values()) == n, k + " sound coverage")
    return True


def chart(data):
    """Render a signed count comparison. The two subsets partition the first row."""
    all_cases = data["retrieval"]["test"]
    examples = [
        ("Broader search", "against the original list", "all", "narrow-wide"),
        ("Answer missing", "from the original list", "outside", "narrow-wide"),
        ("Answer included", "in the original list", "inside", "narrow-wide"),
        ("Broader search", "against images alone", "all", "images-wide"),
        ("Extra bronze vote", "against broader search", "all", "wide-wideWithBronze"),
    ]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 536" '
           'role="img" aria-labelledby="title desc">',
           '<title id="title">Changes to first choices on 557 known signs</title>',
           '<desc id="desc">Teal bars mark gains. Orange bars mark losses. The second and third rows '
           'divide the first row by answer availability. All bars share a count scale.</desc>',
           '<rect width="960" height="536" fill="#fbfaf6" rx="14"/>',
           '<g fill="#193935" font-family="DejaVu Sans,Arial,sans-serif">']

    def label(x, y, s, size=16, color="#193935", weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                   f'fill="{color}" text-anchor="{anchor}">{s}</text>')

    label(32, 42, "Where the correct first choices came from", 27, weight=700)
    label(32, 74, "Same test positions in each comparison. The two shaded rows divide the first result.", 17)
    svg.append('<rect x="16" y="185" width="928" height="140" rx="8" fill="#edf1ec"/>')
    base, scale = 390, 2.5
    label(32, 107, "COMPARISON", 13, weight=700)
    label(255, 107, "CASES", 13, weight=700, anchor="end")
    label(base - 10, 107, "LOST", 13, "#a23d1d", 700, "end")
    label(base + 10, 107, "RECOVERED", 13, "#096d66", 700)
    label(916, 107, "NET", 13, weight=700, anchor="end")
    for tick in (0, 50, 100, 150):
        x = base + scale * tick
        stroke = "#73928a" if tick == 0 else "#ced9d4"
        svg.append(f'<path d="M{x} 119 V466" stroke="{stroke}" stroke-width="1.5"/>')
        label(x, 487, tick, 14, "#485d58", anchor="middle")
    for i, (title, sub, tag, pair) in enumerate(examples):
        p = paired(all_cases[tag]["changes"][pair])
        y = 150 + i * 70
        label(32, y - 3, title, 16, weight=700)
        label(32, y + 18, sub, 14, "#485d58")
        label(255, y + 6, p["n"], 18, anchor="end")
        for count, direction, color in [(p["gain"], 1, "#096d66"), (p["loss"], -1, "#a23d1d")]:
            end = base + direction * scale * count
            x, width = min(end, base), abs(end - base)
            if count:
                svg.append(f'<rect x="{x}" y="{y-10}" width="{width}" height="20" fill="{color}"/>')
            label(end + 8 * direction, y + 6, count, 16, color, 700,
                  "end" if direction < 0 else "start")
        net = p["gain"] - p["loss"]
        label(916, y + 6, f"{net:+d}", 19, weight=700, anchor="end")
    label(32, 516, "Counts are changes to known spellings. One correct transcription can have several interpretations.",
          15, "#485d58")
    return "\n".join(svg + ["</g>", "</svg>", ""])


def verify_files():
    """Confirm the publication and reject representative data corruptions."""
    from copy import deepcopy
    data = load()
    check(data)
    need(SOURCE.with_name("V7-coverage.svg").read_text(encoding="utf-8") == chart(data), "figure")
    for path, value in (
        (("vision", "sets", "test", "changes", 0, 2), -1),
        (("sources", "bronzes", "editorialFooters"), 0),
        (("sources", "oracle", "additional"), 1),
        (("retrieval", "test", "outside", "size"), 324),
        (("retrieval", "test", "all", "scores", "wide", 0), 318),
        (("openReview", "meetingAll"), 1),
        (("case", "identifiedAction"), True),
        (("grammarRoles", "matrix", 0, 0), 0),
        (("sound", "reviews", "compatible", "count"), 15),
        (("semanticAssignments",), 1),
    ):
        bad = deepcopy(data)
        target = bad
        for field in path[:-1]:
            target = target[field]
        target[path[-1]] = value
        try:
            check(bad)
        except ValueError:
            continue
        raise ValueError(f"Undetected corruption at {path}")
    need(wilson(0, 10)[0] == 0 and wilson(10, 10)[1] == 100, "interval endpoints")
    need(paired([])["macro_points"] is None, "missing stratum")
    need(interval([[2, 0, 1, 1, 5]], draws=100) == (0., 0.), "ties")
    return True


def report(data):
    for k, d in data["vision"]["sets"].items():
        if k != "cal":
            print("Vision", k, paired(d["changes"]), interval(d["changes"]))
    for k, d in data["retrieval"].items():
        for label, v in d.items():
            if v["size"]:
                a = v["changes"]["narrow-wide"]
                print(k, label, paired(a), interval(a))


if __name__ == "__main__":
    verify_files()
    report(load())
