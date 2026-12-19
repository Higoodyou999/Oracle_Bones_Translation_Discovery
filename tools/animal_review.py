"""Validate aggregate evidence behind The white animal milestone."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results/animal-review.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def collect(reports):
    def read(name):
        return json.loads((reports / (name + ".json")).read_text(encoding="utf8"))

    role = read("controls23")
    pig = read("pig23")
    order = read("vision23")
    rank = read("ranks23")
    changes = read("comparison23")["ranking"]
    keys = ("hit_links", "splits", "cross_edges", "exact", "exact_page", "pages")
    return {
        "known_objects": role["objects"],
        "role_counts": dict(zip(role["roles"], role["support"])),
        "role_confusion": role["joint"],
        "shape_training_pairs": role["aux"],
        "shape_training_types": role["aux_types"],
        "pig_controls": {
            name: {k: row[k] for k in ("boar", "sow", "tied")}
            for name, row in pig["controls"].items()
        },
        "order": {label: {k: order[key][k] for k in keys}
                  for label, key in [("earlier", "v22"), ("current", "v23")]},
        "rankings": {
            "reviewed": len(rank["ranked"]),
            "review_positions_moved": rank["counts"]["moved"],
            "passages": sum(row["rows"] for row in changes.values()),
            "passages_moved": sum(row["moved"] for row in changes.values()),
            "higher": rank["archive"]["higher"],
            "lower": rank["archive"]["lower"],
        }
    }


def verify():
    data = json.loads(OUTPUT.read_text(encoding="utf8"))
    rows = data["role_confusion"]
    require([sum(r) for r in rows] == list(data["role_counts"].values()), "Control support")
    require(sum(map(sum, rows)) == 826 and sum(r[i] for i, r in enumerate(rows)) == 755, "Role test")
    for name, hits in (("paired", 13), ("drawing", 14), ("rubbing", 8)):
        item = data["pig_controls"][name]
        require(item["boar"] + item["sow"] == hits and not item["tied"], name)
    old, new = data["order"]["earlier"], data["order"]["current"]
    require(old["pages"] == new["pages"] == 994, "Rubbing count")
    require(new["splits"] == old["splits"] - 1 == 224, "Splits")
    require(new["hit_links"] == old["hit_links"] + 1 == 4745, "Recovered link")
    require(new["cross_edges"] == old["cross_edges"] == 92, "Crossings")
    rank = data["rankings"]
    require(rank["passages"] == 17150 and rank["passages_moved"] == 614, "Archive ranks")
    require(rank["reviewed"] == 196 and rank["review_positions_moved"] == 0, "Review ranks")
    article = (ROOT / "docs/animal-review.md").read_text(encoding="utf8")
    for phrase in ("13 of 16", "755", "826", "614", "4,745"):
        require(phrase in article, "Missing milestone result " + phrase)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reports", type=Path)
    parser.add_argument("--write", action="store_true", help="Regenerate this milestone only")
    args = parser.parse_args()
    snapshot = collect(args.reports)
    if args.write:
        OUTPUT.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf8")
    require(snapshot == json.loads(OUTPUT.read_text(encoding="utf8")), "Mismatch with local archive")
    verify()
    print("The milestone matches the archive reports.")
