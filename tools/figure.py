"""Render an accessible static comparison of all V3 Patch 4 context estimators."""

from pathlib import Path
from xml.etree import ElementTree
import json

RESULTS = Path(__file__).resolve().parents[1] / "results"


def render(write=False):
    values = json.loads((RESULTS / "summary.json").read_text(encoding="utf8"))["transfer21"]
    data = values["arithmetic"]
    entries = [("Most frequent family", data["frequency"]),
               ("Local wording", data["local"]),
               ("Other objects", data["other_bones"]),
               ("Weighted blend", data["combined"]),
               ("Fitted profile blend", values["profile"]["all"])]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="362" viewBox="0 0 940 362" role="img" aria-labelledby="t d">',
             '<title id="t">Testing known signs across different objects and wording</title>',
             '<desc id="d">Share of 5,881 masked positions assigned to the reference glossary family. All bars start at zero. Other objects alone have the highest match rate.</desc>',
             '<rect width="940" height="362" fill="#f6f5ee" rx="14"/>',
             '<g font-family="Segoe UI,Arial,sans-serif" fill="#183c35" font-size="17">',
             '<text x="27" y="39" font-weight="700" font-size="23">Can the model recover the hidden use?</text>',
             '<text x="28" y="66" font-size="15">5,881 known positions · 181 withheld written types · one test set for all five comparisons</text>']
    for tick in range(0, 36, 5):
        x = 215 + tick * 15
        parts.append(f'<line x1="{x}" x2="{x}" y1="109" y2="315" stroke="#c9d6ce"/>')
        parts.append(f'<text x="{x}" y="99" text-anchor="middle" font-size="14">{tick}%</text>')
    for row, (title, case) in enumerate(entries):
        y = 130 + row * 41
        n, hits = case["n"], case["correct"]
        if n != 5881 or abs(hits/n-case["accuracy"]) > .00001:
            raise ValueError(title)
        parts.append(f'<text x="28" y="{y+6}">{title}</text>')
        parts.append(f'<rect x="215" y="{y-10}" height="20" width="{1500*hits/n:.2f}" fill="#1e6657" rx="3"/>')
        parts.append(f'<text x="906" y="{y+6}" text-anchor="end" font-weight="600">{hits:,}  ({hits/n:.1%})</text>')
    parts.append('<text x="28" y="342" font-size="15">The target category was hidden. Repeated instances of a written type can share a formula.</text>')
    source = "\n".join(parts+["</g>", "</svg>", ""])
    ElementTree.fromstring(source)
    out = RESULTS / "context-transfer.svg"
    if write:
        out.write_text(source, encoding="utf8")
    if out.read_text(encoding="utf8") != source:
        raise ValueError("Regenerate the context comparison using check.py --render")


if __name__ == "__main__":
    render(True)
