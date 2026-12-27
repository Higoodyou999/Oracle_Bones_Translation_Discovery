"""Check the aggregate rare-reading comparisons and the decision to keep H4493 open."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_histogram(panel, key, count):
    rows = panel[key]
    groups = sum(r[count] for r in rows)
    positions = sum(r["size"] * r[count] for r in rows)
    gains = sum(r["gain"] * r[count] for r in rows)
    losses = sum(r["loss"] * r[count] for r in rows)
    observed = panel["rareChange"]
    require(positions == panel["rare"], "Rare positions")
    require((gains, losses) == (observed["gains"], observed["losses"]), "Rare gains and losses")
    require(all(0 <= r["gain"] + r["loss"] <= r["size"] for r in rows), "Block sizes")
    if count == "groups":
        require(groups == observed["groups"], "Original source groups")
    else:
        require(groups == panel["reuse"]["all"]["blocks"], "Connected groups")
        require(max(r["size"] for r in rows) == panel["reuse"]["all"]["largest"], "Largest set")


def check():
    path = ROOT / "results" / "V6-rare-readings.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    require(data["release"] == "V6" and data["public_notebooks"] == 25, "Study number")
    require((ROOT / "notebooks" / "25-rare-readings.ipynb").is_file(), "Missing notebook")
    require(data["new_translations"] == data["rank_promotions"] == 0, "Unsupported promotion")
    vocab = data["vocabulary"]
    require(vocab["current"] == vocab["previous"] + vocab["added"] == 841, "Vocabulary")
    sizes = data["splits"]
    for j in (0, 1):
        total = sizes["secondStageFit"][j] + sizes["secondStageSelection"][j]
        require(total == sizes["development"][j], "Development split")
    for name in ("main", "transfer"):
        panel = data[name]
        check_histogram(panel, "rareGroupHistogram", "groups")
        check_histogram(panel, "linkedHistogram", "blocks")
        a, b = (panel["models"][m] for m in ("base", "together"))
        changes = panel["rareChange"]
        require(b["rare"] - a["rare"] == changes["gains"] - changes["losses"], "Net change")
        require(b["rare"] == panel["reuse"]["all"]["rare"], "Retrieval counts")
        require(b["rareIncorrect"] == a["rareIncorrect"], "Original false calls")
        require(panel["reuse"]["opposite"]["rare"] + 1 == panel["models"]["quiet"]["rare"],
                "Other-collection comparison")
    gap = data["gapTest"]
    parts = list(gap["panels"].values())
    require(sum(p["groups"] for p in parts) == gap["groups"] == 1153, "Other source groups")
    require(sum(p["n"] for p in parts) == gap["positions"] == 8171, "Passages with gaps")
    require(sum(p["rare"] for p in parts) == 371, "Rare targets near gaps")
    require(gap["designLockedBeforeScores"] and not gap["replacement"], "Decision protocol")
    require(all(not test["passed"] for test in gap["predefinedGate"].values()), "Decision status")

    def total(method, key):
        return sum(p["models"][method][key] for p in parts)

    for arm, test in gap["predefinedGate"].items():
        conditions = {
            "rare": total(arm, "recovered") > total("base", "recovered"),
            "overall": total(arm, "all") >= total("base", "all"),
            "errors": total(arm, "wrongRare") <= total("base", "wrongRare"),
            "novel": total(arm, "newHits") >= total("base", "newHits"),
            "individual": all(p["models"][arm]["recovered"] >= p["models"]["base"]["recovered"]
                              for p in parts),
        }
        require(conditions == test["criteria"] and all(conditions.values()) == test["passed"],
                "Qualification for " + arm)
    require(total("together", "all") == 7500 and total("together", "recovered") == 270, "Joint hits")
    require(total("together", "wrongRare") - total("base", "wrongRare") == 12, "Error increase")
    require(total("together", "pairHits") == 28 and total("grammar", "pairHits") == 2, "Focal labels")
    require(sum(p["strict"]["all"]["n"] for p in parts) == 533, "Strict coverage")
    require(all(p["strict"][k]["n"] == 0 for p in parts for k in ("rare", "new")), "Coverage limit")
    target = data["referenceChecks"]["H4493"]["comparisons"]
    for word, expected in (("yi", 26), ("liao", 57)):
        t = target[word]
        counts = list(map(sum, zip(t["strongerMain"], t["strongerWithGaps"])))
        require(counts == [expected, expected], "Visual reference test for " + word)
        require(t["joint"] == data["h4493"][word]["joint"], "Joint rank for " + word)
    paired = data["h4493"]["pairedGrammar"]
    require(paired["paired"]["liao"] < paired["paired"]["yi"], "Paired preference")
    require(paired["nameGap"]["liao"] > paired["nameGap"]["yi"], "Gap reversal")
    require(data["search"]["preliminary"] == data["screenAudit"]["n"] == 9, "Preliminary screen")
    require(data["screenAudit"]["partnersPass"] == data["search"]["strict"] == 0, "Independent support")
    print("Rare signs, shared images, gap tests and H4493 comparisons verified.")


if __name__ == "__main__":
    check()
