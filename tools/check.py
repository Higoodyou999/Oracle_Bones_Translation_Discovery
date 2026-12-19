"""Check the V20 research record using only Python's standard library."""

import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.sax.saxutils import escape
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def require(ok, subject):
    if not ok:
        raise ValueError(subject)


def chart(rows):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="550" viewBox="0 0 940 550" role="img" aria-labelledby="title desc">',
             '<title id="title">Reading order on 994 archive rubbings</title>',
             '<desc id="desc">From V10 to V20, unnecessary splits fell from 376 to 227 and links across passages from 104 to 92. Correct links rose from 4493 to 4739.</desc>',
             '<rect width="940" height="550" rx="16" fill="#f6f5ee"/>',
             '<g font-family="Segoe UI,Arial,sans-serif">']

    def label(x, y, value, size=16, ink="#183c35", weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" fill="{ink}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    label(28, 42, "Reading order on 994 archive rubbings", 24, weight=700)
    label(912, 40, "PROJECT ORACLE   /   V20", 14, "#536963", 600, "end")
    for x, title in [(29, "Version"), (131, "Unnecessary splits"), (515, "Cross-passage links"), (777, "Correct links")]:
        label(x, 83, title, 16, weight=600)
    for idx, row in enumerate(rows):
        y = 113 + idx * 37
        newest = idx == len(rows)-1
        if newest or idx % 2 == 0:
            bg = "#dcece5" if newest else "#fffefa"
            parts.append(f'<rect x="16" y="{y-16}" width="908" height="33" rx="5" fill="{bg}"/>')
        label(30, y+6, f'V{row["version"]}', weight=700 if newest else 500)
        for x, name, color in [(131, "splits", "#166458"), (515, "cross_edges", "#a54a2e")]:
            count = row[name]
            width = count * .81
            parts.append(f'<rect x="{x}" y="{y-6}" width="{width:.2f}" height="13" rx="3" fill="{color}"/>')
            label(x+width+10, y+6, count, 16, color, 700)
        label(882, y+6, f'{row["hit_links"]:,}', 17, weight=700 if newest else 500, anchor="end")
    label(28, 528, "Bars use the same scale. Correct links are out of 7,045. V20 uses matching archive drawings.", 15, "#465f58")
    return "\n".join(parts + ["</g>", "</svg>", ""])


def check_data(rows, summary):
    require([r["version"] for r in rows] == list(range(10, 21)), "Missing version")
    for r in rows:
        require(0 <= r["hit_links"] <= r["true_links"] == 7045, "Link count")
        require(0 <= r["splits"] <= r["placed_neighbors"], "Split count")
        require(0 <= r["exact"] <= r["sequences"] == 1569, "Complete passages")
    old, new = rows[-2:]
    changes = summary["link_changes"]
    for column, plus, minus in [("hit_links", "added_correct", "removed_correct"),
                                ("splits", "introduced_splits", "reunited"),
                                ("cross_edges", "added_crossing", "removed_crossing")]:
        require(new[column]-old[column] == changes[plus]-changes[minus], column)
    m = summary["meaning"]
    require(m["unresolved"] == m["open"] + m["category_only"] + m["narrower"], "Position counts")
    require(m["narrower"] == m["calendar"] + m["animal"] + m["wording"], "Narrower uses")
    require(0 < m["forms_with_leads_on_multiple_objects"] <= m["forms"] <= m["with_form_id"] <= m["narrower"], "Form counts")
    q = summary["inferred_category_withheld_types"]["all"]
    require(0 <= q["matched"] <= q["cases"] == summary["controls"]["heldtype"]["category_supplied"]["n"], "Held types")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for item in [f'{q["matched"]:,} of {q["cases"]:,}', f'{q["matched"]/q["cases"]:.1%}',
                 f'{m["forms"]} catalogue forms', f'{m["narrower"]} narrower']:
        require(item in readme, f"Check README against the snapshot for {item}")


def check_links():
    for doc in [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme:
                require(url.scheme == "https", f"Unexpected scheme in {doc.name}")
                continue
            path = (doc.parent / unquote(url.path)).resolve()
            require(ROOT in path.parents and path.is_file(), f"{doc.name} links to missing file {link}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true", help="Rebuild the SVG from the CSV")
    args = parser.parse_args()
    with (RESULTS / "reading-order.csv").open(encoding="utf-8", newline="") as f:
        rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]
    summary = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    check_data(rows, summary)
    path = RESULTS / "reading-order.svg"
    image = chart(rows)
    if args.render:
        path.write_text(image, encoding="utf-8")
    require(path.read_text(encoding="utf-8") == image, "Run tools/check.py --render")
    ElementTree.parse(path)
    check_links()
    print("Verified V10–V20, V20 totals, README figures, chart and local document links.")


if __name__ == "__main__":
    main()
