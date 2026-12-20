"""Build the small, aggregate V3 Patch 5 record from a local archive's inscription reports."""

import argparse
import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "results"
KEYS = ("hit_links", "true_links", "splits", "placed_neighbors", "cross_edges",
        "exact", "sequences", "exact_page", "multi_hit_links")


RELEASES = json.loads((OUT / "releases.json").read_text(encoding="utf8"))


def select(obj, *keys):
    return {key: obj[key] for key in keys}


def aggregate(reports):
    def load(name):
        return json.loads((reports / (name + ".json")).read_text(encoding="utf-8"))

    # The V2 Patch 3 side-by-side audit first reports V2 Patch 2's number of splits.
    audit = {i: load(f"vision{i}") for i in range(11, 23)}
    versions = {10: audit[11]["previous"], 11: audit[11]["current"], 12: audit[12]["learned"]}
    versions.update({i: audit[i][f"v{i}"] for i in range(13, 23)})
    rows = [{"archive_run": i, "release": RELEASES[str(i)]["name"], **select(row, *KEYS)} for i, row in versions.items()]
    test = load("meaning20-known")
    pipeline = load("meaning20-pipeline")
    cases = load("meaning20-results")
    review = load("ranks22")
    bench = audit[22]["v22"]
    order = select(bench, "pages", "pages_with_links", "targets", "matched", "predictions",
                   "fp", "known", "joint", "faint_known", "faint_joint", "multi_pages",
                   "multi_exact_page", "multi_splits", "multi_true_links")
    # Count forms and coverage locally. No form IDs, tokens or transcriptions are exported.
    with (reports / "unmapped-forms-v20.csv").open(encoding="utf-8-sig", newline="") as stream:
        forms = list(csv.DictReader(stream))
    if len(forms) != cases["forms"] or sum(int(f["positions_with_leads"]) for f in forms) != cases["assigned"]:
        raise ValueError("Inconsistent V3 Patch 3 form counts")
    groups = load("meaning19-results")
    checks = {}
    for label in ("known", "heldtype"):
        section = test[label]
        checks[label] = {
            "category_supplied": select(section["eligible"], "n", "correct", "common"),
            "animal_use": {"cases": sum(v[0] for v in section["animal"].values()),
                           "matched": sum(v[1] for v in section["animal"].values())},
        }
    joint = load("joint5-known")["metrics"]["full"]
    ranks = load("comparison22")["ranking"]
    study22 = load("offering22-results")
    test22 = load("offering22-known")
    grammar = load("grammar22")
    changed = audit[22]["change"]
    transfer = load("transfer21-known")
    profile = load("profile21-known")
    study = load("recurring21")
    dictionary = load("dictionary21")
    cohorts = ["all", "noncalendar", "retained", "noncalendar_retained",
               "held_class_represented", "held_class_absent", "animals"]
    metrics = ["n", "correct", "forms", "accuracy", "mean_by_form", "macro_f1"]
    # Only aggregate numbers are permitted in this public-facing record.
    def counts(values):
        if not all(type(v) is int and v >= 0 for v in values.values()):
            raise ValueError("Expected aggregate counts")
        return values

    return rows, {
        "release": "V3 Patch 5",
        "offerings22": {
            **select(test22, "train", "dev", "test", "objects", "excluded_objects"),
            "controls": {
                split: {model: select(test22[split][model], "n", "hits", "confusion")
                        for model in ("joint", "shape", "context", "animal_kind")}
                for split in ("ordinary", "held", "held_new_frame", "HD")
            },
            "grammar": {sample: [counts(row) for row in grammar[sample]] for sample in ("known", "targets")},
            "path_check": {k: counts(v) for k, v in load("offering22-paths").items()},
            "occurrences": study22["occurrences"],
            "target_objects": study22["objects"],
            "editorial": counts(study22["editorial"]),
            "forms": [select(case, "objects", "winners", "stable") for case in study22["forms"]],
        },
        "transfer21": {
            "arithmetic": {key: select(transfer[key], *metrics)
                           for key in ("frequency", "local", "other_bones", "combined")},
            "profile": {key: select(profile[key]["combined"], *metrics) for key in cohorts},
            "multisense_types": profile["multisense_types"],
            "forms": study["forms"],
            "positions": study["occurrences"],
            "objects": study["unique_objects"],
            "decisions": counts(study["cases"]),
            "form_status": counts(study["status"]),
            "path_sensitivity": counts(study["path"]),
        },
        "dictionary21": {
            **select(dictionary, "entries", "occurrences", "objects"),
            "categories": counts(dictionary["groups"]),
            "updated_fragments": sum(g.get("dated_fragments", 0) for g in load("comparison21")["ranking"].values()),
        },
        "rubbings": order,
        "link_changes": {k: changed.get(k, 0) for k in
                         ("reunited", "introduced_splits", "added_correct", "removed_correct",
                          "added_crossing", "removed_crossing", "changed_pages", "added_nonadjacent",
                          "removed_unscorable", "added_unscorable")},
        "joint5_masked": select(joint["after"], "n", "correct", "top3"),
        "meaning": {
            "unresolved": groups["total"],
            "open": groups["tier"]["0"],
            "category_only": cases["levels"]["0"],
            "narrower": cases["specific"],
            "wording": cases["levels"]["1"],
            "calendar": cases["levels"]["2"],
            "adjacent_calendar": cases["paired_calendar"],
            "animal": cases["levels"]["3"],
            "with_form_id": cases["assigned"],
            "forms": cases["forms"],
            "forms_with_leads_on_multiple_objects": sum(int(f["bones_with_leads"]) > 1 for f in forms),
            "without_reviewed_spelling": cases["without_exact"],
        },
        "controls": checks,
        "inferred_category_withheld_types": {
            key: select(pipeline[key], "cases", "matched")
            for key in ("all", "calendar", "wording", "controls", "control_emitted")
        },
        "rankings": {
            "proposals": len(review["ranked"]),
            "proposal_changes": select(review["counts"], "moved", "score_changed",
                                       "specific_adjusted", "order_points_changed", "repeated",
                                       "reviewed22", "conflicts22"),
            "passages": sum(v["rows"] for v in ranks.values()),
            "passages_moved": sum(v["moved"] for v in ranks.values()),
            "passage_changes": select(review["archive"], "higher", "lower"),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reports", type=Path, help="Local reports/inscriptions directory")
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    rows, summary = aggregate(args.reports)
    path = OUT / "reading-order.csv"
    summary_path = OUT / "summary.json"
    if args.check:
        with path.open(encoding="utf-8", newline="") as f:
            published = [{k: v if k == "release" else int(v) for k, v in row.items()} for row in csv.DictReader(f)]
        if published != rows or json.loads(summary_path.read_text(encoding="utf-8")) != summary:
            raise SystemExit("Aggregate snapshot differs from local reports.")
        print("All published aggregates match the V3 Patch 5 source reports.")
        return
    OUT.mkdir(exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
