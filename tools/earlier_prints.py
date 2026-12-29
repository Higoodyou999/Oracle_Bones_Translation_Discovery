"""Verify aggregate counts, case membership and the previous study boundary."""
import json
from pathlib import Path


def check():
    results = Path(__file__).resolve().parents[1] / "results"
    d = json.loads((results / "V6-earlier-prints.json").read_text(encoding="utf-8"))
    before = json.loads((results / "V6-missing-answers.json").read_text(encoding="utf-8"))
    assert before["pool"]["eligible"] == d["previous"]["all"]
    assert before["pool"]["long"] == d["previous"]["long"]
    assert d["discoveryClaims"] == d["sourceVotesAdded"] == 0

    editions = d["editions"]
    assert editions["known"]["ref"] == 14
    for k, n in d["combined"].items():
        assert n == editions["linked"][k] + editions["upper"][k], k
    combined = d["combined"]
    upper = d["upperCoverage"]
    assert upper["indexed"] - upper["outside"] == editions["upper"]["listed"]
    assert upper["searched"] == upper["indexed"] - upper["outside"] - upper["noAnchors"]
    assert editions["upper"]["ref"] == upper["searched"]
    assert [combined[k] for k in ("ref", "refPlaced", "refInspect")] == [49, 48, 42]
    assert combined["other"] == combined["ref"] * (d["settings"]["comparePages"] - 1)
    assert combined["otherInspect"] == 0
    for e in editions.values():
        assert 0 <= e["refInspect"] <= min(e["refPlaced"], e["refVisible"]) <= e["ref"]
        assert e["otherThree"] <= e["other"]

    books = d["books"]
    assert books["upperPages"] + books["lowerPages"] == 156
    for b in ("lower", "upper", "both"):
        k = books[b]
        assert 0 <= k["kept"] <= k["placed"] <= k["searched"] == 333
    for metric, overlap in [("placed", 2), ("kept", 0)]:
        assert books["lower"][metric] + books["upper"][metric] - books["both"][metric] == overlap
    assert (books["both"]["placed"], books["both"]["kept"], d["openObjects"]) == (33, 17, 16)
    a, b = d["sameSource"]
    assert a["source"] == b["source"] and a["near"] > b["near"] and not a["visible"] and b["visible"]
    assert d["examples"] == 8 and d["represented"] == 7

    check_set = d["control"]
    right = check_set["counts"]
    foil = check_set["control"]
    assert right["identical"] + right["compatible"] + right["different"] == right["single"]
    assert foil["changed"] + foil["sameWord"] == foil["single"]
    for panel, n in [(right, check_set["tested"]), (foil, check_set["foil"])]:
        assert sum(panel[k] for k in ("opaque", "single", "no frame", "several")) == n
    assert sum(d["flags"]["counts"].values()) == d["flags"]["n"] == d["previous"]["all"]["n"]
    assert sum(d["counts"][k] for k in ("prior", "debate", "caution")) == d["flags"]["counts"]["single"]
    after = d["summary"]["all"]
    assert sum(d["counts"].values()) + after["n"] == d["previous"]["all"]["n"]
    assert (after["n"], after["plates"], after["groups"]) == (320, 285, 270)
    for scope in d["summary"].values():
        assert 0 <= scope["different"] <= scope["eight"] <= scope["families"] <= scope["groups"]
        assert scope["exact"] == scope["five"] == 0
    assert d["summary"]["long"]["n"] == 233


if __name__ == "__main__":
    check()
    print("Verified two print volumes, catalogue controls and the review pool.")
