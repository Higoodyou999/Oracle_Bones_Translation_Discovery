"""Check published counts for image segmentation, grammar and modern meanings."""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check():
    def require(test, label):
        if not test:
            raise ValueError("Meaning checks · " + label)

    row = json.loads((ROOT / "results/V6-meaning-checks.json").read_text(encoding="utf8"))
    require(row["release"] == "V6" and row["public_notebooks"] == 24, "study identity")
    require(row["new_translations"] == row["rank_promotions"] == 0, "translation status")
    reader = row["reader"]
    require(reader["primary_passages"] == 17150 and reader["plates"] == 10077, "archive")
    require(reader["si_uses"] == 14 and reader["si_corrections"] == 13, "known readings")
    require(reader["prior_warnings"] + reader["added_warnings"] == 489, "margin alerts")

    pic = row["images"]
    panel = pic["panel"]
    for section in (panel, pic["transfer"]):
        for name, result in section.items():
            require(result["before"] + result["gained"] - result["lost"] == result["after"], name)
            require(result["gained"] + result["lost"] <= result["change"] <= result["n"], name)
    for key in ("n", "prior", "before", "after", "gained", "lost", "change"):
        total = sum(panel[part][key] for part in ("alone", "doubles", "triples"))
        require(panel["all"][key] == total, key)
    require(panel["all"]["n"] == 20774 and panel["all"]["after"] == 17466, "wider test")
    require(panel["outsideSingles"]["after"] == 0, "missing labels")
    require(panel["outsideSingles"]["stableWhole"] == 418, "shared wrong responses")
    require(pic["transfer"]["positive"]["after"] == 2, "held title")
    parts = pic["open"]
    require(sum(parts[k] for k in ("both", "earlier_only", "screened_only", "neither"))
            == parts["n"] == 1841, "unassigned image decisions")
    require(parts["earlier_only"] + parts["screened_only"] == 40, "changed divisions")

    margins = row["margins"]
    for sizes in margins["exclusions"].values():
        require(sizes["before"] - sizes["removed"] == sizes["after"], "sample size")
        require(sizes["retainedWarnings"] + sizes["same"] == sizes["after"], "matched control")
    runs = margins["runs"]
    for run in runs.values():
        for name, result in run.items():
            require(result["whole"] + result["wins"] - result["losses"] == result["exact"], name)
        for key in ("n", "exact", "whole", "wins", "losses", "edits"):
            require(sum(run[s][key] for s in ("single", "pairs", "triples"))
                    == run["primary"][key], "common panel " + key)
    for other, comparisons in margins["differences"].items():
        for key, pair in comparisons.items():
            delta = runs["broad"][key]["exact"] - runs[other][key]["exact"]
            require(runs["broad"][key]["n"] == runs[other][key]["n"] == pair["n"], key)
            require(delta == pair["gain"] == pair["wins"] - pair["losses"], "net gain")
            require(abs(100 * delta / pair["n"] - pair["pts"]) < 0.000051, "percentage points")
            require(pair["interval"][0] <= pair["pts"] <= pair["interval"][1], "paired interval")
    require(margins["differences"]["matched"]["primary"]["gain"] == -21, "overall effect")

    grammar = row["grammar"]
    require(grammar["si_targets"] == 1 and grammar["final_fit"] == 1935, "ambiguous target")
    for results in grammar["rows"].values():
        for case, result in results.items():
            baseline = grammar["rows"]["original"][case]
            require(baseline["n"] == result["n"] and baseline["groups"] == result["groups"], case)
            require(baseline["correct"] + result["wins"] - result["losses"]
                    == result["correct"], "role decisions")
            require(result["rightStable"] <= min(result["stable"], result["correct"]), "agreement")
            require(result["riteWrong"] <= result["rites"] <= result["n"], "false ritual calls")
    for key, group in grammar["comparison"].items():
        gold = grammar["rows"]["original"]["edition" if key == "edition" else "proxy"]
        for result in group.values():
            require(gold["correct"] + result["wins"] - result["losses"] == result["correct"],
                    "fixed input and weights")
    require(grammar["rows"]["both"]["edition"]["correct"] == 7, "edition checks")
    scan = row["search"]
    require(scan["long"][0] - sum(scan["excluded"].values()) == scan["kept"][0] == 343, "eligibility")
    require(scan["stables"] == [57, 42, 31, 30, 25, 26], "consistent examples")
    counts = scan["groups_per_pattern"]
    require(len(counts) == scan["distinct_code_role"], "code and role")
    require(sum(counts) == scan["distinct_code_role_group"], "collapsed evidence")
    require(Counter(counts) == {1: 25, 2: 3, 3: 1}, "evidence distribution")
    require(scan["longest_recurrence"][:4] == [20, 12, 3, 3], "repeated forecast")
    cells = json.loads((ROOT / "notebooks/24-meaning-checks.ipynb").read_text(encoding="utf8"))["cells"]
    code = [c for c in cells if c["cell_type"] == "code"]
    require([c["execution_count"] for c in code] == list(range(1, 9)), "saved results")
    require(all(c["outputs"] and all(o["output_type"] == "stream" and o["name"] == "stdout"
                                    for o in c["outputs"]) for c in code), "successful cells")
    print("Image, role and modern meaning checks passed.")


if __name__ == "__main__":
    check()
