"""Rebuild the V7.10 source tests and paired changes using only public aggregates."""
from collections import Counter
from hashlib import sha256
from math import prod
from pathlib import Path
from random import Random
import json
from xml.etree import ElementTree as ET

RESULTS = Path(__file__).resolve().parents[1] / "results"
DATA = RESULTS / "shared-vote.json"
CHART = RESULTS / "shared-vote.svg"
DIGEST = "0fba9cd4bcc09792de72fb7249b12a5ca0111edd747f9424dcb544199262dbe2"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integers(a, low, high):
    return all(type(n) is int and low <= n <= high for n in a)


def objects(data):
    """Expand a multiplicity without splitting up the occurrences on an object."""
    seen = set()
    for row in data["ink"]:
        require(type(row) is list and len(row) == 5 and integers(row, 0, 4892), "Invalid object bin")
        count, neither, gain, loss, both = row
        cell = (neither, gain, loss, both)
        require(count and sum(cell) and cell not in seen, "Empty or repeated object bin")
        seen.add(cell)
        yield from [cell] * count


def ink_summary(data):
    rows = list(objects(data))
    n, gain, loss, common = map(sum, zip(*rows))
    total = n + gain + loss + common
    equal = sum((a[1]-a[2])/sum(a) for a in rows) / len(rows)
    return dict(objects=len(rows), positions=total, original=common + loss,
                blended=common + gain, gain=gain, loss=loss,
                equal_object_pp=100 * equal,
                delta_pp=100 * (gain-loss)/total)


def interval(data, draws=2000, seed=76195):
    """Resample complete objects and divide by the positions in that draw."""
    require(type(draws) is int and draws >= 40, "At least 40 resamples")
    rng = Random(seed)
    units = [(sum(a), a[1]-a[2]) for a in objects(data)]
    require(units, "No object groups")
    stats = []
    for _ in range(draws):
        size, net = map(sum, zip(*rng.choices(units, k=len(units))))
        stats.append(100 * net/size)
    stats.sort()
    lo = draws // 40
    return round(stats[lo], 3), round(stats[-1-lo], 3)


def triples(data, mode="present", first=False, rare=False, cross=False, repeat=None):
    """Count unique shared top-five guesses, optionally requiring later objects."""
    require(mode in {"present", "missing", "hidden"}, "Unknown answer condition")
    require(repeat is None or type(repeat) is int and 0 <= repeat <= 6, "Unknown follow-up")
    total = calls = right = 0
    seen = set()
    for row in data["triples"]:
        require(type(row) is list and len(row) == 10 and integers(row, -2, 7106),
                "Expected multiplicity, three flags and two groups of three outcomes")
        n, available, initial, small, call, passed, more, other, other_passed, extra = row
        key = tuple(row[1:])
        require(n > 0 and key not in seen, "Invalid or repeated outcome bin")
        seen.add(key)
        require(integers([available, initial, small, passed, other_passed], 0, 1), "Invalid flag")
        require(integers([call], 0, 1 + available) and integers([other], 0, 1), "Impossible success")
        require((more == -1) == (extra == -1), "Mismatched follow-up population")
        require(initial or more == -1, "Repeated follow-up per code")
        if not available:
            require((call, passed, more) == (other, other_passed, extra), "Missing answer cannot be removed")
        for a, b, c in [(call, passed, more), (other, other_passed, extra)]:
            require(b <= a and -2 <= c <= 6, "Invalid cross-check")
            require(c == -1 or (c == -2) == (a == 0), "Follow-up without a guess")
        if available != (mode != "missing") or (first and not initial) or (rare and not small):
            continue
        if mode == "hidden":
            call, passed, more = other, other_passed, extra
        if repeat is not None and more == -1:
            continue
        total += n
        if not call or (cross and not passed) or (repeat is not None and more < repeat):
            continue
        calls += n
        right += n * (call == 2)
    return total, calls, right


def select(data, score="combined", group="clear"):
    """Rank the 17 actions while retaining ranks against the complete vocabulary."""
    require(score in ("combined", "nearest", "wide", "context", "images"), "Unknown score")
    require(group in ("objects", "clear", "context"), "Unknown plate set")
    ids = [data["objects"].index(x) for x in data[group]]
    ordered = []
    for row in data["actions"]:
        ranks = [row[score][i] for i in ids if row[score][i]]
        require(ranks, "No eligible ranks")
        ordered.append((row["word"], sum(x <= 5 for x in ranks), max(ranks), prod(ranks)))
    # The original file preserves the catalogue order for exact ties.
    return sorted(ordered, key=lambda t: (-t[1], t[2], t[3]))


