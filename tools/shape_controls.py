"""Check the local reader's published known-sign comparisons using standard Python."""
import argparse
import json
import math
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
COUNTS = RESULTS / "shape-controls.json"
COVERAGE = RESULTS / "shape-coverage.json"
SETS = ("held", "additional")
COHORTS = ("fitted", "withheld", "absent")
STAGES = ("stable", "survive", "strict")


def require(statement, label):
    if not statement:
        raise ValueError(label)


def safe_data(group):
    # Only aggregates belong here. No routes to local material or individual records.
    if isinstance(group, dict):
        for key, v in group.items():
            require(key not in {"path", "id", "image", "plate", "file", "occurrence", "positionsById"}, key)
            safe_data(key)
            safe_data(v)
    elif isinstance(group, list):
        for v in group:
            safe_data(v)
    elif isinstance(group, str):
        require(len(group) <= 64 and not any(x in group for x in (":", "/", "\\", "\n")), "Metadata")
    else:
        require(type(group) in (int, float) and math.isfinite(group) and group >= 0, "Nonnegative number")


def counters(d):
    require(all(type(v) is int and v >= 0 for v in d), "Counts must be nonnegative integers")


def validate_recognition(r, drop, exposure):
    require(r["gallery"] == 472 and r["references"] == 21485 and r["development"] == 14213, "Gallery")
    require(r["weights"] == [.18, .24], "Frozen development choices")
    require(set(r["rounds"]) == set(drop) == set(r["control"]) == set(exposure["counts"]) == set(SETS),
            "Disjoint test populations")
    for name in SETS:
        q, control = r["rounds"][name], r["control"][name]
        split = exposure["counts"][name]
        counters([v for k, v in q.items() if k != "first"] + q["first"])
        require(set(split) == set(COHORTS), "Coverage strata")
        n, eligible = q["rows"], q["available"]
        require(0 < eligible <= n and q["groups"] <= n, "Available targets")
        require(sum(q[k] for k in ("better", "worse", "tied")) == q["groups"], "Paired groups")
        require(sum(q[k] for k in ("gained", "lost", "together", "neither")) == n, "Paired signs")
        require(q["first"][0] == q["lost"] + q["together"] and
                q["first"][2] == q["gained"] + q["together"], "Direction of paired changes")
        require(q["gained"] >= q["better"] and q["lost"] >= q["worse"], "Excess changed groups")
        require(eligible == control["fittedCount"] + control["unfittedCount"], "Exposure partition")
        require(control["fittedCount"] == split["fitted"]["queries"] and
                control["unfittedCount"] == split["withheld"]["queries"], "Coverage denominators")
        require(split["fitted"]["hits"] == control["familiar"] and
                split["withheld"]["hits"] == control["unfitted"], "Coverage numerators")
        require(split["absent"]["queries"] == n - eligible and split["absent"]["hits"] == [0, 0, 0],
                "Impossible hits without a reference")
        require(q["first"] == [sum(z["hits"][j] for z in split.values()) for j in range(3)], "Three rounds")
        require(q["gained"] == sum(z["gains"] for z in split.values()) and
                q["lost"] == sum(z["losses"] for z in split.values()), "Changes by exposure")
        require(drop[name]["n"] == n and drop[name]["inGallery"] == eligible, "Deletion population")
        require(set(control["competitors"]) == {"叀", "歲", "尞"}, "Named competitors")
        for word, rounds in control["competitors"].items():
            require(len(rounds) == 3 and len({v["total"] for v in rounds}) == 1, "Comparable denominators")
            for v in rounds:
                counters(v.values())
                require(v["total"] + v["negative"] == n, word)
                require(v["right"] <= v["total"] and v["false"] <= v["negative"], word)
                require(v["mistakes"] <= v["false"] and v["passed"] <= v["right"] + v["mistakes"],
                        "Margins on selected words")
        for cat, z in split.items():
            counters(z["hits"] + [z[k] for k in ("gains", "losses", "queries", "labels")])
            require(len(z["hits"]) == 3 and max(z["hits"]) <= z["queries"], "First choices")
            require(z["hits"][2] - z["hits"][0] == z["gains"] - z["losses"], "Paired exposure")
            require(z["gains"] <= z["hits"][2] and z["losses"] <= z["hits"][0], "Possible changes")
            require(0 < z["labels"] <= z["queries"], "Target vocabulary")
            old = None
            require(set(z["stages"]) == set(STAGES), "Filtering stages")
            for stage in STAGES:
                t = z["stages"][stage]
                counters(t.values())
                require(t["hits"] <= z["hits"][2] and t["errors"] <= z["queries"] - z["hits"][2],
                        "Filtered matches")
                require(t["distinctLabels"] <= min(z["labels"], t["hits"]), "Distinct correct matches")
                require(t["hiddenErrors"] <= (0 if cat == "absent" else z["queries"]), "Hidden answer")
                if old is not None:
                    require(all(old[k] >= t[k] for k in t), "Later checks cannot add passes")
                old = t
        require(set(drop[name]["stages"]) == set(STAGES), "Three source checks")
        for stage in STAGES:
            a = drop[name]["stages"][stage]
            counters(a.values())
            for source, dest in (("hits", "correct"), ("errors", "wrong"), ("hiddenErrors", "forced")):
                require(sum(g["stages"][stage][source] for g in split.values()) == a[dest], "Exposure rollup")
            require(a["missing"] == split["absent"]["stages"][stage]["errors"], "Natural missing answers")
            require(a["correct"] + a["wrong"] == a["passed"] and
                    a["groups"] <= min(q["groups"], a["passed"]), "Filtered totals")
    groups = sum(z["groups"] for z in r["rounds"].values())
    sample = r["sampling"]
    require(sample["groups"] == groups == 3407 and sample["draws"] == 4096 and sample["seed"] == 771947,
            "Group resampling")
    gain = sum(v["gained"] - v["lost"] for v in r["rounds"].values())
    n = sum(v["rows"] for v in r["rounds"].values())
    lo, hi = sample["difference"]
    require(0 < lo <= gain / n <= hi < 1, "Descriptive interval")
    labels = exposure["strictLabels"]
    counters(labels.values())
    require(len(labels) == 14 and all(len(k) == 1 and v > 0 for k, v in labels.items()), "Label inventory")
    require(sum(labels.values()) == sum(v["stages"]["strict"]["correct"] for v in drop.values()),
            "Coverage of strict matches")


