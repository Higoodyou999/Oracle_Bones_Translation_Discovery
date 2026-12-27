"""Cross-check the count-only audit with the earlier per-word release."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def check():
    def require(ok, label):
        if not ok:
            raise ValueError("Reading audit · " + label)

    a = json.loads((RESULTS / "V6-reading-audit.json").read_text(encoding="utf8"))
    past = json.loads((RESULTS / "V6-eight-bones.json").read_text(encoding="utf8"))
    trials = past["trials"]
    rows = [dict(zip(trials["fields"], values)) for values in trials["rows"]]
    difficult = [row for row in rows if row["different_form"] and row["unseen_visual"]]
    old = a["eight"]
    require(old["inLanguageFit"] == old["n"] == len(difficult) == 24, "earlier panel")
    for key, col in [("vision", "image_ranks"), ("context", "sentence_ranks_after_prior_correction"),
                     ("joint", "combined_ranks")]:
        require(old[key] == sum(row[col][-1] == 1 for row in difficult), col)
    require(old["accepted"] == sum(row["screens_passed"] for row in difficult), "earlier screen")

    text = a["reader"]
    groups = text["groups"]
    require(sum(groups.values()) == text["rows"] == 17150, "inventory")
    require(text["stock"] == sum(groups[k] for k in ("formula", "general", "dateOnly", "order")), "templates")
    require(sum(text["top100"]["byKind"].values()) == 100, "first page")
    n = text["fiveOrMore"]
    require(n["richOld"] - n["richByPosition"] == n["richIncludesShort"] == 279, "length")
    vision = a["vision"]
    require(vision["seeds"] == 3 * vision["full"]["n"], "visual queries")
    for k in ["otherForm", "otherSources", "otherFormNewPool"]:
        pair = vision[k]
        first, second = pair["sameWordsAllForms"], pair["restricted"]
        require(first["n"] == second["n"], k)
        require(first["image"] - second["image"] == pair["lost"] - pair["gained"], k)
        require(second["allFive"] <= second["enough"] <= second["n"], k)
    lang = a["grammar"]
    for k in ("n", "first", "top5", "absent", "lookup"):
        require(lang["everyToken"][k] == lang["single"][k] + lang["compoundPart"][k], k)
        require(lang["hard"][k] == lang["HDHard"][k] + lang["HHard"][k], k)
        subsets = ("hardFrequent", "hardCommon", "hardRare", "hardMissing")
        require(lang["hard"][k] == sum(lang[s][k] for s in subsets), k)
    for row in lang.values():
        if "lookup" in row:
            require(row["first"] - row["lookup"] == row["gains"] - row["losses"], "paired baseline")
            require(row["agreedRight"] <= row["agreement"] <= row["n"], "agreement")
    for test in a["calendar"]["hypothetical"].values():
        require(sum(test["acrossDates"].values()) == 60, "hypothetical date count")
    candidates = a["unresolved"]
    require(candidates["unlabelled"] + candidates["labelled"] == candidates["sameGroup"], "picture groups")
    require(candidates["longEnough"] == candidates["accepted"] == 0, "no promotion")
    notebook = ROOT / "notebooks" / "22-reading-audit.ipynb"
    require(a["notebook"] == 22 and notebook.is_file(), "notebook")


if __name__ == "__main__":
    check()
    print("Checked the reading audit and earlier per-word scores.")