def stress(data):
    pos = [data["objects"].index(x) for x in data["clear"]]
    out = {}
    for trial in data["trials"]:
        arm = trial["arm"]
        require(arm not in out, "Repeated source condition")
        rank = trial["rank"]
        require(len(rank) == 9 and integers(rank, 1, trial["labels"]), "Invalid rank")
        require(len(trial["fixedImages"]) == 3 and integers(trial["fixedImages"], 1, 381),
                "Expected three fixed-library ranks")
        eligible = data["positions"]-data["missing"]-4*(arm == "ordinary1")
        require(trial["labels"] == 381 - (arm == "ordinary1"), "Vocabulary changed")
        require(trial["score"][1] == eligible and 0 <= trial["score"][0] <= eligible, "Known denominator")
        require(0 <= trial["known"] <= data["knownPrayer"] and 0 <= trial["falseTop"] <= data["positions"],
                "Known label count")
        out[arm] = (sum(x <= 5 for x in rank), [rank[j] for j in pos], trial["known"])
    return out


def validate(data):
    require(data["version"] == "V7.10" and data["accepted"] == data["passageChanges"] == 0,
            "Open readings must remain open")
    require((data["positions"], data["missing"], data["labels"], data["knownPrayer"]) ==
            (24260, 1203, 381, 49), "Sample sizes")
    require(len(set(data["objects"])) == len(data["objects"]) == 9, "One vote per object")
    require(data["clear"] == ["H30692", "H30940", "H32673"], "Image-selected group")
    require(len(set(data["context"])) == len(data["context"]) == 7 and
            set(data["clear"]) <= set(data["context"]) <= set(data["objects"]), "Language sample")
    require(len(data["actions"]) == len({a["word"] for a in data["actions"]}) == 17, "Action set")
    for a in data["actions"]:
        for key in ("images", "context", "combined", "nearest", "wide"):
            row = a[key]
            require(len(row) == 9 and integers(row, 0 if key == "context" else 1, 381), "Bad action rank")
            if key == "context":
                require([h for h, n in zip(data["objects"], row) if n] == data["context"],
                        "Missing text needs a zero rank")
    for k in ("images", "context", "combined", "nearest", "wide"):
        for col in zip(*(a[k] for a in data["actions"])):
            require(max(col) == 0 or len(set(col)) == 17, "Duplicate rank")
    base = select(data)
    require([r[:2] for r in base[:4]] == [("禱", 3), ("尞", 2), ("求", 1), ("告", 0)], "Action order")
    by_arm = stress(data)
    require(list(by_arm) == ["original", "nearest", "all_nine", "plus_frame", "parallel1", "parallel2",
                              "parallel3", "ordinary1", "ordinary2", "ordinary3"], "Source arms")
    require([x["removed"] for x in data["trials"]] == [0, 8, 14, 27] + [8]*6, "Source units")
    proposal = next(a for a in data["actions"] if a["word"] == "禱")
    for trial, key in zip(data["trials"], ("combined", "nearest", "wide")):
        require(proposal[key] == trial["rank"], "Inconsistent source ranks")
    require(list(by_arm.values())[:3] == [(7, [4, 1, 5], 42), (4, [6, 1, 7], 42), (1, [7, 2, 8], 41)],
            "Source dependence")
    require(data["example"] == {"hidden":"大", "wrong":"禱", "ranks":[4,5,1]}, "False shared proposal")
    require([triples(data, m) for m in ("present", "missing", "hidden")] ==
            [(6904, 3462, 3363), (202, 33, 0), (6904, 1808, 0)], "All triples")
    require(triples(data, first=True) == (332, 149, 131), "First group per code")
    require(triples(data, rare=True) == (84, 33, 22), "Rare labels")
    require(triples(data, "hidden", cross=True) == (6904, 173, 0), "Hidden answer check")
    require(triples(data, repeat=6) == (248, 49, 49), "All nine when present")
    require(triples(data, "hidden", repeat=6) == (248, 7, 0), "All nine after removal")
    require(triples(data, "hidden", cross=True, repeat=6) == (248, 3, 0), "Image plus grammar check")
    cases = data["illustrations"]
    require([(z["correct"], z["suggestion"]) for z in cases] ==
            [("月", "夕"), ("雨", "牢"), ("好", "妌")], "Three counterexamples")
    for z in cases:
        for field in ("original", "images", "context", "combined"):
            require(len(z[field]) == 9 and integers(z[field], 1, 381 if field == "original" else 380),
                    "Counterexample size")
        require(max(z["combined"]) <= 5 and max(z["images"][:3]) <= 20 and
                sum(y <= 10 for y in z["context"][:3]) >= 2, "Counterexample conditions")
    require(data["geometryTotal"] == [53,176,72] and data["geometry"]["strict"] == [18,0,0],
            "Geometry sensitivity")
    require(data["drawings"] == [89373,3274,0] and data["coded"] == [1941,236,3], "Drawing survey")
    info = ink_summary(data)
    require([info[k] for k in ("objects","positions","original","blended","gain","loss")] ==
            [2358,4892,2893,3051,186,28], "Paired outcomes")
    samples = data["samples"]
    for n, before, after, gain, loss in samples.values():
        require(integers([before, after, gain, loss], 0, n) and after == before + gain - loss and
                loss <= before and gain <= n - before, "Sample accounting")
    for k in range(5):
        require(sum(samples[s][k] for s in ("main", "stress", "extra")) ==
                samples["all_clean"][k] + samples["all_flagged"][k], "Overlapping samples")
    return by_arm


