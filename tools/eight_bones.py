"""Recompute the per-word comparisons and render the research figure with Python 3.10+."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
SIZES = [1, 2, 4, 8]


def verify(condition, message):
    if not condition:
        raise ValueError(message)


def totals(rows, method):
    return [sum(r[method][i] == 1 for r in rows) for i in range(len(SIZES))]


def measures(data):
    experiment = data["trials"]
    verify(experiment["size"] == SIZES, "Unexpected evidence stages")
    rows = [dict(zip(experiment["fields"], row, strict=True)) for row in experiment["rows"]]
    covered = [r for r in rows if r["image_ranks"] is not None]
    verify(data["release"] == "V6" and data["public_notebooks"] == 21, "Notebook issue")
    verify(len(rows) == len({r["word"] for r in rows}) == 137, "Word count")
    verify(len(covered) == 136 and [r["word"] for r in rows if r not in covered] == ["豭"],
           "Report the missing reference")
    for r in rows:
        for key in ("image_ranks", "combined_ranks", "sentence_ranks_before_prior_correction",
                    "sentence_ranks_after_prior_correction"):
            scores = r[key]
            if scores is None:
                verify(r not in covered and key in ("image_ranks", "combined_ranks"), key)
                continue
            maximum = data["scope"]["language_choices" if key.startswith("sentence") else "image_choices"]
            verify(len(scores) == 4 and all(type(x) is int and 1 <= x <= maximum for x in scores), key)
        for method in ("image", "combined"):
            hit = r in covered and r[method + "_ranks"][-1] == 1
            verify(hit == (r[method + "_winner"] == r["word"]), "Winner and rank disagree")
        verify(not r["screens_passed"] or r["word"] == r["combined_winner"], "Unexpected acceptance")
    difficult = [r for r in covered if r["unseen_visual"] and r["different_form"]]
    date_words = set("甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥卜")
    subset = [r for r in difficult if r["word"] not in date_words]
    for label, key, panel in (("all", "paired", covered), ("hard", "hard", difficult),
                              ("ordinary", "hardNoDate", subset)):
        audit = data["known"]["disruptions"][label]
        verify(audit["n"] == len(panel), "Disruption panel")
        for field, name in (("combined_ranks", "combined"), ("image_ranks", "shape"),
                            ("sentence_ranks_before_prior_correction", "balanced"),
                            ("sentence_ranks_after_prior_correction", "uniform")):
            cumulative = [len(panel)] + [sum(r[field][-1] <= n for r in panel) for n in (1, 3, 5, 10, 25)]
            verify(data["known"]["recorded"][key][name] == cumulative, f"{key} {name}")
        verify(audit["won"] == [r["word"] for r in panel
                                if r["image_ranks"][-1] > 1 == r["combined_ranks"][-1]], "Recovered")
        verify(audit["lost"] == [r["word"] for r in panel
                                 if r["image_ranks"][-1] == 1 < r["combined_ranks"][-1]], "Lost")
        verify(audit["image"] == totals(panel, "image_ranks")[-1], "Image score")
        verify(audit["final"] == totals(panel, "combined_ranks")[-1], "Context score")
    verify(sum(r["screens_passed"] for r in covered) == 45, "Strict acceptance")
    verify({r["word"] for r in difficult if r["screens_passed"]} == {"大", "牢"}, "Difficult cases")
    verify(not any(r["accepted_with_answer_removed"] for r in covered), "Absent-answer matches")
    verify(data["decision"]["prior_reading"] and data["decision"]["verified_new_words"] == 0,
           "Prior reading status")
    return len(difficult), totals(difficult, "image_ranks"), totals(difficult, "combined_ranks")


def figure(n, visual, joint):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 454" width="920" height="454" '
        'role="img" aria-labelledby="title desc">',
        '<title id="title">Recovering known signs on different bones</title>',
        f'<desc id="desc">Correct first choices out of {n} at one, two, four and eight families. '
        f'Images {visual}. Images and surrounding text {joint}.</desc>',
        '<rect width="920" height="454" rx="18" fill="#faf9f5"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#193e39">',
        '<text x="39" y="50" font-size="27" font-weight="700">A different spelling on another bone</text>',
        f'<text x="40" y="81" font-size="17">Correct first choices out of {n} words withheld from image training</text>',
    ]
    palette = ["#657782", "#006d60"]
    for j, name in enumerate(("Images only", "Images and context")):
        x = 39 + 170 * j
        parts.append(f'<rect x="{x}" y="106" width="17" height="17" rx="3" fill="{palette[j]}"/>')
        parts.append(f'<text x="{x+25}" y="121" font-size="16">{name}</text>')
    for k, size in enumerate(SIZES):
        y = 157 + k * 62
        label = "1 family" if size == 1 else f"{size} families"
        parts.append(f'<text x="40" y="{y+25}" font-size="18" font-weight="700">{label}</text>')
        for j, count in enumerate((visual[k], joint[k])):
            w = 657 * count / n
            yy = y + j * 23
            parts.append(f'<rect x="170" y="{yy}" width="657" height="17" rx="3" fill="#e7eae5"/>')
            parts.append(f'<rect x="170" y="{yy}" width="{w:.2f}" height="17" rx="3" fill="{palette[j]}"/>')
            parts.append(f'<text x="850" y="{yy+15}" font-size="18" font-weight="700">{count}</text>')
    parts.append('<text x="40" y="428" font-size="16">The language models could see these words in other inscriptions. Two passed every check.</text>')
    return "\n".join(parts + ["</g>", "</svg>", ""])


def check(render=False):
    data = json.loads((RESULTS / "V6-eight-bones.json").read_text(encoding="utf-8"))
    chart = figure(*measures(data))
    ElementTree.fromstring(chart)
    path = RESULTS / "eight-bones.svg"
    if render:
        path.write_text(chart, encoding="utf-8", newline="\n")
    verify(path.read_text(encoding="utf-8") == chart, "Rebuild with python tools/eight_bones.py --render")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true")
    check(parser.parse_args().render)
    print("Verified 137 word summaries and the eight-family figure.")