def validate_transfer(r, narrow):
    books = r["external"]
    require(set(books) == {"H", "Y", "HY"}, "Transfer collections")
    for values in books.values():
        require(len(values) == 3, "Transfer stages")
        for mode in ("n", "available", "aliasAvailable"):
            require(len({v[mode] for v in values}) == 1, "Transfer denominator")
        for a in values:
            counters(a.values())
            require(a["success"] <= a["available"] <= a["aliasAvailable"] <= a["n"] and
                    a["success"] <= a["aliasSuccess"] <= a["aliasAvailable"], "Literal and alias counts")
    for x, y, z in zip(books["H"], books["Y"], books["HY"]):
        require(all(x[k] + y[k] == z[k] for k in z), "H and Y total")
    require(narrow["selected"] == "broad", "Frozen specialist")
    require(set(narrow["counts"]) == {"held", "additional", "sharedTest"}, "Specialist populations")
    for method, a in narrow["usage"].items():
        n = a["drawings"]
        require(a["n"] == sum(n.values()), "Images used")
        require(0 <= a["negativeLocal"] <= n["O"] and 0 <= a["negativeShared"] <= n["L"] + n["X"],
                "Negative examples")
    for v in narrow["counts"].values():
        require(set(v) == {"local", *narrow["usage"]}, "Specialists")
        for field in ("main", "other"):
            require(len({z[field][1] for z in v.values()}) == 1, "Comparable specialist sets")
            for z in v.values():
                counters(z[field])
                require(z[field][0] <= z[field][1], "Specialist count")
        for z in v.values():
            require(set(z["flagged"]) == {"未", "尞"}, "Main classes")
            for hits, errors in z["flagged"].values():
                counters([hits, errors])
                require(hits <= z["main"][0] and errors <= z["main"][1] + z["other"][1], "Class totals")


