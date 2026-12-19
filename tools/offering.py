"""Paired role recall by class. Always include the counts for sparse rows."""
from pathlib import Path
from xml.etree import ElementTree

OUT = Path(__file__).resolve().parents[1] / "results" / "offerings.svg"


def render(offer, write=False):
    rows = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="410" viewBox="0 0 940 410" role="img" aria-labelledby="title desc">',
            '<title id="title">Role matches at 371 known positions</title>',
            '<desc id="desc">Each row compares familiar vocabulary with whole written types withheld. The test contains just one counting unit.</desc>',
            '<rect width="940" height="410" rx="14" fill="#f6f5ee"/>',
            '<g font-family="Segoe UI, Arial, sans-serif" fill="#143f37">']

    def label(x, y, text, size=16, weight=400):
        rows.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{text}</text>')

    label(28, 42, "Can the model recognize the role of an unfamiliar sign?", 24, 700)
    label(28, 71, "Correct role assignments on the same 371 known positions across 253 objects", 16)
    label(28, 112, "Role in the test", 17, 600)
    colors = ["#17665c", "#a64b25"]
    for col, split in enumerate(["ordinary", "held"]):
        group = offer["controls"][split]["joint"]
        x = 265 + col*335
        title = ["Familiar vocabulary", "Sign types withheld"][col]
        label(x, 112, f'{title}   ·   {group["hits"]}/{group["n"]}', 17, 600)
        for i, role in enumerate(["Animal", "Sex-specific animal", "Unit or measure", "Ritual action", "Other"]):
            y = 146 + 43*i
            if col == 0:
                label(28, y+6, role)
            hits = group["confusion"][i][i]
            total = offer["test"][i]
            if total > 1:
                rows.append(f'<rect x="{x}" y="{y-8}" width="210" height="16" rx="3" fill="#dfe6df"/>')
                rows.append(f'<rect x="{x}" y="{y-8}" width="{210*hits/total:.1f}" height="16" rx="3" fill="{colors[col]}"/>')
            else:
                label(x, y+6, "One example", 15)
            label(x+222, y+6, f"{hits}/{total}", 16, 600)
    label(28, 365, "Bars show the share of each role recovered. The unit row is too small for a rate.", 15)
    label(28, 389, "With types withheld, 9 of 25 predictions of a sex-specific animal were correct.", 15, 600)
    svg = "\n".join(rows + ["</g>", "</svg>", ""])
    if write:
        OUT.write_text(svg, encoding="utf-8")
    if OUT.read_text(encoding="utf-8") != svg:
        raise ValueError("Run tools/check.py --render to update the offering comparison")
    ElementTree.parse(OUT)
