"""Reproduce the form, context and crop checks on the public counts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(ok, message):
    if not ok:
        raise ValueError(message)


def repeated(panel):
    """Spellings with the same surviving label on eight or more source groups."""
    return [sum(panel[method][8:]) for method in ("first", "paired", "accepted")]


def check():
    r = json.loads((ROOT / "results/V6-form-and-context.json").read_text(encoding="utf8"))
    prior = r["corrections"]
    verify(sum(row["direct"] for row in prior["prior"]) == 5, "Listed alternatives")
    for panels in prior["votes"].values():
        for panel in panels.values():
            for name in ("first", "paired", "accepted"):
                verify(sum(panel[name]) == panel["n"] and min(panel[name]) >= 0, "Histogram")
            first, pair, strict = repeated(panel)
            verify(strict <= pair <= first <= panel["n"], "Nested vote requirements")
    verify(repeated(prior["votes"]["primary"]["all"]) == [19, 9, 0], "Original removal")
    verify(repeated(prior["votes"]["direct"]["all"]) == [13, 4, 0], "Direct removal")
    verify(repeated(prior["votes"]["direct"]["long"]) == [5, 1, 0], "Long contexts")
    verify(prior["missing"]["direct"]["outOfBoth"] == [1172, 3], "Overlap check")
    verify(prior["frames"]["不其雨"]["groups"] == 51, "Repeated construction")

    study = r["transfer"]
    panels = study["panels"]
    dev = study["setup"]["tuning"]
    verify(dev["tune"] + dev["reserve"] == study["setup"]["dev"]["n"], "Development")
    verify(study["setup"]["epochs"] == [31, 31, 31, 18, 18], "Training")
    expected = {"all": (531, 233, 247), "variant": (413, 198, 206), "few": (118, 35, 41)}
    for name, values in expected.items():
        p = panels[name]
        verify((p["n"], p["first"]["image"], p["first"]["fused"]) == values, name)
    for name, p in [*panels.items(), ("challenge", study["challenge"])]:
        for key, v in p["changes"].items():
            new, old = key.split("_")
            verify(p["first"][new] - p["first"][old] == v["gain"] - v["loss"], key)
            low, high = v["interval"]
            verify(-1 <= low <= high <= 1 and v["gain"] + v["loss"] <= p["n"], name)
        for method, v in p["scores"].items():
            verify(0 <= v["right"] <= v["accepted"] <= p["n"], name)
            verify(v["right"] <= p["first"][method] <= v["top5"] <= p["n"], method)
    for key, value in panels["all"]["first"].items():
        verify(value == sum(panels[k]["first"][key] for k in ("variant", "few")), key)
    matched = study["matched"]
    verify(sum(matched["counts"]) == matched["n"] == 329, "Same queries")
    for pair in matched["methods"].values():
        verify(pair["same"] - pair["different"] == pair["gain"] - pair["loss"], "Paired change")
    verify(matched["methods"]["fused"] == dict(different=153, same=214, gain=89, loss=28), "Form")
    for k, q in study["checks"].items():
        verify(q["variants"] + q["rare"] == q["n"] and q["right"] <= q["accepted"], k)
    verify(study["checks"]["withoutNamedGroup"]["n"] == 469, "Prior notes")
    context = r["context"]
    pooled = context["pooled"]
    for mode, rows in pooled["all"].items():
        for method, values in rows.items():
            for k, n in values.items():
                verify(sum(pooled[s][mode][method][k] for s in ("cal", "audit")) == n, k)
            verify(0 <= values["correct"] <= values["accepted"] <= values["n"], method)
    verify(pooled["audit"]["present"]["guarded"] == dict(n=15, accepted=6, correct=6), "Action")
    verify(pooled["audit"]["absent"]["guarded"]["accepted"] == 1, "Omission error")

    markers = r["markers"]
    verify(sum(t["n"] for t in markers["full"].values()) == 553, "Marker examples")
    for condition, words, expected in [("tight", "牡牝", [14, 1]), ("neighbor", "牛羊", [345, 126])]:
        parts = markers[condition]
        for word, before in parts["before"].items():
            verify(before["n"] == parts["after"][word]["n"], "Matched boundary test")
        counts = [sum(parts[t][w]["correct"] for w in words) for t in ("before", "after")]
        verify(counts == expected, condition)
    for z in markers["H32318"]:
        verify(sum(z["shifts"]) == 7 and z["retained"] <= 7, "One position")
    side = markers["H32318"][1]
    verify(side["both"] == [1, 0] and side["retained"] == 0, "Boundary disagreement")
    for target in r["comparisons"].values():
        verify(not target["action"]["screen"] and not target.get("accepted", False), "Research")
        for ranks in target.get("ranks", {}).values():
            verify(len(ranks) == len(r["ranking"]) and min(ranks) >= 1 and max(ranks) <= 873, "Ranks")
    verify(r["confirmed"] == r["screen"]["actions"]["selected"] == 0, "Translation status")
    print("Verified form transfer, missing transcriptions, word context and crop controls.")


if __name__ == "__main__":
    check()
