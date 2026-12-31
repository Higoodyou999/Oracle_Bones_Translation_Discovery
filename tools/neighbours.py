"""Inspect the V7.8 project checks using aggregate counts. Standard library only."""
from pathlib import Path
import argparse
import json


DATA = Path(__file__).resolve().parents[1] / "results" / "V7.8.json"
TASKS = {"anchored": "paired", "exact": "allThree", "same": "queries"}
LABELS = {"center": "Target alone", "mean": "Equal mean", "stronger": "Shape rule",
          "local": "Local model", "shared": "With HUST images"}


def require(test, message):
    if not test:
        raise ValueError(message)


def count(x):
    return type(x) is int and x >= 0


def compare(d, task="anchored", include_missing=False):
    """Return (method, hits, denominator), keeping ties and never silently pooling banks."""
    if task not in TASKS:
        raise ValueError("Unsupported task")
    denom = d["queries"] if include_missing else d[TASKS[task]]
    return sorted(((k, row[task], denom) for k, row in d["methods"].items()),
                  key=lambda row: -row[1])


def paired_changes(expected, observed, transitions, total):
    """Check the paired table before reporting net gains. Count every query once."""
    both, gain, loss, neither = [transitions[k] for k in ("both", "gain", "loss", "neither")]
    require(all(map(count, (both, gain, loss, neither, total, expected, observed))), "Invalid count")
    require(total == both + gain + loss + neither, "Incomplete paired outcomes")
    require((both + loss, both + gain) == (expected, observed), "Paired margins differ")
    return gain - loss


def check_bank(d):
    require(0 < d["allThree"] <= d["paired"] <= d["central"] <= d["queries"], "Eligible queries")
    m = d["methods"]
    require(set(m) == set(LABELS), "Method list")
    for k, row in m.items():
        require(0 <= row["exact"] <= row["anchored"] <= row["same"] <= d["central"], k)
        require(row["exact"] <= d["allThree"] and row["anchored"] <= d["paired"], k + " coverage")
        z = row["groupsByNetChange"]
        require(len(z) == 3 and all(map(count, z)) and sum(z) == d["groups"], "Group totals")
        delta = paired_changes(row["anchored"], m["shared"]["anchored"],
                               row["withExtraImages"], d["queries"])
        require(z[0] <= row["withExtraImages"]["gain"] and
                z[1] <= row["withExtraImages"]["loss"], "Changed groups")
        if k == "shared":
            require(delta == z[0] == z[1] == 0 and row["withExtraImages"]["gain"] == 0,
                    "Self comparison")


def validate(d):
    require(d["version"] == "V7.8", "Version")
    for bank in ("primary", "reboxed"):
        check_bank(d[bank])
    require(d["primary"]["queries"] == d["reboxed"]["queries"] == 2366, "Same query set")
    require(d["primary"]["groups"] == d["reboxed"]["groups"] == 1252, "Same groups")
    require([compare(d["primary"], k)[0][0] for k in TASKS] == ["shared", "mean", "center"],
            "Task winners")
    for k, key in [("earlier", "held"), ("additional", "additional")]:
        r = d["removal"][key]
        for results in d[k].values():
            for band in ("all", "rare"):
                hit, total, present = results[band]
                require(0 <= hit <= present <= total <= r["sites"], "Sign coverage")
                require([total, present] == d[k]["drawing"][band][1:], "Unequal eligibility")
        require(r["right"] + r["wrong"] == r["sameHeadline"], "Initial agreement")
        require(r["stillRight"] + r["stillWrong"] == r["allAfter"], "Remaining agreement")
        require(r["right"] - r["stillRight"] == r["correctLost"], "Missed correct matches")
        require(r["wrong"] - r["stillWrong"] == r["incorrectLost"], "Removed wrong matches")
        require(r["correctLost"] + r["incorrectLost"] == r["lost"], "Loss totals")
    reader = d["reader"]
    for r in d["removal"].values():
        require(r["sameHeadline"] == r["allAfter"] + r["lost"] <= r["sites"], "Omission totals")
        require(0 <= r["noneAfter"] <= r["lost"] and r["singleObject"] <= r["sameHeadline"], "Subsets")
    require(reader["positions"] == d["peers"]["references"] == d["removal"]["open"]["sites"] == 1913,
            "Recorded positions")
    require(0 <= reader["one"] + reader["two"] <= reader["windows"] <= reader["positions"], "Windows")
    inv, pages = d["inventory"], d["pages"]
    require(inv["sheets"] + inv["shared"] == inv["files"], "File duplicates")
    require(inv["indexed"] + inv["noUsableRows"] == inv["sheets"], "Sheets with eligible boxes")
    require(0 < inv["usable"] <= inv["geometry"] <= inv["boxes"], "Usable positions")
    require(d["outside"]["sheets"] + sum(d["outside"]["removed"].values()) == inv["indexed"], "Exclusions")
    require(reader["linked"] <= reader["numbers"] <= reader["sheets"] <= d["outside"]["sheets"],
            "Related sheets")
    require(sum(pages["counters"].values()) == pages["pages"], "Page accounting")
    require(pages["translationVotes"] == pages["modelExamples"] == 0, "Reference use only")
    require(reader["newReadings"] == reader["changedTranslations"] == 0, "No automatic reading")


def verify_files():
    d = json.loads(DATA.read_bytes())
    validate(d)
    return d


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bank", choices=["primary", "reboxed"], default="primary")
    parser.add_argument("--task", choices=TASKS, default="anchored")
    parser.add_argument("--all-queries", action="store_true", help="Include missing references as misses")
    args = parser.parse_args()
    d = verify_files()
    bank = d[args.bank]
    print("V7.8", args.bank, args.task)
    for k, hit, total in compare(bank, args.task, args.all_queries):
        print(f"{LABELS[k]:<21} {hit:4d} / {total:4d}    {hit/total:6.1%}")
    if args.task == "anchored":
        c = bank["methods"]["local"]["withExtraImages"]
        print(f"With HUST compared with local training, {c['gain']} gains and {c['loss']} losses.")
    for label in ("held", "additional"):
        r = d["removal"][label]
        print(f"{label} after source removal, {r['stillWrong']} wrong out of {r['allAfter']} remaining agreements.")


if __name__ == "__main__":
    main()