def validate_context(words, case):
    require(set(words) == {"leaveGroup", "leaveArea"}, "Independent tests")
    for task in words.values():
        previous = None
        require(task["queries"] == 6896 and task["formulas"] == 6115, "Queries")
        require(set(task["levels"]) == {"2", "3", "5", "8", "10"}, "Group minima")
        for m in sorted(task["levels"], key=int):
            a = task["levels"][m]
            counters(a.values())
            require(a["correct"] + a["failed"] == a["unanimous"] <= a["enough"] <= task["queries"],
                    "Formula agreement")
            require(a["supportedCorrect"] <= a["correct"] and
                    a["supportedCorrect"] <= a["supportedTotal"] <= a["unanimous"], "Support")
            require(a["groups"] <= a["unanimous"] and a["formulas"] <= a["unanimous"], "Formula diversity")
            if previous is not None:
                require(all(a[k] <= previous[k] for k in ("correct", "enough", "unanimous", "formulas")),
                        "Nested formula tests")
            previous = a
    require(case["positions"] == 9 and case["topics"] == ["叀", "早", "歲", "尞"], "Nine forms")
    require(case["candidateRanks"] == [8, 1, 81, 334], "H32673 order")
    for k in ("firstBefore", "firstAfter", "afterWithdrawal"):
        counters(case[k].values())
        require(sum(case[k].values()) == case["positions"], "Nine positions per comparison")
    require(case["firstBefore"].get("叀") == 9 and "叀" not in case["firstAfter"], "Shape counterexample")
    require(case["firstAfter"].get("早") == 6 and "早" not in case["afterWithdrawal"], "Source dependence")
    require(case["referencesEarly"] == [17, 8], "Early reference pool")
    targets = case["formula"]
    require((targets["rows"], targets["linked"], targets["withoutArea"], targets["distinct"]["case"]) ==
            (11, 10, 8, 1), "Repeated role")
    require(targets["answer"] == targets["answerWithoutArea"] == "歲", "Frame comparison")
    require(case["recipient"] == {"伐": 4, "歲": 1, "尞": 1, "匚": 1}, "Shorter frame")
    for a in case["lowerExamples"].values():
        require(a["groupsAbove"] <= min(a["groups"], a["passCount"]) and
                a["passCount"] <= a["total"] and a["peak"] <= 1, "Lower-part controls")


def cohort(exposure, part="all"):
    if part not in ("all", *COHORTS):
        raise ValueError("Unknown training stratum")
    vals = [sample[tag] for sample in exposure["counts"].values()
            for tag in COHORTS if part in ("all", tag)]
    return {
        "queries": sum(z["queries"] for z in vals),
        "hits": [sum(z["hits"][j] for z in vals) for j in range(3)],
        "gains": sum(z["gains"] for z in vals),
        "losses": sum(z["losses"] for z in vals),
        "stages": {step: {k: sum(z["stages"][step][k] for z in vals)
                          for k in ("hits", "errors", "hiddenErrors")} for step in STAGES},
    }


def validate(d, e):
    safe_data(d)
    safe_data(e)
    require(d["stage"] == e["status"] == "V7.8", "Patch")
    require(d["changedReadings"] == d["confirmed"] == e["edits"] == 0, "Readings")
    validate_recognition(d["recognition"], d["deletion"], e)
    validate_transfer(d["recognition"], d["narrow"])
    validate_context(d["wording"], d["inspection"])
    screen = d["screen"]
    require(screen["positions"] == screen["unassigned"] == 1913 and
            screen["eligible"] + screen["blank"] + screen["duplicate"] == screen["positions"], "Inputs")
    require(screen["linked"] == 1324 and screen["headings"] == d["recognition"]["gallery"], "Source groups")
    require(screen["eligible"] >= screen["unchanged"] >= screen["both"] >= screen["strict"], "Filtering")
    require(screen["threshold"] == 0.17650961875915527, "Development margin")
    require([screen[k] for k in ("blank", "duplicate", "unchanged", "both", "strict")] == [3, 0, 822, 145, 0],
            "Reader counts")
    require(all(screen[k] == 0 for k in ("accepted", "independentVotes", "corrections", "groups")),
            "No automatic translation")
    require(cohort(e)["hits"] == [18168, 18994, 19638] and cohort(e)["queries"] == 26679, "Combined hits")
    require(cohort(e, "withheld")["hits"] == [5104, 5520, 5882] and
            cohort(e, "withheld")["stages"]["strict"]["hits"] == 71, "Withheld results")
    require(cohort(e)["stages"]["strict"] == {"hits": 431, "errors": 0, "hiddenErrors": 2},
            "Correct heading removed")


def verify_files():
    pair = [json.loads(p.read_bytes()) for p in (COUNTS, COVERAGE)]
    validate(*pair)
    return pair


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=("all", *COHORTS), default="all")
    args = parser.parse_args()
    d, exposure = verify_files()
    result = cohort(exposure, args.family)
    n = result["queries"]
    print(f"{args.family} targets, {n:,} queries")
    for name, correct in zip(("Paired images", "Add enclosures", "Add branches"), result["hits"]):
        print(f"{name:<19} {correct:7,} / {n:,}    {correct / n:6.2%}")
    print(f"Gains {result['gains']:,}   Losses {result['losses']:,}")
    available = n - (cohort(exposure, "absent")["queries"] if args.family in ("all", "absent") else 0)
    print("Check                Hits      Errors      False passes with answer removed")
    for stage in STAGES:
        s = result["stages"][stage]
        text = f"{s['hiddenErrors']:,} / {available:,}" if available else "not applicable"
        print(f"{stage:<18} {s['hits']:6,}   {s['errors']:8,}      {text}")
    view = d["screen"]
    print(f"Unassigned positions passing all image checks   {view['strict']} / {view['positions']:,}")


if __name__ == "__main__":
    main()