def figure(data):
    """The same columns refer to the same nine objects on every row."""
    panels = validate(data)
    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="1120", height="652",
                     viewBox="0 0 1120 652", role="img", **{"aria-labelledby":"name desc"})
    ET.SubElement(svg, "title", id="name").text = "Rank of dǎo on nine objects after removing sources"
    ET.SubElement(svg, "desc", id="desc").text = (
        "Seven of nine plates put dǎo in the top five. After eight and fourteen targeted removals, "
        "four and one remain. Known examples correctly recovered change from 42 to 42 to 41 of 49.")
    def box(x, y, w, h, colour, r=0):
        ET.SubElement(svg, "rect", x=str(x), y=str(y), width=str(w), height=str(h), rx=str(r), fill=colour)

    def text(x, y, value, size=16, fill="#193d37", anchor="start", bold=400):
        props = {"font-size":str(size), "font-weight":str(bold), "text-anchor":anchor,
                 "font-family":"Arial, Helvetica, sans-serif"}
        ET.SubElement(svg, "text", x=str(x), y=str(y), fill=fill, **props).text = str(value)

    box(0, 0, 1120, 652, "#f9f8f2", 14)
    box(42, 32, 30, 5, "#aa5422")
    text(86, 40, "PROJECT ORACLE   /   SOURCE CHECKS    V7.10", 14, "#85421e", bold=700)
    text(42, 86, "A prayer loses support when its closest examples leave", 34, bold=700)
    text(42, 119, "Model rank of 禱 (dǎo, pray) on each object. A smaller rank is better.", 20)
    box(42, 148, 22, 22, "#0e6253", 4)
    text(74, 165, "First five", 16)
    box(197, 148, 22, 22, "#e2e6e2", 4)
    text(229, 165, "Outside the first five", 16)
    text(1074, 165, "Known examples use a separate sample.", 15, "#49645e", "end")
    first = [data["objects"].index(i) for i in data["clear"]]
    order = first + [i for i in range(9) if i not in first]
    text(287, 211, "Three clearest pairs", 15, "#065e4a", "middle", 700)
    text(602, 211, "Other six objects", 15, "#516660", "middle", 700)
    box(187, 221, 200, 2, "#589984")
    box(397, 221, 410, 2, "#a6b2a9")
    for j, i in enumerate(order):
        text(217+70*j, 250, data["objects"][i], 15, anchor="middle")
    text(42, 250, "Removed", 16, bold=700)
    text(882, 250, "First five", 16, anchor="middle", bold=700)
    text(1018, 250, "Known #1", 16, anchor="middle", bold=700)
    for j, (arm, name) in enumerate(zip(data["trials"][:3], ["None", "Nearest 8", "Nearest 14"])):
        y = 266+73*j
        text(42, y+39, name, 19, bold=700)
        for c, i in enumerate(order):
            value = arm["rank"][i]
            colour = "#0e6253" if value <= 5 else "#e2e6e2"
            box(186+70*c, y, 62, 62, colour, 6)
            text(217+70*c, y+40, value, 24, "#fff" if value <= 5 else "#374941", "middle", 700)
        text(882, y+40, f'{panels[arm["arm"]][0]} / 9', 23, "#88461f", "middle", 700)
        text(1018, y+40, f'{arm["known"]} / 49', 23, "#173e35", "middle", 700)
    box(42, 508, 1036, 1, "#becbc4")
    text(42, 545, "The eight-object test removes the closest sources for the three clearest pairs.", 19, bold=700)
    text(42, 576, "The fourteen-object test covers all nine. Each time, the same sources leave both the image library", 18)
    text(42, 603, "and language training. The visual encoder stays fixed. No historical reading has been assigned.", 18)
    return ET.tostring(svg, encoding="utf-8") + b"\n"


def verify_files(render=False):
    raw = DATA.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Published data differ from the checked export")
    data = json.loads(raw)
    svg = figure(data)
    if render:
        CHART.write_bytes(svg)
    require(CHART.read_bytes() == svg, "Chart differs from checked results")
    return data


if __name__ == "__main__":
    report = verify_files()
    print("Support after source removals", list(stress(report).values())[:3])
    print("Known signs with the answer hidden", triples(report, "hidden", cross=True, repeat=6))
    print("Paired gain in percentage points", round(ink_summary(report)["delta_pp"], 3), interval(report))
