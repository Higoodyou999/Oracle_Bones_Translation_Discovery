"""Reproduce the source agreement checks on the public counts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(ok, message):
    if not ok:
        raise ValueError(message)


def check():
    data = json.loads((ROOT / "results/V6-source-agreement.json").read_text(encoding="utf8"))
    v = data["visual"]
    m = v["regular"]
    verify(m["first"] - m["drawing"] == v["paired"]["gain"] - v["paired"]["lost"] == 11, "View gains")
    verify(m["flags"] == m["correct"] + m["errors"], "Visual flags")
    for panel in v["replace"].values():
        counts = [panel[x] for x in ("before", "atLeastTwo", "agreed", "after")]
        verify(all(k == h + e for k, h, e in counts), "Accounting for visual retests")
        verify(counts == sorted(counts, key=lambda x: -x[0]), "Successive exclusions")
    lang = data["language"]
    g = lang["counts"]
    for key in ("n", "hits"):
        values = {t: (z[key] if key == "hits" else [z[key]]) for t, z in g.items()}
        for a, b, c in [("all", "available", "missing"), ("available", "distinct", "repeated")]:
            verify(values[a] == [x + y for x, y in zip(values[b], values[c])], a)
    verify(g["all"]["n"] == lang["fits"]["test"]["n"] == 11480, "Held positions")
    verify(g["rare"]["n"] == 363 and g["rare"]["hits"][0] == 17, "Text on rare codes")
    verify(lang["vocab"] == lang["fits"]["train"]["words"] == 474, "Text output labels")
    r = data["agreement"]
    for case, panels in r["panels"].items():
        for name, stats in panels.items():
            for n, correct, errors in stats.values():
                verify(n == correct + errors, f"Totals for {name}")
                if case == "absent":
                    verify(correct == 0, "No surviving correct answer")
            series = [stats[k][0] for k in ("image", "same", "pair", "single", "twice")]
            verify(series == sorted(series, reverse=True), f"Coverage for {name}")
    a = r["panels"]["intact"]
    verify(a["all"]["twice"] == [474, 474, 0] and a["rare"]["twice"] == [0, 0, 0], "Strict checks")
    verify(a["all"]["text"][1] == g["all"]["hits"][0], "Text totals")
    verify(r["retained"]["long"] == a["long"]["twice"][0], "Long contexts")
    rare = data["rare"]
    buckets = list(rare["buckets"].values())
    for key in ("positions", "classes"):
        verify(sum(b[key] for b in buckets) == rare["total"][key], key)
    mat = [sum(col) for col in zip(*(b["correct"] for b in buckets))]
    verify(mat == rare["total"]["correct"] and len(mat) == len(rare["order"]), "Source totals")
    verify(mat == [17, 204, 10, 97, 5, 19, 2, 1, 0], "Rare sign checks")
    verify(mat[2::2] == [a["rare"][k][1] for k in ("same", "pair", "single", "twice")], "Joint counts")
    research = data["research"]
    counts = research["positions"]
    verify(sum(b[0] for b in counts.values()) == 2904, "Inventory")
    verify(research["allExtra"][0] == counts["unlabelled"][1] + counts["disputed"][1], "Two views")
    verify(research["noOrder"] + research["priorNote"] == research["allExtra"][-1], "Earlier notes")
    verify(research["repeatedMark"] == [13, 11, 10, 3, 1], "Ritual group")
    verify(research["branching"] == [9, 4, 0] and data["confirmed"] == 0, "Translation status")
    print("Verified retrieval, source replacement, rare sign coverage and prior reviews.")


if __name__ == "__main__":
    check()
