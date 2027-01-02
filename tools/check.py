"""Check the published research and documentation using only Python's standard library."""

import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.sax.saxutils import escape
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def require(ok, subject):
    if not ok:
        raise ValueError(subject)


def check_series(labels):
    """A release must have one compact name and one stable archive identity."""
    index = (ROOT / "docs/releases.md").read_text(encoding="utf8")
    guide = (ROOT / "docs/patch-guide.md").read_text(encoding="utf8")
    prev = (0, 0, 0)
    old_labels = set()
    counts = {}
    topics = {}
    for run, item in labels.items():
        major, series, patch = (item[k] for k in ("version", "series", "patch"))
        mv, sv, pv = prev
        if major < 6:
            allowed = ((mv, sv, pv + 1), (mv, sv + 1, 1), (mv + 1, 1, 1))
            require(1 <= patch <= 9, f"Archive patch range at run {run}")
            expected = f"V{major}.{series}.{patch}"
        else:
            allowed = [(mv + 1, 1, 0)]
            if mv >= 6:
                allowed.append((mv, 1, pv + 1))
            expected = f"V{major}" + (f".{patch}" if patch else "")
        require((major, series, patch) in allowed, f"Release sequence at run {run}")
        title = topics.setdefault((major, series), item["series_title"])
        require(title and title == item["series_title"], f"Series title at run {run}")
        require(item["name"] == expected, f"Release label at run {run}")
        old = item["legacy_name"]
        require(old not in old_labels, f"Repeated archive label {old}")
        old_labels.add(old)
        counts[major] = counts.get(major, 0) + 1
        mapping = f"V{major} Patch {counts[major]}" if major < 6 else f"Run {run}"
        require(old == mapping, f"Archive mapping at run {run}")
        link = f"| {item['name']} | {item['title']} | {old} | {run} |"
        require(index.count(link) == 1, f"Release index at run {run}")
        prev = major, series, patch
    for major, count in counts.items():
        unit = "patches" if major < 6 else ("milestone" if count == 1 else "milestones")
        require(f"#v{major}) · {count} {unit}" in guide, f"V{major} guide count")
    for path in [ROOT / "CHANGELOG.md", *sorted((ROOT / "docs").glob("*.md"))]:
        if path.name == "releases.md":
            continue
        content = path.read_text(encoding="utf8")
        require(not re.search(r"\bV\d+ Patch \d+\b", content), f"Old label in {path.name}")
        for name in re.findall(r"\bV\d+\.\d+\.\d+\b", content):
            require(any(item["name"] == name for item in labels.values()), f"Unknown release {name}")


def chart(rows):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="624" viewBox="0 0 940 624" role="img" aria-labelledby="title desc">',
             '<title id="title">Reading order on 994 archive rubbings</title>',
             '<desc id="desc">From V2.1.2 to V3.1.5, unnecessary splits fell from 376 to 225 and links across passages from 104 to 92. Correct links rose from 4493 to 4744.</desc>',
             '<rect width="940" height="624" rx="16" fill="#f6f5ee"/>',
             '<g font-family="Segoe UI,Arial,sans-serif">']

    def label(x, y, value, size=16, ink="#183c35", weight=400, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" fill="{ink}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    label(28, 42, "Reading order on 994 archive rubbings", 24, weight=700)
    label(912, 40, "PROJECT ORACLE   /   V3.1.5", 14, "#536963", 600, "end")
    for x, title in [(24, "Release"), (141, "Unnecessary splits"), (515, "Cross-passage links"), (777, "Correct links")]:
        label(x, 83, title, 16, weight=600)
    for idx, row in enumerate(rows):
        y = 113 + idx * 37
        newest = idx == len(rows)-1
        if newest or idx % 2 == 0:
            bg = "#dcece5" if newest else "#fffefa"
            parts.append(f'<rect x="16" y="{y-16}" width="908" height="33" rx="5" fill="{bg}"/>')
        label(24, y+6, row["release"], size=14, weight=700 if newest else 500)
        for x, name, color in [(141, "splits", "#166458"), (515, "cross_edges", "#a54a2e")]:
            count = row[name]
            width = count * .81
            parts.append(f'<rect x="{x}" y="{y-6}" width="{width:.2f}" height="13" rx="3" fill="{color}"/>')
            label(x+width+10, y+6, count, 16, color, 700)
        label(882, y+6, f'{row["hit_links"]:,}', 17, weight=700 if newest else 500, anchor="end")
    label(28, 602, "Bars use the same scale. Correct links are out of 7,045. V3.1.5 uses matching archive drawings.", 15, "#465f58")
    return "\n".join(parts + ["</g>", "</svg>", ""])


def check_data(rows, summary):
    require([r["archive_run"] for r in rows] == list(range(10, 23)), "Missing archive run")
    for r in rows:
        require(0 <= r["hit_links"] <= r["true_links"] == 7045, "Link count")
        require(0 <= r["splits"] <= r["placed_neighbors"], "Split count")
        require(0 <= r["exact"] <= r["sequences"] == 1569, "Complete passages")
    old, new = rows[-2:]
    changes = summary["link_changes"]
    for column, plus, minus in [("hit_links", "added_correct", "removed_correct"),
                                ("splits", "introduced_splits", "reunited"),
                                ("cross_edges", "added_crossing", "removed_crossing")]:
        require(new[column]-old[column] == changes[plus]-changes[minus], column)
    m = summary["meaning"]
    require(m["unresolved"] == m["open"] + m["category_only"] + m["narrower"], "Position counts")
    require(m["narrower"] == m["calendar"] + m["animal"] + m["wording"], "Narrower uses")
    require(0 < m["forms_with_leads_on_multiple_objects"] <= m["forms"] <= m["with_form_id"] <= m["narrower"], "Form counts")
    q = summary["inferred_category_withheld_types"]["all"]
    require(0 <= q["matched"] <= q["cases"] == summary["controls"]["heldtype"]["category_supplied"]["n"], "Held types")
    transfer = summary["transfer21"]
    require(sum(transfer["decisions"].values()) == sum(transfer["path_sensitivity"].values())
            == transfer["positions"] == 246, "Transfer positions")
    require(sum(transfer["form_status"].values()) == transfer["forms"] == 12, "Form groups")
    require(all(v["n"] == 5881 for v in transfer["arithmetic"].values()), "Known sample")
    dictionary = summary["dictionary21"]
    require(sum(dictionary["categories"].values()) == dictionary["entries"] == 236, "Phrases")
    offer = summary["offerings22"]
    require(summary["release"] == "V3.1.5" and len(offer["forms"]) == 2, "Offering forms")
    require(sum(f["objects"] for f in offer["forms"]) == offer["target_objects"] == 12, "Objects")
    require(sum(offer["editorial"].values()) == offer["occurrences"] == 16, "Parallels")
    require([c["n"] for c in offer["grammar"]["known"]] == offer["test"], "Grammar controls")
    require(sum(c["one_after"] for c in offer["grammar"]["targets"]) == 12, "Numeral evidence")
    for split, models in offer["controls"].items():
        for key, group in models.items():
            matrix = group["confusion"]
            require(sum(map(sum, matrix)) == group["n"], "Control totals")
            require(sum(row[i] for i, row in enumerate(matrix)) == group["hits"], "Diagonal")
            if split in ("ordinary", "held") and key != "animal_kind":
                require(list(map(sum, matrix)) == offer["test"], "Control roles")
    held = offer["controls"]["held"]["joint"]
    require(sum(row[1] for row in held["confusion"]) == 25 and held["hits"] == 224, "Role results")
    require(sum(f["winners"]["joint"][1] for f in offer["forms"]) == 15, "Role votes")
    changes = summary["rankings"]["proposal_changes"]
    require(changes["conflicts22"] <= changes["reviewed22"] <= 16, "Edition adjustments")
    readme = (ROOT / "docs" / "research-archive.md").read_text(encoding="utf-8")
    for item in ["224 of 371", "4,744", f'{q["matched"]:,} of {q["cases"]:,}', f'{q["matched"]/q["cases"]:.1%}',
                 f'{m["forms"]} catalogue forms', f'{m["narrower"]} narrower']:
        require(item in readme, f"Check archived overview against the snapshot for {item}")


def context_chart(query):
    """Show support for a proposed sense in the same passages under three masking conditions."""
    rows = [("Both signs visible", "full"), ("Hide “ten days”", "no_ten"), ("Hide both signs", "no_pair")]
    n = query["full"]["ten"]["n"]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="744" height="216" viewBox="0 0 620 180" preserveAspectRatio="xMinYMid meet" role="img" aria-labelledby="title desc">',
        '<title id="title">Context and the proposed meaning “trouble”</title>',
        f'<desc id="desc">Each row tests the same {n} passages. Counts show how often the models supported a sense of trouble. Data from V5-Patch-22.json, grammar.query.</desc>',
        '<rect width="620" height="180" rx="12" fill="#f6f5ee"/>',
        '<g font-family="Segoe UI, Arial, sans-serif" font-size="22" fill="#183c35">',
        '<g font-weight="600" fill="#435f58" font-size="20">',
        '<text x="22" y="31">Clues in the text</text>',
        '<text x="598" y="31" text-anchor="end">Passages supporting “trouble”</text>',
        '</g>',
        '<path d="M22 45 H598" stroke="#c0cec6"/>',
    ]
    for index, (label, key) in enumerate(rows):
        row = query[key]["ten"]
        value = row["passed"]
        require(row["n"] == n and 0 <= value <= n, f"Context comparison {key}")
        y = 70 + 40 * index
        parts.extend([
            f'<text x="22" y="{y+7}">{label}</text>',
            f'<rect x="222" y="{y-8}" width="274" height="16" fill="#d6e1da"/>',
            f'<rect x="222" y="{y-8}" width="{274*value/n:.2f}" height="16" fill="#166458"/>',
            f'<text x="598" y="{y+7}" text-anchor="end" font-weight="700">{value} / {n}</text>',
        ])
    return "\n".join([*parts, '</g>', '</svg>', ''])


def section_ids(doc):
    """Check the simple ATX headings and explicit IDs used by these reports."""
    text = doc.read_text(encoding="utf-8")
    seen = set(re.findall(r'<a (?:name|id)="([^"]+)"', text))
    for title in re.findall(r"^#{1,6}[ \t]+(.+)$", text, re.MULTILINE):
        slug = re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")
        name = slug
        number = 0
        while name in seen:
            number += 1
            name = f"{slug}-{number}"
        seen.add(name)
    return seen


def check_links():
    for doc in [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md"), *RESULTS.glob("*.md"),
                *(ROOT / "notebooks").glob("*.md")]:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme:
                require(url.scheme == "https", f"Unexpected scheme in {doc.name}")
                continue
            path = (doc.parent / unquote(url.path)).resolve() if url.path else doc.resolve()
            require(ROOT in path.parents and path.is_file(), f"{doc.name} links to missing file {link}")
            if url.fragment and path.suffix == ".md":
                require(unquote(url.fragment) in section_ids(path), f"{doc.name} links to missing section {link}")


def check_patch_31(labels):
    report = json.loads((RESULTS / "V5-Patch-31.json").read_text(encoding="utf8"))
    require(report["release"] == labels["63"]["name"], "V5.5.3 release")
    guide = report["guide"]
    require([guide[k] for k in ("cases", "positions", "passages", "records", "dictionary")]
            == [14, 29, 24, 15, 353], "Reviewed readings and dictionary")
    require(not guide["sign_assignments"] and not guide["automatic_order_changes"], "Review only")
    body = report["repeated_shape"]
    require(sum(body["contexts"].values()) == body["positions"] == 53, "Passage positions")
    require(body["role_scored"] == 51 and body["isolated"] == 1, "Role coverage")
    require((body["records"], body["units"]) == (43, 40), "Source grouping")
    require(sum(z["X"] + z["Y"] for z in body["distinction"].values()) == 95, "Two-way test")
    require(body["roles"] == dict(groups=372, hits=232, words=133), "Known roles")
    search = report["search"]
    s = search["total"]
    for key in ("top", "five", "queries", "bones", "previous", "automatic"):
        require(sum(t[key] for t in search["panels"].values()) == s[key], "Shape totals")
    for key in ("top_gains", "top_losses", "missing", "recovered"):
        require(sum(t["changes"][key] for t in search["panels"].values()) == s[key], "Window totals")
    for r in search["panels"].values():
        extra = r["changes"]
        require(r["top"] + extra["top_gains"] - extra["top_losses"] == extra["top"], "Changed ranks")
        require(r["queries"] - r["detected"] == extra["missing"], "Missed detections")
    require((s["top"], s["queries"], s["automatic"]) == (4751, 5872, 0), "Search decisions")
    require((s["first"], s["among_five"], s["probes"]) == (19, 22, 23), "Disputed form")
    a = report["image_test"]
    require(not a["eligible"] and a["contrast"]["HD"]["millet"]["n"] == 0, "Missing comparison")
    v = [z for y in a["contrast"].values() for z in y.values()]
    require(sum(r["n"] for r in v) == 39 and sum(r["two"] for r in v) == 38, "Known contrast")
    plates = report["reading_tests"]
    require(sum(r["base"]["pages"] for r in plates.values()) == report["comparison"]["pages"] == 2299,
            "All rubbings")
    require(sum(r["base"]["detected"] for r in plates.values()) == 21739, "All boxes")
    for k, values in plates.items():
        first = values["base"]
        require(len(values) == 6, "Six comparisons")
        for r in values.values():
            for key in ("pages", "detected", "covered", "eligible", "splits", "cross_edges"):
                require(first[key] == r[key], "Fixed detections and passage membership")
            require(r["strict"] <= r["eligible"] and r["correct"] <= r["covered"], "Reading bounds")
        require(first["exact"] == values["select"]["exact"], "Revised words preserve paths")
    require(plates["test"]["base"]["exact"] - plates["test"]["joint"]["exact"] == 1, "Lost order")


def check_patch_30(labels):
    report = json.loads((RESULTS / "V5-Patch-30.json").read_text(encoding="utf8"))
    require(report["release"] == labels["62"]["name"], "V5.5.2 release")
    guide = report["guide"]
    require([guide[k] for k in ("cases", "positions", "bones", "reviewed_passages", "readings_changed")]
            == [14, 37, 24, 28, 20], "Crescent comparisons")
    require(guide["paired_both_supported"] == 9 and guide["paired_bones"] == 11, "Source coverage")
    require(not guide["open_signs_resolved"] and not guide["order_adopted"], "Unchanged decisions")
    recovered = {(t["scope"], t["arm"]): t for t in report["cue_recovery"]}
    for t in recovered.values():
        require(t["correct"] == t["now_hit"] + t["number_hit"] <= t["total"], "Cue counts")
        require(t["total"] == t["now"] + t["number"], "Cue denominators")
    for group, n, got in [("nonfinal", 91, 88), ("test", 194, 191), ("novel", 43, 40),
                          ("challenge", 20, 10), ("paired", 22, 22)]:
        t = recovered[group, "both"]
        require((t["total"], t["correct"]) == (n, got), "Cue recovery")
    cues = {(t["panel"], t["arm"], t["scope"]): t for t in report["cue_images"]}
    pair = cues["controls", "pair", "all"]
    require([pair[k] for k in ("cue_exact", "target", "false_cue", "other")] == [803, 835, 24, 962], "Cue images")
    require(cues["challenge", "pair", "all"]["cue_exact"] == 19, "Numeral follow-up")
    gallery = report["gallery"]
    require(gallery["classes"] == 132 and gallery["per_class"] == 4, "Shape references")
    scores = [t for t in gallery["scores"] if t["group"] == "all" and t["portion"] == "whole"]
    require([sum(t[k] for t in scores) for k in ("n", "correct", "calls", "correct_calls", "false_removed")]
            == [4584, 3790, 1292, 1275, 119], "Withheld sign types")
    for t in gallery["challenge"]:
        f = gallery["thresholds"][t["view"]]
        require(not t["accepted"] and (t["similarity"] < f["min"] or t["lead"] < f["margin"]), "B004 stays open")
    methods = {(t["panel"], t["method"]): t for t in report["rubbing_methods"]}
    changes = {t["versus"]: t for t in report["label_changes"]}
    for panel, tag, size in [("wide", "base-latest", 964), ("separate", "prior-same", 555)]:
        old, new, trial = [methods[panel, p] for p in ("original", "labels", "primary")]
        c = changes[tag]
        require(c["same_layout"] and old["pages"] == new["pages"] == trial["pages"] == size, "Rubbing sets")
        for key in ("correct", "joint"):
            require(new[key] - old[key] == c[key + "_plus"] - c[key + "_minus"] > 0, "Net recovery")
        require(old["hit_links"] == new["hit_links"] and trial["splits"] > old["splits"], "Layout tradeoff")
    for t in report["line_integrity"]:
        require(t["eligible"] == sum(t[k] for k in ("missed", "order", "label", "ok")), "Every position")
        require(t["total"] == t["eligible"] + sum(t[k] for k in ("incomplete", "tied", "unlabelled", "outside")),
                "All multi-sign lines")
    require(not report["competition_check"]["reserve"]["selective"]["passed"], "Reserve safeguard")


def check_patch_29(labels):
    report = json.loads((RESULTS / "V5-Patch-29.json").read_text(encoding="utf8"))
    require(report["release"] == labels["61"]["name"], "V5.5.1 release")
    b = report["retrieval"]
    require(b["reference"] == 488 and b["group_calls"] == 0, "No group transfer")
    require(b["sparse_correct"] == 15 and b["sparse_called"] == 16, "Sparse calls")
    f = b["floor"]
    for panel, n in [("fresh", 7308), ("reserve", 7455)]:
        p = b["panels"][panel]
        require(p["positions"] == p["absent"] + n and n == p["available"], "Bank size")
        for delta in p["fixed_comparison"].values():
            change = p["first"]["adaptive"] - p["first"]["fixed"]
            require(delta["gained"] - delta["lost"] == change, "Fixed comparison")
        c = p["decision"]
        require(c["tried"] >= f["calls"] and c["tried"] >= c["right"] >= f["precision"] * c["tried"], "Calls")
        require(c["false_absent"] <= f["absence_ceiling"] * p["absent"], "Missing references")
        require(c["false_removed"] <= f["absence_ceiling"] * n, "Removed references")
        require(p["group"]["accepted"] < f["calls"], "Group calls below minimum")
    d = report["diviner"]
    require(d["frame"] == d["peers"]["review"]["full_above"] == 22, "Names in context")
    require(sum(d["code_records"].values()) == d["records"] == 34 and not d["shared_label"], "Editorial codes")
    require(d["peers"]["held"]["full_above"] == 7 and d["peers"]["held_gu"]["full_above"] == 0, "Peer warnings")
    count = report["count_check"]
    require(count["agreement"] == 89 and count["other_cases"] == 93, "Numeral comparison")
    for panel, n in [("test", 1569), ("reserve", 1595)]:
        trial = report["limited_choice"]["panels"][panel]
        pair = trial["pairs"]
        diff = pair["first"]["joint"] - pair["first"]["paired"]
        require(pair["probes"] == n and pair["vs_paired"]["gain"] - pair["vs_paired"]["lost"] == diff, "Two choices")
        require(trial["names"]["first"]["joint"] == trial["names"]["first"]["paired"], "Name rule")
        o = report["order"][panel]
        links = o["methods"]["text"]["hit_links"] - o["methods"][o["base"]]["hit_links"]
        require(not o["eligible"] and links == o["links_plus"] - o["links_minus"], "Order decision")
    r = report["reader"]
    require([r[k] for k in ("cases", "positions", "passages", "archive", "columns")] == [11, 32, 26, 17150, 221], "Reader")
    require(not r["promoted_order"] and not r["rank_changes"] and not r["decipherments"], "Preserve reader")


def check_patch_28(labels):
    report = json.loads((RESULTS / "V5-Patch-28.json").read_text(encoding="utf8"))
    require(report["release"] == labels["60"]["name"], "V5.4.6 release")
    threshold = report["protocol"]["threshold"]
    gained = lost = available = total = 0
    scarce = [0, 0, 0]
    for panel, n in [("test", 5670), ("reserve", 4386)]:
        row = report["controls"][panel]
        require(row["n"] == n == row["available"] + row["missing"], "Known probes")
        for method, score in row["first"].items():
            require(0 <= score <= row["five"][method] <= row["available"], "Top five")
        change = row["added_context"]["object"]
        require(change["gained"] - change["lost"] == row["first"]["joint"] - row["first"]["shape"], "Paired changes")
        for unit in ("object", "spelling"):
            delta = row["added_context"][unit]
            require(delta["ci"][0] <= delta["delta"] <= delta["ci"][1], "Context intervals")
        for call in row["confidence"].values():
            require(call["tried"] == call["right"] + call["errors"], "Calls")
            passed = (call["tried"] >= threshold["min_attempts"]
                      and call["right"] >= call["tried"] * threshold["min_precision"]
                      and call["false_absent"] <= row["missing"] * threshold["max_absent"]
                      and call["false_removed"] <= row["available"] * threshold["max_removed"])
            require(passed == call["passed"] == (panel == "test"), "No relaxed cutoff")
        repeated = row["repeated"]
        require(repeated["tried"] < threshold["min_attempts"], "Too few group calls")
        require(repeated["present"] + repeated["absent"] == repeated["groups"], "Group totals")
        gained += change["gained"]
        lost += change["lost"]
        available += row["available"]
        total += row["n"]
        small = row["two_or_three_references"]
        for j, key in enumerate(("n", "shape", "joint")):
            scarce[j] += small[key]
    require((gained, lost, available, total) == (699, 242, 9730, 10056), "Retrieval comparison")
    require(scarce == [277, 131, 116], "Sparse references")
    require(report["recurring_groups"]["passed"] == 0, "Unresolved groups")
    t = report["tong"]
    require(not t["automatic_transfer"] and t["accepted_illustrations"] == 0, "Presentation only")
    for r in t["reference_sensitivity"].values():
        require(0 <= r["accepted"] <= r["top"] <= r["n"] == 512, "Resampling")
    hd = report["huayuanzhuang"]
    joined = hd["models"]["joint"]
    require(joined["attempts"] - joined["right"] == hd["disagreements"] == 2, "Edition disagreement")
    shell = report["HD467"]
    lines = list(shell["excerpts"].values())
    require(shell["positions"] == sum(t["positions"] for t in lines), "HD467 boxes")
    require(shell["positions"] + shell["unassigned"] == shell["row"] == 37, "HD467 scope")
    require(shell["adjacencies"] == shell["positions"] - len(lines) == 21, "HD467 pairs")
    for key, value in shell["hits"].items():
        require(value == sum(t[key] for t in lines) <= shell["adjacencies"], "HD467 links")
    overlap = report["overlap_sensitivity"]
    primary = overlap["reported"]
    filtered = overlap["without_pair"]
    require(filtered["retrieval"] == primary["retrieval"], "No target-pair overlap in retrieval")
    require(filtered["order"]["objects"] == 963, "Single pair exclusion")
    for k, n in (("reported", 964), ("without_pair", 963), ("shared_seven", 930), ("shared_three", 755)):
        o = overlap[k]["order"]
        require(o["objects"] == n and o["trial_links"] <= o["known_links"], "Link accounting")
        require(o["original_complete"] < o["words_complete"] <= o["sequences"], "Rechecked passages")
        t = overlap[k]["retrieval"]
        require(t["shape"] < t["combined"] <= t["available"], "Rechecked spellings")
    r = report["reader"]
    require(r["total"] == 17150 and r["passages"] == 15 and r["positions"] == 22, "V5.4.6 reader")
    require(not r["default_order_changed"] and not r["rank_changes"] and not r["new_decipherments"], "Preserve archive")


def check_patch_27(labels):
    report = json.loads((RESULTS / "V5-Patch-27.json").read_text(encoding="utf8"))
    require(report["release"] == labels["59"]["name"], "V5.4.5 release")
    groups = report["whole_rubbings"]
    for key, n in [("screened", 964), ("historical", 994), ("independent", 748)]:
        row = groups[key]
        require(row["pages"] == n and (key == "historical" or n == row["objects"]), "Page coverage")
        for s in row["scores"].values():
            require(s["localized"] + s["extra_boxes"] == s["detected"], "Detection accounting")
            require(0 <= s["joint"] <= s["exact"] <= row["sequences"], "Whole passages")
            f1 = 2 * s["hit_links"] / (s["pred_links"] + row["true_links"])
            require(abs(s["F1"] - f1) < 0.000001, "Link F1")
        if key == "independent":
            require(len(row["scores"]) == 4 and "original" not in row["scores"], "Reserve comparison")
            continue
        scores = row["scores"]
        baseline = scores["original"]
        for method in ("labels", "primary"):
            delta = row["changes"][method]
            for name, field in [("correct", "correct"), ("joint", "joint"), ("links", "hit_links")]:
                gain = delta[name + "_plus"] - delta[name + "_minus"]
                require(scores[method][field] - baseline[field] == gain, "Paired gains and losses")
        for field in ["pred_links", "hit_links", "exact", "splits", "cross_edges", "detected"]:
            require(baseline[field] == scores["labels"][field], "Fixed predictions in label trial")
        rule = row["decision"]
        require(rule["word_test"] and not rule["all_conditions"] and not rule["test"]["no_more_splits"], "Order decision")
    screened = groups["screened"]
    require(screened["edits"]["recovered"] == 254 and screened["edits"]["loss"] == 75, "Label changes")
    require(screened["intervals"]["labels"]["joint"] == [20, 50], "Whole reading interval")
    flow = screened["transition_counts"]
    require(sum(sum(r.values()) for r in flow.values()) == screened["true_links"], "All link states")
    for i, field in [("split", "splits"), ("correct", "hit_links")]:
        require(sum(flow[i].values()) == screened["scores"]["original"][field], "Previous links")
        require(sum(row[i] for row in flow.values()) == screened["scores"]["primary"][field], "Trial links")
    require(flow["aside"]["split"] + flow["unmatched"]["split"] == 35, "Newly visible splits")
    roles = list(report["unseen_spelling_roles"].values())
    require(sum(r["contrast_n"] for r in roles) == 377 and sum(r["contrast_good"] for r in roles) == 315, "Binary control")
    require(sum(r["roles"]["rite"]["support"] for r in roles) == 306, "Majority control")
    for s in roles:
        require(sum(v["support"] for v in s["roles"].values()) == s["n"], "Role coverage")
        require(sum(v["right"] for v in s["roles"].values()) == s["correct"]["intact"], "Role totals")
    c = report["components"]["paired"]
    require(c["found"] == 90 < c["positive"] == 158 and not c["lower_sufficient"], "Component limits")
    a = report["picture_references"]
    require(a["shared"] == 57 and a["groups_involved"] == 121 and a["groups"] == 502, "Picture families")
    x = report["recurring_form"]
    require(x["assigned"] == 0 and x["hits"] == 12 < x["objects"] == 16 < x["positions"] == 19, "Unresolved group")
    for v in report["sign_retrieval"]["tests"].values():
        require(v["right"] + v["errors"] == v["tried"] and not v["qualified"], "Retrieval control")
    reader = report["reader"]
    require(reader["comparisons"] == 13 and reader["positions"] == 36 and reader["different_english"] == 34, "Ranked studies")
    require(reader["total"] == 17150 and reader["rank_changes"] == reader["new_decipherments"] == 0, "Archive preserved")


def check_patch_26(labels):
    report = json.loads((RESULTS / "V5-Patch-26.json").read_text(encoding="utf8"))
    require(report["release"] == labels["58"]["name"], "V5.4.4 release")
    for kind, n in [("broad", 116), ("family", 81)]:
        a = report["three_contexts"][kind]
        x = a["correct"]
        require(n == x["full"] < a["n"] == 221 and a["spellings"] == 126, "Context trials")
        mean = sum(x[f"line {i}"] for i in range(1, 4)) / 3
        require(abs(a["mean_single"] - mean) < 1e-4, "Single passage control")
        require(0 < a["gain_interval"][0] <= (n - mean) / a["n"] <= a["gain_interval"][1], "Paired difference")
    for a in report["visual_context"].values():
        s = a["strict"]
        require(a["positions"] == a["supported"] + s["without"], "Gallery coverage")
        require(0 <= s["correct"] <= s["accepted"] <= a["positions"], "High confidence subset")
        require(s["pass_gate"] == 0 and (s["removed"] > 0.01 * a["supported"] or s["correct"] < 100), "No automatic transfer")
    counts = report["number_before_shi"]
    require(counts["context"]["diagnostic"]["correct"] == 1 and counts["context"]["strict"]["guesses"] == 0, "Context caution")
    require(counts["comparisons"] == 4 * counts["queries"] == 12 and counts["nearest_numeral_range"][0] > 20, "Numeral comparisons")
    require(report["components"]["rain"]["all"]["n"] == 8021, "Vertical sign pairs")
    ends = list(report["endings"].values())
    for a in ends:
        c = a["correct"]
        require(c["geometry"] + a["gained"] - a["lost"] == c["gated"] <= a["n"], "Paired placement")
        t = a["conservative"]
        require(t["recovered"] + t["damaged"] == t["decided"] <= a["n"], "Conservative placement")
    require(sum(r["correct"]["gated"] for r in ends) == 1160 and sum(r["n"] for r in ends) == 1174, "Known placements")
    reader = report["reader"]
    require(reader["ending_reviews"] == 4 and reader["comparisons"] == 10, "Ranked cases and order reviews")
    require(reader["revised"] == reader["different_english"] == 30 < reader["passages"] == 32 < reader["positions"] == 33, "Patch coverage")
    require(reader["total"] == 17150 and reader["rank_changes"] == reader["new_decipherments"] == 0, "Archive preserved")


def check_patch_25(labels):
    report = json.loads((RESULTS / "V5-Patch-25.json").read_text(encoding="utf8"))
    require(report["release"] == labels["57"]["name"], "V5.4.3 release")
    shared = report["overlap"]
    require(shared["groups"]["base"] - shared["groups"]["visual"] == shared["visual"] == 30, "Image screen")
    require(shared["groups"]["inclusive"] < shared["groups"]["visual"], "Further catalogue precautions")
    require(sum(shared["by_label"].values()) == shared["positions"] == 218, "Position matches")
    known = report["known"]
    for name, row in known["held"].items():
        require(row["n"] == known["split"][name]["n"], "Known-label totals")
        require(row["correct"]["shapes"] + row["recovered"] - row["lost"] == row["correct"]["mixture"], "Net change")
        require(0 <= row["changed_frame"]["correct"] <= row["changed_frame"]["n"] <= row["n"], "New contexts")
    require(sum(row["correct"]["mixture"] for row in known["held"].values()) == 12025, "Known-label recovery")
    for pair in known["pairs"].values():
        eligible = all(s["n"] >= 10 and 10 * s["correct"] >= 7 * s["n"] for s in pair["sides"].values())
        require(eligible == pair["eligible"], "Pair example count and performance")
        require(not pair["suggested"] or (eligible and pair["agreed"] and pair["suggested"] in pair["sides"]), "Pair choice")
    require({v["suggested"] for v in known["pairs"].values()} == {None, "午", "巳"}, "Supported dates")
    matches = report["matching"]
    for panel in matches["panels"].values():
        require(panel["n"] == panel["present"] + panel["absent"], "Other-passage matches")
        require(panel["calls"] == panel["correct"] + panel["wrong"] <= panel["n"], "Attempt totals")
        require(panel["wrong"] == panel["without_donor"] + panel["other_word"], "Types of mismatch")
        require(panel["correct"] <= panel["present"] and panel["without_donor"] <= panel["absent"], "Available references")
        require(panel["outside"]["calls"] == panel["outside"]["correct"] + panel["outside"]["wrong"], "Wider vocabulary")
    totals = [sum(p[k] for p in matches["panels"].values()) for k in ("n", "calls", "correct", "without_donor")]
    require(totals == [7019, 2070, 2035, 33], "Cross-passage retrieval")
    require(matches["passed"] == matches["supported"] + matches["rejected"] == 2, "Two comparisons reviewed")
    previous = report["earlier_categories"]
    require(previous["combined"] == previous["context"] + previous["gained"] - previous["lost"] == 1383, "Earlier sensitivity")
    for row in report["three_way"].values():
        require(0 <= row["correct"] + row["wrong"] <= row["n"], "Triplet comparison totals")
    reader = report["reader"]
    require(reader["comparisons"] == 15 and reader["revised"] == reader["different_english"] == 30, "Reviewed passages")
    require(reader["total"] == 17150 and reader["rank_changes"] == reader["new_decipherments"] == 0, "Research limits")


def check_patch_24(labels):
    data = json.loads((RESULTS / "V5-Patch-24.json").read_text(encoding="utf8"))
    require(data["release"] == labels["56"]["name"], "V5.4.2 release")
    reader = data["reader"]
    require(reader["archive"] == 17150 and reader["columns"] == 141, "Archive coverage")
    require(reader["order_paraphrases"] + reader["edition_paraphrases"] == 16, "Reader interpretations")
    require(len(data["order_reviews"]) == reader["order_cases"] == 7, "Order case count")
    require(sum(r["action"] == "proposed" for r in data["order_reviews"]) == 4, "Order proposals")
    require(reader["new_decipherments"] == 0 and reader["open_signs"] == 3, "Open signs")
    total = 0
    for panel in ("held", "test"):
        visual = {r["method"]: r for r in data["visual"] if r["panel"] == panel}
        effect = next(r for r in data["visual_effect"] if r["panel"] == panel)
        require(len({v["n"] for v in visual.values()}) == 1, "Comparable images")
        gain = visual["combined"]["hit"] - visual["context"]["hit"]
        require(gain == effect["recovered"] - effect["lost"] and effect["lo"] > 0, "Paired gain")
        subs = [r for r in data["sensitivity"] if r["panel"] == panel]
        for subfield, method in (("prior", "context"), ("with_shape", "combined")):
            require(sum(r[subfield] for r in subs) == visual[method]["hit"], "Subgroup sums")
        require(sum(r["n"] for r in subs) == visual["context"]["n"], "Panel totals")
        total += gain
    require(total == 83 and sum(r["with_shape"] - r["prior"] for r in data["sensitivity"]
                                if r["part"] == "repetitive") == 74, "Sources of improvement")
    require(sum(r["hit"] for r in data["grammar"] if r["task"] == "hidden") == 1340, "Whole-word task")
    require(sum(r["hit"] for r in data["grammar"] if r["task"] == "seen") == 2869, "Familiar-word task")
    require(sum(r["n"] for r in data["actions"] if r["mask"] == "full") == 10180, "Action controls")
    rivals = [s for s in data["substitution_errors"] if s["condition"] == "relation"]
    require(sum(r["called"] for r in rivals) == 101 and sum(r["correct"] for r in rivals) == 29, "False analogies")
    screen = data["screen"]
    require(screen["linked_appearing"] == 59 <= screen["multiple"] == 115 <= screen["forms"] == 408, "Visual comparisons")
    old, new = data["automatic"]
    require(old["hit_links"] == 5082 and new["hit_links"] == old["hit_links"] + 41 - 129, "Detector comparison")
    require(not data["decisions"]["automatic_order_changed"], "Retain detector order")


def check_patch_23(labels):
    data = json.loads((RESULTS / "V5-Patch-23.json").read_text(encoding="utf8"))
    require(data["release"] == labels["55"]["name"], "V5.4.1 release")
    r = data["reader"]
    require(r["passages"] == 17150 and r["reviewed"] == 202 and r["positions"] == 2400, "Reading notes")
    require(r["dictionary"] == 329 and r["open"] == data["screen"]["active"] == 3, "Reader lists")
    require(r["confirmed_words"] == 0, "Unresolved readings")
    for name in ("ordinary", "away"):
        row = data["ten_day"][name]
        require(row["harm"] + row["you"] + row["other"] == row["n"] == 76, "Ten-day comparison")
    w = data["warning"]
    require(w["exceptions"]["after"] == 8 and w["controls"]["after"] < w["controls"]["before"], "Warning revision")
    require(w["close_subset"]["after"] <= w["controls"]["after"], "Lookalike subset")
    grain = data["edition_millet"]
    require(grain["edition"] == grain["positions"] == 5 and grain["objects"] == 3, "Edition review")
    require(grain["known_cereal"] == grain["held_type_cereal"] == 39 and grain["held_type_correct"] == 1, "Word transfer")
    order = data["detector_994"]
    require(order["retained"]["hit_links"] == order["prior"]["hit_links"] + 1 == 5082, "Recovered link")
    require(order["retained"]["exact"] == order["prior"]["exact"] + 1 == 665, "Recovered passage")
    require(order["rejected"]["splits"] == 1108 and order["rejected"]["exact"] == 482, "Rejected detector test")
    supplied = data["supplied_boxes"]
    for arm, total in supplied["all"].items():
        require(total["pages"] == 1510 and total["boxes"] - total["lines"] == total["true"] == 12103, "Page accounting")
        require(total["whole"] <= total["eligible"] == 689 and total["exact"] <= total["lines"] == 2443, "Exact paths")
        for metric, value in total.items():
            require(value == supplied["held"][arm][metric] + supplied["test"][arm][metric], "Panel sum " + arm + " " + metric)
        require(total["hit"] <= min(total["true"], total["pred"]), "Link totals")
        require(total["fragmented"] <= total["apart"] <= total["true"] - total["hit"], "Separated neighbors")
    require(supplied["all"]["pair"]["exact"] - supplied["all"]["rubbing"]["exact"] == 50, "Paired paths")
    for item in data["supplied_order"].values():
        require(item["first"] == item["images"] + item["restored"] - item["lost"] <= item["known"] == 3988, "Supplied order")


def check_readings(labels):
    """Verify aggregate counts without requiring private inscriptions or images."""
    def load(patch):
        doc = json.loads((RESULTS / f"V5-Patch-{patch}.json").read_text(encoding="utf8"))
        require(doc["release"] == labels[str(patch + 32)]["name"], f"Release at {patch}")
        require(doc["reader"]["archive"] == 17150, "Stable archive size")
        require(not doc["passage_order_change"], "Existing reading order retained")
        require(doc["reader"]["positions"] >= doc["reader"]["pages"] >= doc["reader"]["objects"],
                "Reviewed subset sizes")
        return doc
    day = load(32)
    require(day["dateChecks"]["count"] == 42 and day["dateChecks"]["strict"] == 32, "Day names")
    for row in day["known"]:
        require(row["image"] + row["plus"] - row["minus"] == row["mix"], "Narrow comparison")
    for row in day["wider"]:
        require(row["paired"] + row["learned_plus"] - row["learned_minus"] == row["learned"],
                "Wider comparison")
    doc = load(33)
    reader = doc["reader"]
    require(reader["changes"] + reader["open"] == reader["positions"] == 41, "Character comparisons")
    require(reader["dictionary"] - day["reader"]["dictionary"] == 14, "Dictionary additions")
    require(doc["automatic_acceptances_in_review"] == 0, "No automatic calls")
    scores = {(r["panel"], r["scope"], r["system"]): r for r in doc["scores"]}
    for panel, scope, n, goal in [("test", "all", 518, 360), ("test", "novel", 459, 324),
                                  ("challenge", "all", 270, 217)]:
        images, joint = (scores[(panel, scope, s)] for s in ["visual", "mix"])
        require(joint["n"] == images["n"] == n, f"Size of {panel} {scope}")
        require(images["first"] + joint["fixed"] - joint["lost"] == joint["first"] == goal,
                f"Paired counts in {panel} {scope}")
        require(joint["first"] <= joint["top5"] <= n, "Top five counts")
    require(doc["uncertainty"]["objects"]["n"] == 492, "Source grouping")
    require(doc["uncertainty"]["similarLength"]["atLeast"] == 0, "Shuffled context check")

    ceremony = load(34)
    require(ceremony["reader"]["dictionary"] - reader["dictionary"] == 12, "Ceremony phrases")
    require(ceremony["reader"]["positions"] == 20 + 1 + 5, "Gaps, disputed neighbour and controls")
    require(ceremony["reader"]["changes"] == 15 + 1, "Proposals and disputed neighbour")
    for row in ceremony["scores"]:
        if row["system"] != "mix":
            continue
        image = next(r for r in ceremony["scores"] if r["panel"] == row["panel"]
                     and r["scope"] == row["scope"] and r["system"] == "visual")
        require(image["first"] + row["fixed"] - row["lost"] == row["first"], "Changes from context")
        require(row["first"] <= row["top5"] <= row["n"], "Ritual tests")
    for row in ceremony["specialists"]:
        require(0 <= row["correct"] <= row["reserved"] and row["outside"] <= row["additional"],
                "Held comparisons and outside cases")
    whole, *parts = ceremony["families"]
    for field in ("n", "first", "topFive", "stable", "noMate"):
        require(whole[field] == sum(p[field] for p in parts), f"Family totals in {field}")
    require(whole["first"] == 2294 and whole["n"] == 2767, "Known family recovery")
    require(ceremony["transfer"] == {"n": 366, "first": 184}, "Component transfer limit")

    dance = load(35)
    require(dance["reader"]["dictionary"] - ceremony["reader"]["dictionary"] == 10, "Dance phrases")
    require(dance["reader"]["changes"] == 2 + 4 + 1 and dance["reader"]["open"] == 3, "Two readings and a date")
    first, second, held = dance["families"][:3]
    for field in ("types", "n", "drawing", "rubbing", "joint", "joint5", "joint10"):
        require(first[field] + second[field] == held[field], f"Family holdout {field}")
    require(held["joint"] == 1266 and held["n"] == 1620 and held["types"] == 184, "Unseen families")
    before, after = [r for r in dance["registration"] if r["scope"] == "whole" and r["trial"] in (120, 122)]
    require(before["passed"] + after["recovered"] - after["lost"] == after["passed"] == 252, "Alignment")
    limits = dance["topPart"]
    require(limits["without"] < .5 < limits["withDispute"], "Dotted loop sensitivity")
    balance = dance["balance"]
    require(balance["choices"] == balance["linkedExamples"] * balance["parallelExamples"] == 46,
            "Balanced reference pairs")
    all_forms, qiang = dance["qiang"][:2]
    require(qiang["joint"] == 67 and all_forms["jointAsQiang"] - qiang["joint"] == 2, "Qiang image test")
    plain, mixed = [r for r in dance["counts"] if r["section"] == "people" and r["mode"] != "left"]
    require(plain["falseQiang"] == 18 and mixed["falseQiang"] == 10, "Qiang in a count")

    rites = load(36)
    require(rites["reader"]["dictionary"] - dance["reader"]["dictionary"] == 12, "Ritual phrases")
    require(rites["reader"]["pages"] == 22 and rites["reader"]["positions"] == 32, "Ritual schedule")
    mask = rites["grammar"][0]
    require(mask["n"] == 13569 and mask["exact"] == 6304 and mask["asRite"] - mask["riteHit"] == 51,
            "Held grammar check")
    mixed = [r for r in rites["order"] if r["scope"] == "all"]
    require(mixed[2]["first"] + mixed[3]["afterPrior"] - mixed[3]["lostPrior"] == mixed[3]["first"] == 211,
            "Net result on 413 pairs")
    raw, linked, cropped = rites["pairedFilters"][:3]
    require(raw["forced"] == linked["forced"] == cropped["forced"] == rites["contrast"]["lines"] == 7,
            "Two possible spellings")
    require(raw["first"] == 2 and linked["first"] == cropped["first"] == 1, "Source overlap")
    choices = [r for r in rites["references"] if r["scope"] == "H22698" and r["model"] == "current"]
    require([r["median"] for r in choices] == [22, 21, 11, 1], "Gallery size")
    require(choices[2]["zai1"] * choices[2]["draws"] == 31, "Three references per form")
    numbered = next(r for r in rites["filters"] if r["scope"] == "H22698" and r["selection"] == "numbered")
    require((numbered["zaiRank"], numbered["jiRank"]) == (39, 35), "Numbered references only")

    jin = load(37)
    require(jin["reader"]["dictionary"] - rites["reader"]["dictionary"] == 15, "Name phrases")
    require(jin["reader"]["pages"] == 20 and jin["reader"]["positions"] == 35, "Name passages")
    fig = jin["figures"]
    require(fig["previous"] + fig["additional"] == sum(fig["rawTitle"].values()) == fig["positions"] == 14,
            "Jin proposals")
    require(fig["sources"] == 1 and fig["images"] == 8 and fig["weak"] == [2, 130], "HD419")
    names = [r for r in jin["sparse"] if r["stage"] == "query" and r["reference"] == "original"]
    require([r["first"] for r in names] == [13, 13, 10], "Broad name search")
    link = next(r for r in jin["neighbor"] if r["mode"] == "joint" and r["subset"] == "jin")
    require(link["first"] == 14 and link["threes"] == 13 and link["allFive"] == 7, "Recurring local sign")
    check = jin["control"][0]
    require((check["n"], check["correct"], check["jin"], check["shortlist"]) == (413, 311, 0, 2),
            "False matches after a title")

    rain = load(38)
    require(rain["reader"]["dictionary"] - jin["reader"]["dictionary"] == 20, "Weather and prayer entries")
    require(rain["reader"]["pages"] == 27 and rain["reader"]["positions"] == 41, "Prayer passages")
    scan = rain["scan"]
    require(scan["known"] == 6678 and scan["hit"] == rain["local"][0]["n"] == 3827, "Known sign coverage")
    require(scan["uncovered"] == 3039 and scan["agreement"]["雨"]["unassigned"] == 3, "Unassigned ink")
    agree = next(r for r in rain["broad"] if r["scope"] == "both")
    require((agree["joint"], agree["n"]) == (2433, 2535), "Recognition agreement")
    targets = [r for r in rain["exceptions"] if r["mode"] == "joint" and r["threshold"] == 6]
    require([r[r["word"]] for r in targets] == [134, 83] and all(r["first"] == "祐" for r in targets),
            "Hands over stands")
    require(rain["freq"]["祝"] == [34, 1] and rain["freq"]["祐"] == [32, 26], "Ale formula")
    require(rain["figures"]["query"]["accept"] == [0] * 4 and rain["limbs"]["full"] == 0, "Crossed figure")
    require([r["right"] for r in rain["calendar"] if r["mode"] == "rubbing"] == [373, 382], "Calendar pairs")

    horse = load(39)
    require(horse["reader"]["dictionary"] - rain["reader"]["dictionary"] == 16, "Horse dictionary entries")
    require(horse["reader"]["pages"] == 17 and horse["reader"]["positions"] == 29, "Horse cases")
    require(horse["figures"]["appearances"] == 6 and horse["figures"]["shells"] == 1, "Horse evidence")
    require(horse["figures"]["confirmed"] == 0 and horse["figures"]["legs"] == 4, "Separated strokes")
    require([r["first"] for r in horse["foot"][:2]] == [95, 0], "Known foot controls")
    first = horse["openSet"][0]
    require(first["named"].startswith("震䟴禍") and float(first["best"]) > float(first["first"]), "Unknown group")
    shared = [r for r in horse["grammar"] if r["mode"] == "shared" and r["panel"] == "paired"][0]
    require((shared["exact"], shared["n"]) == (3, 12), "Opposed charges")
    require([r["death"] for r in horse["language"] if r["condition"] == "horse"] == [1, 3], "Horse controls")
    rows = [r for r in horse["order"] if r["group"] == "all"]
    require([(r["found"], r["false"]) for r in rows] == [(50, 3), (56, 13)], "Five-sign interleavings")

    duration = load(40)
    require(duration["reader"]["dictionary"] - horse["reader"]["dictionary"] == 21, "Duration phrases")
    require(duration["reader"]["pages"] == 20 and duration["reader"]["positions"] == 49, "Duration readings")
    require(duration["figures"]["confirmed"] == 0 and duration["figures"]["objects"] == 2, "Two objects")
    require([r["accepted"] for r in duration["targets"]] == [1, 1, 0], "Abstain on the travel charge")
    require([r["omit"] for r in duration["targets"]] == [1, 71, 21], "Independent medical parallels")
    require([r["foot"] for r in duration["targets"]] == [1, 2, 36], "Foot comparisons")
    comparisons = {(r["mode"], r["panel"]): r for r in duration["combined"]}
    require(comparisons["image", "test"]["first"] == 2906, "Visual recognition before context")
    combined = comparisons["both", "test"]
    require((combined["first"], combined["wrong"], combined["n"]) == (3188, 125, 3576), "Combined trial")
    require(comparisons["both", "延"]["first"] == 34, "Known duration")
    lines = {r["mode"]: r for r in duration["order"] if r["stage"] == "test"}
    require([lines[k]["exact"] for k in ("layout", "rubbing-select", "joint-all")] == [1378, 1466, 1537], "Line order")

    recovery = load(41)
    require(recovery["reader"]["dictionary"] - duration["reader"]["dictionary"] == 20, "Recovery phrases")
    require(recovery["reader"]["pages"] == 16 and recovery["reader"]["positions"] == 39, "Recovery passages")
    require(recovery["figures"]["confirmed"] == 0 and recovery["figures"]["missing"] == 1, "One local gap")
    require([r["raw"] for r in recovery["targets"]] == [1, 2845], "Both directions")
    require([r["outcome"] for r in recovery["targets"]] == [6, 4], "Masked roles")
    require(not any(r["retained"] for r in recovery["targets"]), "Recovery below threshold")
    paths = {r["mode"]: r for r in recovery["order"] if r["scope"] == "multi"}
    require([paths[k]["exact"] for k in ("geometry", "rubbing", "both")] == [1064, 1302, 1383], "Multi-passage order")
    require((paths["both"]["split"], paths["both"]["cross"]) == (497, 516), "Extra splits and crossings")
    rare = next(r for r in recovery["archive"] if r["scope"] == "rare" and r["mode"] == "joint" and r["rule"] == "all")
    require((rare["first"], rare["n"]) == (3, 10), "Sparse references")

    hunts = load(42)
    require(hunts["reader"]["dictionary"] - recovery["reader"]["dictionary"] == 22, "Hunting phrases")
    require(hunts["reader"]["pages"] == 10 and hunts["reader"]["positions"] == 50, "Hunting passages")
    require(hunts["figures"]["confirmed"] == 0 and hunts["figures"]["pairs"] == 236, "Mutual image search")
    require([(t["shoulder"], t["axe"]) for t in hunts["targets"]] == [(2, 1), (1, 2)], "Reversed components")
    require([t["mask"] for t in hunts["targets"]] == [138, 128], "Rejected divination verb")
    require(hunts["check"]["agreed"] == hunts["check"]["queries"] == 124, "Language reproduction")
    comparison = {(r["mode"], r["model"]): r for r in hunts["aligned"]}
    for mode, expected in (("rubbing", (17, 85, -63)), ("both", (15, 135, -54))):
        start, end = comparison[mode, "prior"], comparison[mode, "current"]
        require(start["objects"] == end["objects"] == 816, "Comparable pages")
        require(tuple(end[k] - start[k] for k in ("exact", "split", "cross")) == expected, "Passage trade-offs")
    require(next(r["exact"] for r in hunts["rerank"] if r["mode"] == "both") == 1285, "Withheld second pass")

    gift = load(43)
    require(gift["reader"]["dictionary"] - hunts["reader"]["dictionary"] == 25, "Jade phrases")
    require((gift["reader"]["positions"], gift["reader"]["pages"]) == (65, 13), "Jade drafts")
    require(gift["figures"]["confirmed"] == 0 and [r["before"] for r in gift["targets"]] == [1, 1, 0], "Timing of comparisons")
    require([(r["filtered"], r["no490"], r["jade"]) for r in gift["targets"]] == [(1, 9, 1), (1, 3, 10), (1, 1, 4)], "Dependence on HD490")
    require([r["n"] for r in gift["separation"]] == [963, 618, 963, 618], "Separation subsets")
    gtest = next(r for r in gift["language"] if r["group"] == "all" and r["method"] == "blend")
    require((gtest["n"], gtest["first"], gtest["jade"], gtest["true"], gtest["false"]) == (78300, 47564, 30, 8, 48), "Held-out roles")
    birds = next(r for r in gift["bird"] if r["group"] == "all" and r["method"] == "edge")
    require((birds["n"], birds["first"], birds["shu"], birds["false"]) == (2175, 1285, 9, 1), "Bird controls")

    fork = load(44)
    require(fork["reader"]["dictionary"] - gift["reader"]["dictionary"] == 30, "Ritual phrases")
    require((fork["reader"]["positions"], fork["reader"]["pages"]) == (80, 15), "Ritual comparisons")
    require(fork["figures"]["confirmed"] == 0 and sum(q["accepted"] for q in fork["targets"]) == 0, "Provisional readings")
    require([q["shu"] for q in fork["targets"]] == [1, 6, 4, 15], "Different Heji numbers")
    formal = [q for q in fork["context"] if q["scope"] == "all"]
    require([(q["n"], q["first"]) for q in formal] == [(2331, 1729), (2331, 379), (2331, 1809)], "Held spellings")
    require(formal[0]["first"] + formal[-1]["won"] - formal[-1]["lost"] == formal[-1]["first"], "Changes in matches")
    counts = next(q for q in fork["numbers"] if q["group"] == "numbers" and q["mode"] == "joint" and q["crop"] == "whole")
    require((counts["n"], counts["first"], counts["objects"]) == (11, 9, 9), "Held counts")
    require([q["choice"] for q in fork["disputed"] if q["mode"] == "joint"] == ["三", "三", "二", "三"], "Crop sensitivity")

    muster = load(45)
    require(muster["reader"]["dictionary"] - fork["reader"]["dictionary"] == 34, "Military phrases")
    require((muster["reader"]["positions"], muster["reader"]["pages"]) == (107, 23), "Action comparisons")
    require(muster["figures"]["confirmed"] == 0 and len(muster["targets"]) == 7 and not any(r["solved"] or r["accepted"] for r in muster["targets"]), "Open positions")
    main = next(r for r in muster["targets"] if r["item"] == "H7344")
    require(main["visual"].split()[:4] == list("眉湄眔目") and main["revised"] == "登", "Separate image and meaning")
    require([v["lower"] for v in muster["targets"]] == list("目目目弗田于丁"), "Lower parts")
    groups = next(v for v in muster["combined"] if v["kind"] == "group4" and v["scope"] == "all")
    require([groups[k] for k in ("n", "first", "accepted", "right", "missing")] == [1135, 933, 411, 395, 57], "Cross-bone comparison")
    require(sum(r["same"] for r in muster["recheck"]) == 642, "Checkpoint checks")
    require([(q["call"], q["hands"]) for q in muster["candidates"] if q["method"] == "value-clear-counter"] == [(1, 1)], "Counterexample")
    require(sum(v["first"] for v in muster["baseTests"] if v["group"] == "named" and v["raw"] == "all") == 21, "Component recognition")

    recipient = load(46)
    require(recipient["reader"]["dictionary"] - muster["reader"]["dictionary"] == 35, "Names and animals")
    require((recipient["reader"]["positions"], recipient["reader"]["pages"]) == (111, 19), "Comparisons of names")
    require([v["reading"] for v in recipient["targets"]] == ["王亥", "□亥"], "Only one title survives")
    require([v["both"] for v in recipient["targets"]] == [0, 0] and recipient["figures"]["confirmed"] == 0, "Upper part missed")
    require(recipient["targets"][0]["grammar"] == [7, 6, 13], "Weak language result")
    require(recipient["correction"]["duplicate"] == "H30448" and recipient["correction"]["archive"] == "犬", "Editions kept separate")
    require([(v["n"], v["pair"]) for v in recipient["animals"] if v["label"] == "犬豕"] == [(193, 172), (33, 16), (54, 40)], "Dog and pig tests")
    require([(v["n"], v["possible"], v["joint"]) for v in recipient["combinations"] if v["group"] == "pair"] == [(64, 47, 37)], "Simulated shapes")
    require(recipient["figures"]["tests"] == 1764 and recipient["figures"]["queries"] == 918, "Replication")

    dish = load(47)
    require(dish["reader"]["dictionary"] - recipient["reader"]["dictionary"] == 35, "Offering phrases")
    require((dish["reader"]["positions"], dish["reader"]["pages"]) == (110, 20), "Five vessels")
    require({x["object"] for x in dish["targets"]} == {"HD39", "HD363", "HD416"}, "Three sources")
    require(all(x["nearest"] != x["object"] and x["label"] == x["published"] == "登" for x in dish["targets"]), "Match on a different shell")
    require([x["paired"] for x in dish["composition"]] == [7, 6], "Component transfer")
    require(dish["figures"]["raw"] == 5 and dish["figures"]["mask"] == dish["figures"]["confirmed"] == 0, "Raw similarities and component failures")
    require([x["removed"] for x in dish["targets"]] == [31, 14, 30, 22, 20], "Reference sensitivity")
    require(sorted(x["grammar"] for x in dish["targets"]) == [33, 33, 35, 61, 61], "Language ranks")
    require([(x["correct"], x["lost"]) for x in dish["recognition"] if x["view"] == "mask"] == [(502, 22), (936, 29)], "Stroke mask")

    illness = load(48)
    require(illness["reader"]["dictionary"] - dish["reader"]["dictionary"] == 31, "Zi Shang phrases")
    require((illness["reader"]["positions"], illness["reader"]["pages"]) == (132, 21), "Illness readings")
    require([t["bone"] for t in illness["targets"]] == ["H2954", "H2955"], "The two dated lines")
    require([(t["centre"], t["query"], t["rival"]) for t in illness["targets"]] == [("求", "瘳", "咎")] * 2, "Separate component and rival words")
    require((illness["targets"][0]["zao"], illness["targets"][0]["afterZao"]) == (1, 66), "Context sensitivity")
    require([illness["figures"][k] for k in ("strict", "scanned", "families", "raw", "confirmed")] == [2, 1940, 1, 1, 0], "One family, no confirmation")
    require([(p["right"], p["count"]) for p in illness["paired"] if p["mode"] in ("shared", "identical") and p["subset"] == "either"] == [(17, 18), (8, 9)], "Assumed valence of paired charges")
    require([(p["base"], p["mixed"]) for p in illness["rubbings"] if p["view"] == "rubbing"] == [(1976, 2018)], "Rubbing comparison")
    require([illness["figures"][k] for k in ("controls", "forced", "exact")] == [139, 122, 19], "Two grammar tasks")

    royal = load(49)
    require(royal["reader"]["dictionary"] - illness["reader"]["dictionary"] == 32, "Phrases for royal rites")
    require((royal["reader"]["positions"], royal["reader"]["pages"]) == (170, 17), "Royal passage readings")
    require([t["bone"] for t in royal["targets"]] == ["H35436", "H35438", "H3229"], "Two royal cases and a transfer")
    require([(t["full"], t["sensitivity"]) for t in royal["targets"][:2]] == [("彡", "祭"), ("祭", "彡")], "Word order comparison")
    require([t["cuts"] for t in royal["targets"]] == [4, 1, 0], "Which cuts produced the compound?")
    require([royal["figures"][k] for k in ("current", "omissions", "total", "scanned", "verified")] == [358, 110, 464, 1940, 0], "Limits on the proposal")
    require(len(royal["line"]) == 5 and all(t["yi"] < t["zu"] for t in royal["line"]), "Comparison after recipients")
    require([(t["first"], t["n"]) for t in royal["isolated"] if t["kind"] == "*"] == [(173, 182)], "Single components")
    require([(t["exact"], t["n"]) for t in royal["role"] if t["kind"] == "span-rite"] == [(8, 36)], "Unseen ancestor ranges")

    offering = load(50)
    require(offering["reader"]["dictionary"] - royal["reader"]["dictionary"] == 39, "Phrases about offering and measures")
    require((offering["reader"]["positions"], offering["reader"]["pages"]) == (375, 42), "Readings for the short form")
    require([q["bone"] for q in offering["targets"][:3]] == ["HD142"] * 3, "Three examples on one shell")
    measures = offering["figures"]
    require([measures[k] for k in ("image", "first", "known", "families", "gain", "lost")] == [827, 863, 944, 508, 43, 7], "Held-out control counts")
    require(measures["first"] - measures["image"] == measures["gain"] - measures["lost"], "Paired test")
    require([measures[k] for k in ("references", "extra", "visual", "repeat", "lowest", "highest", "verified")] == [13, 7, 11, 12, 17, 86, 0], "Stress test and repeated examples")
    require(len(offering["frames"]) == 20 and all(v["joint"] == v["reference"] == "T1" for v in offering["frames"]), "Unlabelled hits")
    require(offering["targets"][3]["ritual"] == 217 and offering["targets"][-1]["calendar"] == 189, "Two disputed image votes")

    duties = load(51)
    require(duties["reader"]["dictionary"] - offering["reader"]["dictionary"] == 40, "Phrases on service and offerings")
    require((duties["reader"]["positions"], duties["reader"]["pages"]) == (369, 51), "Royal service cases")
    require([t["candidate"] for t in duties["targets"][:4]] == ["豰", "豰", "吳？", "奠"], "Keep name tentative")
    duty = duties["figures"]
    require([duty[k] for k in ("roles", "tested", "families", "cross", "falseMatches", "missing", "verified")] == [17, 20, 61, 51, 12, 46, 0], "Role and false match tests")
    require([duty[k] for k in ("pigs", "pigTerms", "image", "first", "positions")] == [3, 27, 2199, 2348, 2608], "Check species and pair scores")
    for comparison in duties["difference"]:
        require(comparison["updated"] == comparison["original"] + comparison["gain"] - comparison["lost"], "Difference in paired trials")
    require(sum(row["expected"] == row["prediction"] for row in duties["controls"]) == duty["roles"], "Repeated role controls")

    prayer = load(52)
    require(prayer["reader"]["dictionary"] - duties["reader"]["dictionary"] == 45, "Prayer phrases")
    require((prayer["reader"]["positions"], prayer["reader"]["pages"]) == (342, 43), "Prayer review")
    require([t["candidate"] for t in prayer["targets"][:5]] == ["求", "禱", "禱", "求", "大"], "Curved and straight comparisons")
    figures = prayer["figures"]
    require([figures[k] for k in ("both", "joint", "known", "absent", "wrong", "verified")] == [3503, 3593, 3851, 740, 51, 0], "Natural labels and missing word test")
    require([figures[k] for k in ("pairs", "unseen", "retrieval", "binary", "three")] == [129, 124, 1470, 91, 124], "Pairs, references and stroke test")
    require({t["mode"]: t["correct"] for t in prayer["models"]}["joint"] == figures["joint"], "Combined scores")

    names_jia = load(53)
    require(names_jia["reader"]["dictionary"] - prayer["reader"]["dictionary"] == 38, "Sequence phrases")
    require((names_jia["reader"]["positions"], names_jia["reader"]["pages"]) == (597, 41), "Ritual names")
    require([t["candidate"] for t in names_jia["targets"][:4]] == ["戔", "戔甲", "戔", "戔"], "First element and whole name")
    figures = names_jia["figures"]
    require([figures[k] for k in ("known", "shape", "joint", "attempted", "verified")] == [896, 613, 736, 944, 0], "Overlapping source excluded")
    require([figures[k] for k in ("names", "lower", "prefix", "both", "excluded")] == [129, 102, 113, 95, 19], "Held-out name controls")
    require([figures[k] for k in ("anchors", "error", "rank", "beforeQiang", "families")] == [7, 3.977, 4, 5, 2], "Witness and chronology")
    require({t["view"]: t["hit"] for t in names_jia["models"]}["main"] == figures["joint"], "Combined image and grammar")

    health = load(54)
    require(health["reader"]["dictionary"] - names_jia["reader"]["dictionary"] == 28, "Illness and offerings")
    require([health["reader"][k] for k in ("pages", "positions", "cases")] == [43, 223, 8], "Health passages")
    require(health["targets"][0]["candidate"] == "⿰壴疒", "Component description")
    figures = health["figures"]
    require([figures[k] for k in ("known", "image", "draw", "rub", "rare", "verified")] == [24756, 21366, 21608, 17190, 600, 0], "Image controls")
    require([figures[k] for k in ("groups", "base", "prior", "joint", "five")] == [341, 105, 149, 158, 231], "Context controls")
    require([figures[k] for k in ("draws", "extreme", "wrongNumbers", "cuts", "drop", "external")] == [1820, 1261, 89, 14, 5, 6], "Uncertainty checks")
    require(sum(a["five"] for a in health["components"] if a["z"] == "疒" and a["mode"] == "near") == 0, "Whole-form rival")
    require([figures[k] for k in ("dates", "datesN", "vertical", "starts")] == [76, 77, 3517, 3518], "Order checks")

    dream = load(55)
    require(dream["reader"]["dictionary"] - health["reader"]["dictionary"] == 35, "Dream dictionary")
    require([dream["reader"][k] for k in ("pages", "positions", "cases")] == [50, 297, 8], "Dream passages")
    require(dream["targets"][0]["candidate"] == "妻", "Disputed wife graph")
    figures = dream["figures"]
    require([figures[k] for k in ("n", "lines", "base", "imageLines", "joint", "jointLines")] == [3692, 576, 3332, 334, 3415, 381], "Hidden passages")
    require(figures["joint"] == figures["base"] + figures["gain"] - figures["lost"], "Context gains")
    require([figures[k] for k in ("agreement", "complete", "blank", "positions", "valid", "verified")] == [79, 77, 21, 251, 233, 0], "Reading limits")
    require([figures[k] for k in ("words", "right", "dates", "days", "rescued", "dropped")] == [381, 361, 261, 264, 12, 7], "Dream checks")
    require([row["hit"] for row in dream["clipping"] if row["group"] == "marker"] == [46, 10, 3, 0], "Clipped bird forms")

    crest = load(56)
    require(crest["reader"]["dictionary"] - dream["reader"]["dictionary"] == 28, "Dream phrases")
    require([crest["reader"][k] for k in ("pages", "positions", "cases")] == [32, 239, 8], "Dream scope")
    figures = crest["figures"]
    require([figures[k] for k in ("hd", "before", "gallery", "after")] == [1523, 1277, 1347, 1351], "HD holdout")
    require([figures[k] for k in ("known", "raw", "recentred")] == [23159, 14406, 15079], "Crops")
    require(figures["raw"] + figures["wins"] - figures["losses"] == figures["recentred"], "Edge changes")
    require([figures[k] for k in ("afterDream", "first", "contentN", "content")] == [16, 5, 5, 0], "Dream limits")
    require([figures[k] for k in ("open", "selected", "labelled", "false", "unseen")] == [3433, 250, 54, 7, 300], "Screening")
    require(crest["targets"][1]["candidate"] == "目", "Eye reading")

    hunt = load(57)
    require(hunt["reader"]["dictionary"] - crest["reader"]["dictionary"] == 19, "Hunting phrases")
    require([hunt["reader"][k] for k in ("pages", "positions", "records", "cases")] == [41, 322, 38, 8], "Hunter scope")
    scores = hunt["figures"]
    require([scores[k] for k in ("total", "old", "new")] == [36674, 31809, 32831], "Animal model")
    require(scores["old"] + scores["gain"] - scores["lost"] == scores["new"], "Paired changes")
    require([scores[k] for k in ("marks", "geometry", "allMarks")] == [1970, 1923, 2075], "Numbers")
    require([scores[k] for k in ("crosses", "crossN", "mistakes", "negative")] == [82, 92, 0, 429], "Compound")
    require([scores[k] for k in ("forkN", "matches", "same", "false")] == [3488, 6, 7, 5], "Forked form")
    require([hunt["targets"][k]["candidate"] for k in (0, 2, 6)] == ["兔", "兕", "陽甲"], "Three readings")

    nets = load(58)
    require(nets["reader"]["dictionary"] - hunt["reader"]["dictionary"] == 26, "Net and forecast phrases")
    require([nets["reader"][k] for k in ("pages", "positions", "records", "cases", "changes")] == [60, 318, 54, 9, 57], "Net review scope")
    figures = nets["figures"]
    require([figures[k] for k in ("images", "imageN", "pig", "qiu")] == [871, 965, 203, 88], "Animal and forecast controls")
    require([figures[k] for k in ("exact", "total", "fresh", "freshN")] == [9773, 24424, 8911, 22374], "Forecast holdout")
    actions = {r["mode"]: r["ok"] for r in nets["actions"] if r["group"] == "往逐豕"}
    require([actions[k] for k in ("verbs", "next", "short", "blind")] == [3, 0, 3, 0], "Quarry omission")
    require(figures["formula"] == 1 and figures["families"] == 5, "Independent forecast groups")
    require([nets["targets"][k]["candidate"] for k in (0, 1, 2, 3, 8)] == ["網", "豕", "䍡", "罞", "無"], "Proposed readings")


def check_archive_notes(labels):
    """Check known-sign totals and publication boundaries without executing notebooks."""
    a, b, c = (json.loads((RESULTS / f"V5-Patch-{n}.json").read_text(encoding="utf8"))
               for n in (59, 60, 61))
    for run, study in zip(("91", "92", "93"), (a, b, c)):
        require(study["release"] == labels[run]["name"] and study["new_readings"] == 0,
                f"Unresolved readings in run {run}")
    for key in ("known", "supplementary"):
        v = a[key]
        require(v["answered"] == v["correct"] == v["positions"] - v["abstained"], "Coverage of image checks")
    images = a["image_pairs"]
    require(images["original"]["kept"] == 7314 and images["same_label_rubbing"]["kept"] == 110,
            "Original and substituted images")
    fit = b["training"]
    require(sum(fit[k] for k in ("paired_passages", "single_passages", "background_passages", "supplementary_ocr_spans"))
            == fit["passage_units"] == 2050, "Training units")
    require(fit["full_model_images"] == fit["full_model_originals"] + fit["full_model_alternate_images"] == 33649,
            "Eligible and fitted views")
    for key, baseline, joint, changes, n in [
        ("paired", "short_context", "long_context", "long_vs_short", 2721),
        ("blind", "shape", "joint", "joint_vs_shape", 202)
    ]:
        v = b[key]
        z = v[changes]
        require(v["positions"] == n and v[baseline] + z["recovered"] - z["lost"] == v[joint],
                f"Net gain on {key}")
        require(abs((v[joint] - v[baseline]) / n - z["accuracy_delta"]) < 1e-6, f"Accuracy delta in {key}")
    ordinary = b["paired_ordinary_words"]
    require([ordinary[k] for k in ("positions", "long_context", "short_context")] == [458, 398, 399],
            "Ordinary-word comparison")
    require(sum(b["open_search"]["review"].values()) == b["open_search"]["eligible"] == 318,
            "Catalogue review of the word search")
    require(b["rankings"]["passages"] == 17150 and b["rankings"]["penalized"] == 4, "Passage ranking changes")
    for key, n, hits in (("single", 1745, 1666), ("compound", 213, 107)):
        v = c["components"][key]
        require(v["n"] == n and v["correct"] == hits <= v["top3"] <= n, f"Component study {key}")
    require(c["enclosure"]["both_views_support"] == 1 and c["enclosure"]["independent_families"] == 3,
            "Enclosure evidence")
    require(c["unmapped"]["recurring_forms"] == 114 and c["unmapped"]["three_eligible_long"] == 13,
            "Recurring signs")
    book_dir = ROOT / "notebooks"
    notebooks = sorted(book_dir.glob("[0-9][0-9]-*.ipynb"))
    require(len(notebooks) >= 62 and notebooks[61].name == "62-bronze.ipynb", "V7 notebook")
    require(len(notebooks) >= 63 and notebooks[62].name == "63-marks.ipynb", "V7.1 notebook")
    require(len(notebooks) >= 64 and notebooks[63].name == "64-checks.ipynb", "V7.2 notebook")
    require(len(notebooks) >= 65 and notebooks[64].name == "65-roles.ipynb", "V7.3 notebook")
    require(len(notebooks) >= 66 and notebooks[65].name == "66-lower-marks.ipynb", "V7.4 notebook")
    require(len(notebooks) >= 67 and notebooks[66].name == "67-print-order.ipynb", "V7.5 notebook")
    require(len(notebooks) >= 68 and notebooks[67].name == "68-folios.ipynb", "V7.6 notebook")
    require(len(notebooks) >= 69 and notebooks[68].name == "69-shared-sources.ipynb", "V7.7 notebook")
    require(len(notebooks) >= 70 and notebooks[69].name == "70-across-bones.ipynb", "Repeated settings notebook")
    require(len(notebooks) >= 71 and notebooks[70].name == "71-missing-answer.ipynb", "Answer removal notebook")
    require(len(notebooks) >= 72 and notebooks[71].name == "72-paired-evidence.ipynb", "Paired evidence notebook")
    require(len(notebooks) >= 73 and notebooks[72].name == "73-open-options.ipynb", "Open options notebook")
    require(len(notebooks) >= 74 and notebooks[73].name == "74-mark-windows.ipynb", "Mark comparison notebook")
    require(len(notebooks) >= 75 and notebooks[74].name == "75-context-holdout.ipynb", "Context holdout notebook")
    require(len(notebooks) >= 76 and notebooks[75].name == "76-shared-vote.ipynb", "Shared vote notebook")
    require(len(notebooks) >= 77 and notebooks[76].name == "77-source-removal.ipynb", "Source removal notebook")
    require(len(notebooks) >= 78 and notebooks[77].name == "78-form-transfer.ipynb", "Written form notebook")
    require(c["reader"]["public_notebooks"] == 4, "Original notebook series")
    d = json.loads((RESULTS / "V5-Patch-62.json").read_text(encoding="utf8"))
    require(d["release"] == labels["94"]["name"] and d["new_readings"] == 0, "Open comparisons")
    require(d["reader"]["public_notebooks"] == 5, "Reference study notebook count")
    e = json.loads((RESULTS / "V5-Patch-63.json").read_text(encoding="utf8"))
    require(e["release"] == labels["95"]["name"] and e["rank_changes"] == e["new_readings"] == 0,
            "Test of the proposed reading")
    require(e["public_notebooks"] == 6, "Sixth research notebook")
    f = json.loads((RESULTS / "V5-Patch-64.json").read_text(encoding="utf8"))
    require(f["public_notebooks"] == 7, "Seventh research notebook")
    variant = json.loads((RESULTS / "V5-Patch-65.json").read_text(encoding="utf8"))
    context = json.loads((RESULTS / "V5-Patch-65-context.json").read_text(encoding="utf8"))
    require(variant["public_notebooks"] == 8, "Eighth notebook")
    study = json.loads((RESULTS / "V5-Patch-66.json").read_text(encoding="utf8"))
    require(study["public_notebooks"] == 9, "Ninth research notebook")
    audit = json.loads((RESULTS / "V5-Patch-67.json").read_text(encoding="utf8"))
    require(audit["public_notebooks"] == 10, "Tenth notebook")
    study11 = json.loads((RESULTS / "V5-Patch-68.json").read_text(encoding="utf8"))
    require(study11["release"] == labels["100"]["name"], "Notebook 11")
    study12 = json.loads((RESULTS / "V5-Patch-69.json").read_text(encoding="utf8"))
    require(study12["release"] == labels["101"]["name"], "Notebook 12")
    study13 = json.loads((RESULTS / "V5-Patch-70.json").read_text(encoding="utf8"))
    require(study13["release"] == labels["102"]["name"], "Notebook 13")
    study14 = json.loads((RESULTS / "V5-Patch-71.json").read_text(encoding="utf8"))
    require(study14["release"] == labels["103"]["name"], "Notebook 14")
    study15 = json.loads((RESULTS / "V5-Patch-72.json").read_text(encoding="utf8"))
    require(study15["release"] == labels["104"]["name"], "Notebook 15")
    study16 = json.loads((RESULTS / "V5-Patch-73.json").read_text(encoding="utf8"))
    require(study16["release"] == labels["105"]["name"], "Notebook 16")
    study17 = json.loads((RESULTS / "V5-Patch-74.json").read_text(encoding="utf8"))
    require(study17["public_notebooks"] == 17
            and labels["106"]["name"] == study17["release"], "Notebook 17")
    whole = study17["whole"]
    require(sum(sum(row) for row in study17["optimization"]["steps"].values())
            == study17["optimization"]["updates"] == 81240, "GPU training steps")
    for key in ("n", "present", "basic", "earlier", "selected", "gained", "lost"):
        require(sum(panel["test"][key] for panel in study17["panel"].values()) == whole[key],
                f"Held rubbing panels, {key}")
    bins = study17["family_bins"]["rows"]
    require(sum(count for n, up, down, both, count in bins) == study17["interval"]["families"]
            and sum(n * count for n, up, down, both, count in bins) == whole["n"]
            and sum((up + both) * count for n, up, down, both, count in bins) == whole["selected"]
            and sum((down + both) * count for n, up, down, both, count in bins) == whole["basic"],
            "Family histogram and known signs")
    require(whole["gained"] - whole["lost"] == whole["selected"] - whole["basic"] == 378
            and whole["selected"] - whole["earlier"] == 8, "Net and incremental gains")
    require(study17["new_forms"]["initial"] - study17["new_forms"]["automatic"] == 7,
            "Unfamiliar forms remain a separate regression")
    for kind, counts in study17["stroke_assay"].items():
        current = counts["adjusted"]
        selection = current["selection"]
        require(current["initial"] == counts["initial"]["model"]
                and current["aligned"] - current["initial"]
                == current["delta"]["gained"] - current["delta"]["lost"]
                and selection["correct"] + selection["wrong"] + selection["deferred"] == current["n"]
                and sum(x["substitutions"] for x in counts["held"].values()) == current["substitutions"]
                and counts["passed"] == (kind == "separate"), f"Component controls, {kind}")
    for key in ("plate", "cross"):
        panel = study17["verifier"][key]
        trained = panel["specialist"]["all"]
        paired = panel["paired"]["all"]
        require(paired["n"] == trained["n"] and trained["rubbing"] == trained["bothRight"] + trained["rubbingOnly"]
                and paired["both"] == trained["bothRight"] + trained["pairedOnly"], f"Repeat trials, {key}")
    gallery = study17["reference"]
    require(sum(row["absentChoice"] for row in gallery["candidates"].values()) == gallery["absent"]
            and gallery["choice"]["correct"] + gallery["choice"]["wrongIn"] + gallery["choice"]["wrongOutside"]
            == gallery["choice"]["answers"] and not gallery["eligible"], "Out-of-list cases")
    for key, scores in study17["passage_tests"].items():
        require(scores["n"] == scores["better"] + scores["worse"] + scores["same"], f"Passage scores, {key}")
    require(study17["assisted"]["separate"]["supported"] == 67
            and study17["passages_with_parts"] == 66 and study17["sign"]["components"]["families"] == 2
            and sum(study17["sign"]["grammar"].values()) == study17["sign"]["frame"]["n"]
            and study17["largest_vote"] < study17["minimum_families"]
            and study17["translation_rewrites"] == study17["new_readings"] == 0, "No reading promoted")
    fits = study16["fits"]
    require(len(fits) == study16["folds"] + 1 and sum(x["hidden"] for x in fits.values()) == fits["all"]["classes"]
            and all(x["classes"] + x["hidden"] == fits["all"]["classes"] for x in fits.values()), "Vocabulary partitions")
    for key, test in study16["tests"].items():
        n = test["full"]["included"]
        require(test["full"]["n"] == study16["panels"][key]["positions"]
                and sum(test["omissionTransition"].values()) == n
                and sum(test["retentionTransition"].values()) == 4 * n, "Matched omissions")
        for method in ("remove", "relearn"):
            for band, size in (("omitted", n), ("available", 4 * n)):
                counts = test[method][band]["overall"]
                require(counts["n"] == size and counts["right"] + counts["errors"] == counts["selected"]
                        and counts["selected"] <= size, "Position decisions")
                if band == "omitted":
                    require(counts["right"] == 0, "No missing answer can win")
        change = test["omissionTransition"]
        require(test["relearn"]["omitted"]["overall"]["errors"] == change.get("wrong to wrong", 0)
                + change.get("defer to wrong", 0), "New omission errors")
        require(test["remove"]["omitted"]["overall"]["errors"] == change.get("wrong to wrong", 0)
                + change.get("wrong to defer", 0), "Original omission errors")
    require(not study16["promoted"] and not study16["open"]["replacements"]
            and study16["open"]["joint_max"] < 8 and not study16["open"]["pass_all"]
            and not study16["new_readings"] and not study16["translation_rewrites"], "Unresolved words remain open")
    additions = study16["sources"]
    require(additions["bytes"] == additions["books"]["additional_bytes"] + additions["museum"]["bytes"]
            + additions["photographs"]["bytes"] and additions["labels"] == additions["additional_votes"] == 0,
            "Image-only comparisons")
    visual = study15["whole"]
    decision = {}
    for name in ("fresh", "long"):
        for mode in ("full", "masked"):
            group = visual["panels"][name][mode]["positions"]
            base = group["prior"]["all"]
            new = group["on"]["all"]
            for arm in group.values():
                row = arm["all"]
                require(row["kept"] + row["added"] == row["selected"] - row["wrong"] and
                        row["kept"] + row["lost"] == base["selected"] - base["wrong"] and
                        row["wrong"] == base["wrong"] - row["stopped"] + row["introduced"],
                        "Selection differences must reconcile")
            decision[name + mode] = (new["wrong"] < base["wrong"] if name == "long"
                                     else new["wrong"] <= base["wrong"])
            if (name, mode) == ("long", "full"):
                decision["retained"] = new["kept"] * 100 >= 95 * (base["selected"] - base["wrong"])
    variants = visual["panels"]["known"]["full"]["forms"]
    decision["unfamiliar"] = variants["on"]["first"] >= variants["prior"]["first"]
    require(decision == visual["eligible"]["checks"] and not all(decision.values())
            and not visual["eligible"]["safe"], "Rejected whole-sign trial")
    slots = study15["slots"]
    require(sum(slots["heldClasses"]) == visual["rankedLabels"] == 360, "Word fold coverage")
    for sample in slots["panels"].values():
        for key in ("full", "reduced"):
            records = sample[key]["categories"]
            require(sum(x["gold"] for x in records.values()) == sample["n"]
                    == sum(x["guessed"] for x in records.values()), "Context test coverage")
            require(all(0 <= x["right"] <= min(x["correct"], x["selected"]) <= x["guessed"]
                        for x in records.values()), "Context category counts")
    offering = slots["open"]["offering"]
    require(offering["strong"] == 1 and offering["support"] * 3 < 2 * offering["n"]
            and not offering["screen"] and not slots["open"]["passes"], "One repeated formula")
    held = study15["order"]["held"]
    require(held["strict"]["hits"] == held["baseline"]["hits"] + held["link_gained"] - held["link_lost"]
            and held["new_steps"] == held["link_gained"] + held["incorrect_new_steps"], "Reading-order changes")
    sources = study15["sources"]
    require(sources["menzies_bytes"] + sources["museum_bytes"] == sources["original_bytes"]
            and sources["new_translation_votes"] == sources["training_eligible"] == 0, "New views only")
    require(not any(study15[k] for k in ("new_readings", "automatic_order", "translation_rewrites")),
            "Exploratory results stayed separate")
    refusal = study14["refusal"]
    for scores in refusal["panels"].values():
        for section in ("full", "masked"):
            if section not in scores:
                continue
            r = scores[section]["all"]
            require(r["first"] == r["fixed"] + len(r["gained"]) - len(r["lost"]),
                    "Paired changes must add up")
            require(0 <= r["selected"] <= r["n"] and r["first"] <= r["three"] <= r["available"],
                    "Candidate ranks and nonblank selections")
            if section == "masked":
                require(r["selected"] == 0, "No masked group should have crossed the cutoff")
    missing = refusal["panels"]["absent"]["full"]["all"]
    require(missing["n"] == missing["blank"] == 64, "Natural absence test")
    moon = refusal["moonControl"]
    require(8 <= moon["common"] < moon["n"] * 2 / 3 and moon["score"] < refusal["threshold"]
            and not moon["certified"], "Repeated false alternative rejected")
    extra = refusal["longer"]["full"]
    positions = extra["positions"]["all"]
    require(positions["selected"] + positions["abstain"] == positions["n"] == 8399 and
            positions["wrong"] == 100, "Long position coverage and errors")
    require(extra["forms"]["all"]["confirmed"] == len(refusal["recognized"]) == 10 and
            not extra["forms"]["unseenShape"]["confirmed"], "Strong known examples")
    screened = refusal["survey"]["panels"]
    require(screened["longOnly"]["n"] == 3 and screened["recurring"]["n"] == 22 and
            not any(t["confirmed"] for t in screened.values()) and not study14["new_readings"],
            "Recurring signs remain unconfirmed")
    require(sum(v["illustrations"] for v in refusal["familiesPerCase"].values()) == 18,
            "Visual examples count once per family")
    require(not study14["automatic_order"] and not study14["order"]["approved"], "Order trial stayed offline")
    for view in refusal["calibration"].values():
        require(view["original"] + view["extra"] + view["absent"] == view["positions"],
                "Word availability in each partition")
    require(sum(item["bytes"] for item in study14["sources"]["kyoto"]["by_kind"].values()) ==
            study14["sources"]["kyoto"]["bytes"], "Intake bytes")
    experiment13 = study13["models"]
    basics13 = experiment13["summary"]
    require(basics13["classes"] - basics13["newLabels"] == 219 and basics13["extraPairs"] == 869,
            "Supplementary vocabulary and image counts")
    tests13 = experiment13["studies"]
    require(tests13["known"]["total"]["joint"]["first"] == 41 and
            tests13["known"]["priorSet"]["joint"]["first"] == 42, "Fixed-network answer removal")
    require(tests13["extended"]["total"]["joint"]["first"] == 52 and
            sum(tests13[panel]["total"]["forms"] for panel in ("extended", "absent")) == 131,
            "Previously absent choices")
    for group13 in study13["comparisons"].values():
        for item13 in group13["words"].values():
            require(item13["common"] <= min(item13[k] for k in ("grammar","shape","drawing","rubbing")),
                    "Common support must occur in all channels")
            require(item13["common"] < 8 and 1 <= item13["rank"] <= 360, "No confirmed proposal")
    lines13 = study13["sequence"]
    survey13 = lines13["survey"]
    require(survey13["query"]["new_line_references"] == survey13["query"]["new_sequences"] +
            survey13["sharedReferences"] == 1265, "Duplicate sequence pointers")
    controls13 = [lines13["expanded"][k]["search"]["all"] for k in ("complete", "partial")]
    controls13 += [lines13["held"][k]["all"]["search"] for k in ("newBatch", "outsideOldPanel")]
    require(sum(row["errors"] for row in controls13) == lines13["controls"]["different"] == 8,
            "Wrong matches in disjoint known positions")
    require(lines13["unknown"]["active"]["located"] == 0 and lines13["unknown"]["sibling"]["located"] == 4,
            "Do not transfer evidence between subtypes")
    links13 = study13["order"]["terminal"]
    require(links13["net"] == links13["gains"] - links13["losses"] == 32 and
            links13["boxes"] == links13["placed_boxes"] + links13["false_or_unusable"] == 42,
            "End-of-passage predictions")
    require(study13["accepted_readings"] == study13["photographs"]["independent_votes"] == 0
            and not study13["order_deployed"], "Preserve the earlier labels and order")
    test12 = study12["experiments"]
    panels12 = study12["animal_panel"]
    summary12 = study12["outcome"]
    unique12 = sum(test12[k]["positions"] for k in ("known", "familiar")) + panels12["positions"]
    require(unique12 - panels12["overlap"] == summary12["distinct_scored_positions"] == 5144,
            "Shared animal test positions")
    require(sum(v["positions"] for v in panels12["cases"].values()) == panels12["positions"] == 507,
            "Animal cases with sufficient neighbors")
    for cohort12 in ("known", "familiar"):
        for subset12 in ("totals", "words"):
            view12 = test12[cohort12][subset12]
            hits12 = view12["metrics"]
            require(hits12["adaptive"]["first"] - hits12["fixed"]["first"] ==
                    len(view12["gained"]) - len(view12["lost"]), "Recovered and lost forms")
    require(test12["known"]["totals"]["metrics"]["adaptive"]["first"] == 44 and
            test12["known"]["words"]["metrics"]["adaptive"]["first"] == 9, "Held form recovery")
    require(test12["familiar"]["suppressed"]["calls"]["adaptive"]["review"] == [1, 0],
            "Preserve the false alarm")
    for group12 in summary12["candidate_checks"].values():
        require(not group12["passed"], "No accepted open signs")
        for support12 in group12["words"].values():
            require(0 <= support12["all"] <= support12["both"] <=
                    min(support12["shape"], support12["grammar"]) <= group12["families"],
                    "Same-family evidence")
    pairs12 = study12["order"]["archive"]["pairs"]
    require(sum(pairs12.values()) == 90552 and pairs12["+"] == 46101, "Reader order audit")
    photos12 = study12["photographs"]
    require(sum(a["views"] for a in photos12["collections"].values()) == photos12["retained"] == 100,
            "Photograph views")
    require(photos12["new_sentence_labels"] == 0 and photos12["independent_links"] == 0,
            "No transcriptions or votes from new photography")
    for key, panel in study11["grammar"].items():
        rows = panel["by_family"]
        require(len(rows) == panel["families"], f"Context family count for {key}")
        for k, expected in panel["total"].items():
            require(sum(r[k] for r in rows) == expected, f"Context total {key} {k}")
        require(all(r["marker"] - r["blank"] == r["gained"] - r["lost"] for r in rows),
                f"First-choice changes in {key}")
    known = study11["matched"]
    require(known["forms"] == 60 and known["methods"]["marker_reverse"]["joint"] == [43, 54],
            "Paired image and grammar test")
    guard = study11["controls"]["missing_label"]["marker"]
    require(guard["absent_passes"] == 1 and guard["agreements"] * 3 == guard["families"] * 2,
            "Missing animal label")
    require(study11["open_summary"]["accepted"] == 0, "No new readings")
    require(study11["sources"]["museum"]["independent_votes"] == 0, "Museum sources remain separate")
    require(audit["release"] == labels["99"]["name"], "Source audit release")
    require(audit["new_readings"] == audit["training_label_changes"] == 0, "No automatic changes")
    for cohort, entry in audit["grouping"].items():
        expected = entry["counts"]
        frequencies = entry["occurrences"]
        require(sum(frequencies) == expected["positions"] and len(frequencies) == expected["plates"]
                and all(isinstance(k, int) and k > 0 for k in frequencies), f"Position totals for {cohort}")
        previous = []
        for key in ("source", "ten", "eight", "six"):
            remain = set(range(len(frequencies)))
            groups = []
            for indices in entry["connected"][key]:
                members = set(indices)
                require(len(members) == len(indices) > 1 and members <= remain, f"Partition of {cohort}")
                remain -= members
                groups.append(members)
            groups.extend({i} for i in remain)
            require(len(groups) == expected[key] and all(any(a <= b for b in groups) for a in previous),
                    f"Connected component counts for {cohort}")
            previous = groups
    forecast = audit["grouping"]["forecast"]["counts"]
    require([forecast[k] for k in ("positions", "plates", "source", "ten", "eight", "six")]
            == [32, 22, 21, 13, 10, 6], "Forecast counts")
    require(audit["grouping"]["before_king"]["counts"]["six"] == 1, "Related wording")
    for key, item in audit["layout"].items():
        require(sum(item["displacement"].values()) == item["positions"], f"Layout totals for {key}")
    require(audit["layout"]["controls"]["displacement"] == {"down": 61, "up": 7}, "Direction controls")
    speech = audit["speakers"]
    require(sum(speech["labels"].values()) == speech["edition_zi"] == speech["positions"] == 29 and
            speech["labels"]["巳"] == 21 and speech["reference_editions"] == 1, "Speaker agreement")
    require(sum(audit["catalogue"]["by_prefix"].values()) == audit["catalogue"]["new_ids"] == 1196,
            "Catalogue search keys")
    require(study["release"] == labels["98"]["name"], "Unseen forms release")
    require(study["new_readings"] == study["automatic_merges"] == 0, "Open readings")
    after = study["neighbors"]["after_king"]
    require((after["positions"], after["dream"], after["false_first"]) == (210, 3, [52, 4, 2]), "Neighbor control")
    require(study["protocol"]["output_labels"] == 213 and not study["protocol"]["dream_in_output"],
            "Distinct vocabularies")
    test = study["controls"]
    require([test[k] for k in ("positions", "families", "forms", "shape_top1", "joint_top1", "shape_top3", "joint_top3")]
            == [2968, 929, 60, 42, 42, 52, 48], "Unseen forms")
    support = test["true_support"]["eight"]
    require(support["forms"] == 43 and support["forms_at_two_thirds"] == {"shape": 25, "text": 1, "joint": 0},
            "Family agreement")
    require(study["open"]["forms"] == 21 and study["open"]["eight"] == 6 and
            all(study[k]["accepted"] == 0 for k in ("controls", "absent", "open")), "No automatic readings")
    require(context["release"] == variant["release"] == labels["97"]["name"], "Paired forms release")
    require(variant["new_readings"] == variant["automatic_merges"] == 0, "Open forms stay separate")
    for stage, size, top, proposed, correct in (("known", 60, 44, 12, 12), ("fresh", 68, 58, 12, 10)):
        view = variant["expanded"][stage]
        require((view["retrieval"]["n"], view["retrieval"]["right"]) == (size, top), "Word retrieval")
        require((view["variants"]["called"], view["variants"]["correct"]) == (proposed, correct), "Pairs")
    require(not context["design"]["target_exposed"] and context["design"]["fixed_images"], "Matched context")
    for stage, evidence in (("known", [7, 10, 44, 45]), ("fresh", [9, 14, 60, 60])):
        results = context["tests"][stage]
        got = [results[run]["retrieval"][channel]["right"] for channel in ("language", "joint")
               for run in ("masked", "neighbors")]
        require(got == evidence and results["change"]["visual"]["gain"] == results["change"]["visual"]["loss"] == 0,
                "Restoring neighbors")
    dream = context["candidates"]["neighbors"]["pooled"]["夢"]
    require((dream["rank"]["language"], dream["rank"]["visual"], dream["both"]) == (1, 96, 0), "Competing cues")
    extra = context["sensitivity"]
    require(extra["scores_reproduced"] == 4766 and extra["fresh"]["different"]["displaced"] == 2,
            "Audit of false matches")
    require(f["release"] == labels["96"]["name"] and not f["new_readings"], "Independent evidence")
    known = f["target_test"]
    require([known["summary"]["all"][key] for key in ("n", "covered", "right", "calls", "correct")]
            == [225, 208, 190, 30, 29], "Known forms")
    error = known["error"]
    require((error["expected"], error["leader"], error["stable"], error["families"])
            == ("夕", "月", 9, 9), "Repeated error")
    unknown = f["unmapped"]
    for field, n in (("positions", 51), ("families", 22), ("both", 3)):
        require(sum(row[field] for row in unknown["groups"].values()) == n, field)
    require(unknown["repeated"]["passed"] == 0 and unknown["repeated"]["eight"] == 4, "Open forms")
    widths = ("3", "6", "12", "20")
    for panel, n, scores in (("held", 522, [426, 421, 405, 390]), ("fresh", 167, [137, 138, 133, 127])):
        rows = [f["breadth"]["panels"][panel][key]["fixed"] for key in widths]
        require(all(r["total"] == n and r["right"] == scores[0]+r["gains"]-r["losses"] for r in rows)
                and [r["right"] for r in rows] == scores, "Fixed gallery comparison")
    gallery = f["gallery"]
    require([gallery[k] for k in ("targets", "choices", "slots", "distinct", "plates", "families")]
            == [52, 201, 4381, 848, 759, 743], "Comparison totals")
    for width, supported, calls, correct in (("2", 910, 35, 29), ("3", 273, 17, 16)):
        test = e["grammar"]["held"][width]
        require([test[k] for k in ("n", "has_evidence", "calls", "correct")] == [3422, supported, calls, correct],
                f"Hidden positions with {width} neighbors")
    screening, case = e["screens"], e["example"]
    require(e["open_test"] == dict(tested=318, support=27, calls=3, sources=2, agreement=0, unanimous=0)
            and screening["positions"] == e["open_test"]["tested"], "Unmapped positions")
    require([case[k] for k in ("query", "control", "same_bone", "agree", "alternative", "reference_families")]
            == ["H32397", "H32378", 2, 6, 1, 7], "Counterexample")
    require([case[k] for k in ("positions", "families", "before", "before_families")] == [43, 33, 20, 15],
            "Adjacent characters")
    require(screening["roles_tested"] == 13 and
            screening["merged"] == screening["roles_accepted"] == screening["confirmed"] == 0, "Open forms")
    for group, totals in (("all", [225, 131, 82, 12, 90]), ("lexical", [62, 41, 26, 4, 26])):
        row = e["repeated"]["held"][group]
        require([row[k] for k in ("total", "eligible", "image", "context", "joint")] == totals,
                f"Repeated forms {group}")
    folds, total = e["out_of_fold"]["folds"], e["out_of_fold"]["overall"]
    require(len(folds) == 5 and all(sum(r[k] for r in folds) == total[k] == n
            for k, n in (("n", 11249), ("families", 3030), ("supported", 2000))), "Family splits")
    for rule, right, wrong in (("majority", 99, 5), ("unanimous", 81, 4)):
        require(all(sum(r[rule][k] for r in folds) == total[rule][k] == n
                    for k, n in (("right", right), ("wrong", wrong), ("n", right + wrong))), rule)
    require(e["catalogue"] == dict(checked=29, passages=5135, exact_agreements=0), "Separate catalogue")
    for panel, size, eligible, image, joint in [("held", 878, 621, 372, 444), ("fresh", 269, 191, 97, 140)]:
        study = d["reference"]["runs"][panel]["unfamiliar"]
        metrics, by = study["metrics"], study["by_word"]
        for mode, right in (("image", image), ("joint", joint)):
            scores = metrics[mode]
            require(scores["eligible"] == eligible and eligible + scores["unsupported"] == size == scores["total"],
                    f"Reference coverage for {panel}")
            require(sum(row[mode]["right"] for row in by.values()) == scores["right"] == right,
                    f"Reference character counts for {panel}")
        changes = metrics["change"]
        require(image + changes["wins"] - changes["losses"] == joint, "Paired counts")
        reduced = [r for word, r in by.items() if word not in set("辛酉禍")]
        outcomes = [sum(r[k][v] for r in reduced) for k, v in
                    [("image", "eligible"), ("image", "right"), ("joint", "right")]]
        require(outcomes == ([264, 139, 135] if panel == "held" else [74, 37, 43]), "Selected sensitivity")
    stress = d["stress"]["held"]
    require(stress["retained"] == 620 and stress["filtered"]["metrics"]["joint"]["right"] == 446 and
            stress["no_qi"]["metrics"]["joint"]["right"] == 444, "Removal of shared wording")
    controls = d["region_test"]["metrics"]
    for region, right, errors in [("whole", 1691, 4), ("middle", 1624, 7), ("outer", 1384, 9)]:
        record = controls[region]
        require([record[k] for k in ("total", "correct", "other", "false_calls")] == [1796, right, 850, errors],
                f"Image regions {region}")
    require(d["graph_control"] == {"total": 88, "eligible_unfamiliar": 0, "with_subtype": 82},
            "No transferable subtype test for the vessel graph")
    require(all(not v["passed"] for v in d["enclosure"].values()) and d["reader"]["rank_changes"] == 0,
            "Unresolved enclosure")
    require(d["reader"]["reference_slots"] == 3 * d["reader"]["comparisons"] == 207, "Image comparisons")
    require(d["screen"]["unmapped"] == 933 and d["screen"]["known_checks"] == 2, "Screen denominator")
    study18 = json.loads((RESULTS / "V5-Patch-75.json").read_text(encoding="utf8"))
    require(len(notebooks) >= 19 and labels["107"]["name"] == study18["release"], "Notebook 18")
    require(sum(map(sum, study18["optimization"]["steps"].values())) == study18["optimization"]["updates"]
            == 65250 and study18["optimization"]["fits"] == 15, "GPU studies for the lower enclosure")
    known18 = study18["knownAndOpen"]
    rows18 = study18["source_bins"]["rows"]
    require([sum(row[i] * row[-1] for row in rows18) for i in range(4)] == [6436, 149, 40, 5917]
            and sum(row[-1] for row in rows18) == 603, "Held families and gains")
    for name, block in known18["measured"].items():
        require(block["shape"]["correct"] + block["gained"] - block["lost"] == block["joint"]["correct"],
                f"Context changes for {name}")
    cross18 = study18["earlierScriptTest"]
    require(cross18["shape"]["first"] + cross18["gain"] - cross18["loss"] == cross18["joint"]["first"] == 289
            and cross18["joint"]["pooledFirst"] == 25 and cross18["samples"]["test"]["labels"] == 41,
            "Held words in the bronze comparison")
    box18 = known18["knownLower"]["lower"]
    require([box18[k]["matched"] for k in ("direct", "model", "strict")] == [618, 1257, 418]
            and box18["strict"]["precision"] < study18["comparison"]["strictTarget"],
            "Enclosure targets and the strict false calls")
    ranks18 = known18["options"]["all"]["table"]
    require(ranks18["暮"]["shape"]["rank"] == 1 and ranks18["暮"]["grammar"]["rank"] == 343
            and ranks18["歲"]["shape"]["rank"] == 437 and ranks18["歲"]["grammar"]["rank"] == 1,
            "Image and grammar disagreement")
    p18 = known18["passages"]
    require(p18["gain"] + p18["loss"] + p18["tie"] == p18["n"] == 1293
            and p18["matched"] == known18["measured"]["all"]["joint"]["correct"] == 6066
            and known18["observations"]["hadLongFlag"] < study18["rule"]["minimumLongFamilies"]
            and study18["new_readings"] == study18["translation_rewrites"] == 0, "Passage scores and limits")
    v6 = json.loads((RESULTS / "V6.json").read_text(encoding="utf8"))
    require(v6["release"] == labels["112"]["name"] == "V6" and v6["public_notebooks"] == 19,
            "Character discovery milestone")
    change = v6["modern"]["history"]["previous"]
    require(change["old"] + change["gained"] - change["lost"] == change["now"] == 109
            and change["interval"][0] < 0 < change["interval"][1], "V6 spelling comparison")
    stroke = v6["stroke"]
    require(sum(map(sum, stroke["held"])) == 1774 and sum(stroke["held"][3]) == 59
            and stroke["held"][3][3] == 11 and sum(row[3] for row in stroke["held"]) == 40
            and stroke["overlap"] == 0, "V6 stroke measurements")
    for key, rows in v6["group_rows"].items():
        require(len(rows) == 82 and all(len(row) == len(v6["group_fields"]) for row in rows),
                f"Complete V6 group measurements for {key}")
        repeated = [r for r in rows if r[4] >= 6]
        robust = [r for r in repeated if r[6] and r[7] == 5 and r[8] == 4]
        require(not any(r[5] >= 8 for r in robust), f"Unexpected strict V6 match in {key}")
        if key == "periods":
            require(len(repeated) == 19 and sum(r[3] for r in repeated) == 4 and len(robust) == 15,
                    "V6 repeated and robust matches")
        if key == "periods-omitted":
            require(len(robust) == 11 and not any(r[3] for r in rows), "V6 hidden answers")
    require(v6["case"]["dual"] == 8 and v6["case"]["bothLong"] == 5
            and v6["ritual_frames"]["remainingLong"]["sources"] == 27 and v6["accepted_readings"] == 0,
            "V6 source counts and decision")
    review = json.loads((RESULTS / "V6-reading-review.json").read_text(encoding="utf8"))
    require(review["release"] == "V6" and review["public_notebooks"] == 20,
            "Reading review notebook")
    decision = review["status"]
    require(decision["prior_checks"] == [v6["checked"], v6["required"]]
            and decision["earlier_transcription"] == "升" and not decision["candidate_active"]
            and decision["new_words_verified"] == 0, "Published reading status")
    scope = review["coverage"]
    histogram = dict(scope["family_histogram"])
    require(sum(histogram.values()) == scope["groups"] == 188
            and sum(n for k, n in histogram.items() if k >= scope["threshold"])
            == sum(scope["dispositions"].values()) == 8, "Screened families")
    copies = review["repeat_review"]
    require(copies["wide_above"] - copies["already_grouped"] - copies["rejected_after_review"]
            + copies["reference_only_links"] == copies["additional_links"] == 59
            and copies["prior_units"] - copies["updated_units"] == copies["removed_counts"] == 58,
            "Links and distinct physical groups")
    paths = review["localization"]
    require(paths["geometry_complete"] == 35 and paths["geometry_middle"] == 39
            and paths["families_original"] - paths["families_reviewed"] == 2
            and paths["removed_target_false_acceptances"] == 1, "Localization controls")
    shape = review["spelling"]
    for name, matrix in shape["tables"].items():
        require([sum(row) for row in matrix] == [255] * 3, f"Matched controls for {name}")
    require(sum(row[j] for j, row in enumerate(shape["tables"]["both"])) == 504
            and shape["one_box_fifty"] == [1, 21] and shape["cutoffs"] == [None, None],
            "Boundary test and withheld spelling")
    stroke_test = review["stroke"]
    require(sum(row[0] for row in stroke_test["held"].values()) == 1704
            and stroke_test["held"]["五"][4] == 0 and stroke_test["held"]["帝"][4] == 39
            and stroke_test["open_vessel"][4:] == [3, 0], "Paired stroke comparison")
    require(len(notebooks) >= 21 and notebooks[20].name == "21-eight-bones.ipynb",
            "Eight-family study notebook")
    for i, path in enumerate(notebooks, 1):
        book = json.loads(path.read_text(encoding="utf8"))
        cells = book["cells"]
        require(book["nbformat"] == 4 and "".join(cells[0]["source"]).startswith(f"# {i:02d} · "),
                f"Title and format in {path.name}")
        notes = "\n".join("".join(v["source"]) for v in cells if v["cell_type"] == "markdown")
        require(not re.search(r"^#+.*[?？]", notes, re.M), f"Notebook headings in {path.name}")
        for link in re.findall(r"\]\(([^)]+)\)", notes):
            url = urlsplit(link)
            if url.scheme:
                require(url.scheme == "https", f"Unexpected URL in {path.name}")
                continue
            target = (book_dir / unquote(url.path)).resolve()
            require(ROOT in target.parents and target.is_file(), f"Notebook link in {path.name} to {link}")
            if url.fragment and target.suffix == ".md":
                require(unquote(url.fragment) in section_ids(target), f"Missing section {link}")
        code = [v for v in cells if v["cell_type"] == "code"]
        require(len(code) >= 6, f"Worked examples in {path.name}")
        for j, v in enumerate(code, 1):
            compile("".join(v["source"]), str(path), "exec")
            require(v["execution_count"] == j and v["outputs"] and all(
                part["output_type"] == "stream" and part["name"] == "stdout" for part in v["outputs"]),
                f"Expected saved output in {path.name}, cell {j}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true", help="Rebuild the figures from the published data")
    args = parser.parse_args()
    with (RESULTS / "reading-order.csv").open(encoding="utf-8", newline="") as f:
        rows = [{k: v if k == "release" else int(v) for k, v in row.items()} for row in csv.DictReader(f)]
    summary = json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))
    labels = json.loads((RESULTS / "releases.json").read_text(encoding="utf8"))
    require(all(labels[str(r["archive_run"])]["name"] == r["release"] for r in rows), "Release number mismatch")
    require(len(set(r["name"] for r in labels.values())) == len(labels), "Duplicate release name")
    check_series(labels)
    check_data(rows, summary)
    path = RESULTS / "reading-order.svg"
    image = chart(rows)
    if args.render:
        path.write_text(image, encoding="utf-8")
    require(path.read_text(encoding="utf-8") == image, "Run tools/check.py --render")
    ElementTree.parse(path)
    if __package__:
        from .figure import render
        from .offering import render as render_offering
        from .animal_review import verify
    else:
        from figure import render
        from offering import render as render_offering
        from animal_review import verify
    render(args.render)
    render_offering(offer=summary["offerings22"], write=args.render)
    verify()
    current = json.loads((RESULTS / "V4-Patch-5.json").read_text(encoding="utf8"))
    require(current["release"] == labels["29"]["name"], "Current milestone")
    require(sum(current["catalogue"].values()) == 2449, "Catalogue total")
    require(sum(map(sum, current["family"]["matrix"])) == current["family"]["examples"], "Animal panel")
    require(sum(map(sum, current["status_test"]["table"])) == current["status_test"]["n"], "Status sample")
    for stats in current["order"].values():
        require(stats["after"] - stats["before"] == stats["restored"] - stats["lost"], "Order change")
    study = json.loads((RESULTS / "V5-Patch-7.json").read_text(encoding="utf8"))
    require(study["release"] == labels["39"]["name"], "Plate milestone")
    data = study["images"]
    require(sum(data["status"].values()) == data["regions"] == 2240, "Region inventory")
    require(sum(v["regions"] for v in study["order"].values()) == data["bones"] == 484, "Registered catalogue views")
    for row in study["order"].values():
        require(row["old_hits"] + row["added"] - row["lost"] == row["hits"], "Order balance")
        require(row["hits"] <= row["reachable"] <= row["possible"], "Link bounds")
    signals = study["signs"]
    for key in ("n", "hits", "top3", "broad"):
        require(signals["previous"][key] + signals["additional"][key] == signals["types"][key], "Type split")
    patch = json.loads((RESULTS / "V5-Patch-8.json").read_text(encoding="utf8"))
    require(len(labels) == 127 and patch["release"] == labels["40"]["name"], "Release history")
    roles = patch["roles"]
    for split in roles["results"].values():
        for key in ("places", "recipients", "place", "recipient"):
            require(split["all"][key] == split["ritual"][key] + split["outside"][key], "Role split")
        require(split["all"]["places"] + split["all"]["recipients"] == roles["known"], "Known roles")
        for sub in split.values():
            balanced = (sub["place"] / sub["places"] + sub["recipient"] / sub["recipients"]) / 2
            require(abs(balanced - sub["balanced"]) <= .000051, "Balanced accuracy")
    require(roles["ending"]["without_end"] < .5 < roles["ending"]["archive"], "Ending sensitivity")
    require(patch["actor"]["local"] == {"correct": 0, "total": 8}, "Local prayer controls")
    screen = patch["screen"]
    require(screen["forms"] <= screen["slots"] <= screen["all_occurrences"], "Candidate totals")
    paired = patch["order"]["paired"]
    for part, row in paired.items():
        require(row["old_hits"] == study["order"][part]["hits"], "Previous order")
        require(row["old_hits"] + row["added"] == row["hits"] and not row["lost"], "Preserved links")
        require(row["hits"] <= row["reachable"] <= row["possible"], "Paired link bounds")
    comparison = paired["test"]
    require(comparison["pred"] - comparison["old"] - comparison["added"] == 2, "Unsupported additions")
    require(patch["reader"]["total"] == 17150 and patch["reader"]["rank_changes"] == 0, "Rank scope")
    cross = json.loads((RESULTS / "V5-Patch-9.json").read_text(encoding="utf8"))
    require(cross["release"] == labels["41"]["name"], "Cross-bone milestone")
    for test in ("controls", "types", "exact"):
        scores = cross["grammar"][test]
        require(0 <= scores["hits"] <= scores["three"] <= scores["n"], "Recovery bounds")
    require(cross["secondary"]["n"] == cross["grammar"]["types"]["n"] == 40, "Withheld types")
    campaign = cross["campaign"]
    require(sum(campaign["total"]) == 59 and sum(campaign["hits"]["full"]) == 57, "Campaign controls")
    for row in campaign["hits"].values():
        require(all(0 <= v <= n for v, n in zip(row, campaign["total"])), "Campaign bounds")
    screen = cross["screen"]
    require(screen["consistent"] <= screen["recurring"] <= screen["grouped"] <= screen["usable_positions"], "Cross-bone screen")
    for key, row in cross["order"].items():
        require(row["old_hits"] == study["order"][key]["hits"], "V5.1.7 paths")
        require(row["old_hits"] + row["added"] == row["hits"] and row["lost"] == 0, "Link changes")
    require(cross["reader"]["total"] == 17150 and not cross["reader"]["rank_changes"], "Passage counts")
    shape = json.loads((RESULTS / "V5-Patch-10.json").read_text(encoding="utf8"))
    require(shape["release"] == labels["42"]["name"], "Paired shape milestone")
    for task, expected in [("known", 1158), ("unseen", 4445), ("types", 40), ("sparse", 40)]:
        for trial in shape["tasks"][task].values():
            require(0 <= trial["top1"] <= trial["top3"] <= trial["n"] == expected, "Word test bounds")
    for detail in shape["gallery"].values():
        require(0 <= detail["correct"] <= detail["kept"] <= detail["n"], "Gallery counts")
    leads = shape["screen"]
    require(sum(leads["statuses"].values()) == leads["leads"] == screen["consistent"], "Fifteen leads")
    require(leads["selected"] <= leads["positions"] == 160, "Occurrence totals")
    require(shape["reader"]["total"] == cross["reader"]["total"] and not shape["reader"]["rank_changes"], "Passage ranks")
    for key, row in shape["order"].items():
        require(row["old_hits"] == study["order"][key]["hits"], "Reference paths")
        require(row["old_hits"] + row["added"] == row["hits"] and not row["lost"], "Path preservation")
    parts = json.loads((RESULTS / "V5-Patch-11.json").read_text(encoding="utf8"))
    require(parts["release"] == labels["43"]["name"], "Component study")
    trials = parts["visual"]["controls"]
    for metric in ("n", "top", "three", "whole"):
        require(trials["all"][metric] == trials["names and actions"][metric] + trials["ritual"][metric], "Part totals")
    require(trials["all"]["n"] == parts["visual"]["resampled"]["all"]["n"] == 1800, "Reference comparisons")
    for row in parts["focus"].values():
        require(0 <= row["votes"] <= row["sets"] == 48, "Reference sets")
    for panel in parts["grammar"].values():
        for row in panel.values():
            require(row["hits"] <= min(row["truth"], row["called"]) <= row["n"], "Grammar controls")
    protected = parts["order"]["protected"]
    raw = parts["order"]["raw"]
    require(protected["hits"] == raw["hits"] and protected["pred"] + 1 == raw["pred"], "Separate paths")
    require(parts["order"]["post_hoc"] and parts["reader"]["rank_changes"] == 0, "Comparison scope")
    comparison = json.loads((RESULTS / "V5-Patch-12.json").read_text(encoding="utf8"))
    require(comparison["release"] == labels["44"]["name"], "Cross-bone milestone")
    visual = comparison["visual"]
    require(visual["accepted_correct"] <= visual["accepted"] <= visual["known_positions"] == 1800, "Rejection controls")
    royal = comparison["grammar"]["matched_formula"]
    require(royal["hits"] <= min(royal["truth"], royal["called"]) <= royal["n"], "Ritual context")
    order = comparison["order"]
    require(order["retained"]["predicted"] - order["candidate"]["predicted"] == order["alerts"], "Flagged links")
    require(order["retained"]["hits"] - order["candidate"]["hits"] == order["correct_links_flagged"], "Preserved links")
    require(order["deployed_cuts"] == comparison["reader"]["passage_rank_changes"] == 0, "Stable passage order")
    shapes = json.loads((RESULTS / "V5-Patch-13.json").read_text(encoding="utf8"))
    require(shapes["release"] == labels["45"]["name"], "Handwriting milestone")
    hand = shapes["handwriting"]
    require(hand["adjusted"] == hand["raw"] == 29 < 2 * hand["matched_pairs"], "Style-matched examples")
    clusters = shapes["shape"]
    require(sum(clusters["sizes"].values()) == 39 and sum(clusters["objects"].values()) == 33, "Visual subsets")
    require(clusters["ward_score"] < clusters["ward_threshold"] and clusters["provisional"], "Provisional comparison")
    held_links = shapes["order"]["held"]
    require(held_links["before"] == held_links["after"] == 236 and held_links["changed"] == 0, "Unchanged held-out order")
    require(shapes["reader"]["passage_rank_changes"] == 0, "Passage ranking")
    names = json.loads((RESULTS / "V5-Patch-14.json").read_text(encoding="utf8"))
    require(names["release"] == labels["46"]["name"], "Name and ritual comparison")
    require(not names["name_proxy"]["identity_verified"], "Identity withheld")
    rites = names["rite_controls"]
    require(rites["correct_calls"] <= rites["positives"] <= rites["n"], "Ritual checks")
    require(rites["unseen_rival_positions"] + rites["positives"] == rites["n"], "Withheld alternatives")
    require(sorted(v["joint"] for v in names["fork"]["records"].values()) == [0, 0, 0, 4], "Four forked examples")
    links = names["order"]
    require(links["hits"] == links["prior_hits"] + links["gained"] - links["lost"], "Correct links")
    require(links["links"] == links["prior_links"] + links["added"] - links["removed"], "Spacing overlay")
    require(names["reader"]["rank_changes"] == names["reader"]["confirmed_words"] == 0, "Preserved claims")
    rivals = json.loads((RESULTS / "V5-Patch-15.json").read_text(encoding="utf8"))
    require(rivals["release"] == labels["47"]["name"], "Lookalike milestone")
    unseen = rivals["type_holdout"]
    target = rivals["H22698"]
    for j, field in enumerate(["prior_false", "false"]):
        require(sum(pair[j] >= target["minimum"] for pair in unseen["case_votes"].values()) == unseen[field], "Lookalike votes")
    require(target["both"] < target["minimum"] <= target["first"] == target["runs"], "Open reading")
    extra = rivals["additional"]
    require(extra["positions"] == extra["positives"] + extra["other"] and extra["hits"] <= extra["positives"], "Additional controls")
    paths = rivals["reading_order"]
    require(paths["hits"] == paths["prior_hits"] and paths["links"] + 2 == paths["prior_links"], "Checked links")
    require(paths["optional"] and rivals["reader"]["passage_rank_changes"] == 0, "Review scope")
    calendar = json.loads((RESULTS / "V5-Patch-16.json").read_text(encoding="utf8"))
    require(calendar["release"] == labels["48"]["name"], "Calendar milestone")
    dates = calendar["calendar"]
    require(dates["hits"] == dates["transitions"] == sum(dates["links"].values()) == 7, "Calendar transitions")
    require(dates["full_sequences"] == 2 and dates["exploratory"], "Exploratory sequences")
    require(not calendar["H22698"]["confirmed"] and calendar["H22698"]["rank_zai"] > 10, "Visual uncertainty")
    for row in calendar["record_comparisons"].values():
        require(row["matching"] <= row["comparable"] <= row["records"] <= row["positions"], "Comparison coverage")
    parts = calendar["components"]
    require(parts["synthetic_both"] < parts["natural"]["compound"]["both"], "Compound recovery")
    require(parts["synthetic_intact"] > parts["natural"]["simple"]["both"], "Single sign trade-off")
    require(parts["joint"] <= parts["first_part"] <= calendar["record_comparisons"]["name"]["positions"], "Name hypotheses")
    graph = calendar["reading_order"]
    a, b = graph["baseline"], graph["selected"]
    require(b["hit_links"] == a["hit_links"] + b["gained"] - b["lost"], "Path changes")
    for scores in (a, b):
        f1 = 2 * scores["hit_links"] / (scores["true_links"] + scores["pred_links"])
        require(abs(f1 - scores["F1"]) < 1e-8, "Link F1")
    require(graph["optional"] and b["cross_edges"] > a["cross_edges"], "Optional path policy")
    require(calendar["reader"]["confirmed_words"] == calendar["reader"]["passage_rank_changes"] == 0, "No automatic claims")
    gaps = json.loads((RESULTS / "V5-Patch-17.json").read_text(encoding="utf8"))
    require(gaps["release"] == labels["49"]["name"], "HD comparison milestone")
    role = gaps["role"]
    require(role["proxies"] and role["auto_replacements"] == 0 and role["title_and_date"] == 4, "Context scope")
    for comparison in gaps["controls"]["targets"].values():
        require(comparison["after"] == comparison["before"] + comparison["gained"] - comparison["lost"], "Paired change")
        require(comparison["clusters"] <= comparison["n"], "Cluster count")
        lo, hi = comparison["CI95_pp"]
        require(lo < comparison["delta_pp"] < hi, "Paired interval")
    second = gaps["hidden_pairs"]["2"]["all"]
    require(second["correct"] + second["false"] == second["calls"] and second["positive"] == 13, "Dance test")
    require(not gaps["HD280"]["confirmed"] and gaps["HD280"]["adjusted"] < gaps["image"]["threshold"], "Open HD280")
    require(gaps["reader"]["passage_rank_changes"] == gaps["reader"]["confirmed_words"] == 0, "Reader preservation")
    rub = json.loads((RESULTS / "V5-Patch-18.json").read_text(encoding="utf8"))
    require(rub["release"] == labels["50"]["name"] and rub["archive_pages"] == 994, "Whole rubbings")
    require(not rub["default_changed"] and not rub["calibration"]["met_all_limits"], "Optional status")
    det = rub["detector"]
    require(det["trial"]["hit"] == det["earlier"]["hit"] + det["trial"]["recovered"] - det["trial"]["lost"], "Detection gains")
    for key in ("earlier", "trial", "paired_training", "rubbing_training"):
        row = det[key]
        require(row["hit"] + row["unmatched"] == row["pred"], "Proposed boxes")
        require(row["hit"] + row["misses"] == row["ref"], "Reference boxes")
        require(abs(2 * row["hit"] / (row["ref"] + row["pred"]) - row["F1"]) < 1e-6, "Box F1")
    links = rub["order"]
    left, right = links["earlier"], links["trial"]
    require(right["hit_links"] == left["hit_links"] + right["gained"] - right["lost"], "Path changes")
    require(right["exact"] == left["exact"] + links["recovered_paths"] - links["lost_paths"], "Full path changes")
    require(links["change"]["paired"]["cross_edges"]["lower"] > 0, "Boundary risk disclosed")
    require(rub["secondary"]["images"] == 315 and rub["secondary"]["invalid_boxes"] == 1, "Outside check")
    require(rub["reader"]["order_and_labels"] == rub["diagnostic"]["complete"]["trial_both"] == 308, "Complete transcriptions")
    require(rub["reader"]["confirmed_words"] == rub["reader"]["passage_rank_changes"] == 0, "Preserved evidence")
    dates = json.loads((RESULTS / "V5-Patch-19.json").read_text(encoding="utf8"))
    require(dates["release"] == labels["51"]["name"], "Crescent reading milestone")
    require(dates["reader"]["readings"] == 32 and dates["reader"]["contextual_months"] == 9, "Reading scope")
    for key in ("primary", "simple", "reserved"):
        report = dates["timing"][key]
        cells = report["cells"]
        require(sum(sum(row.values()) for row in cells.values()) == report["n"], "Timing matrix total")
        require(sum(row.get(k, 0) for k, row in cells.items()) == report["correct"], "Timing matrix diagonal")
    require(dates["timing"]["after_yu_months_right"] == 0, "Timing control after yu")
    for model in ("image", "components"):
        test = dates["month"][model]
        require(test["seventh_fused"]["n" if model == "components" else "total"] == 21, "Compact dates")
        require(test["seventh_separate"]["n" if model == "components" else "total"] == 37, "Separated dates")
    order = dates["order"]
    require(order["reverse_votes"] == order["models"] == 30 and not order["default_changed"], "Trial direction")
    require(order["same_layout"]["mean"]["hits"] == order["same_layout"]["shift_rule"]["hits"], "Order baseline")
    require(dates["role"]["exact_name"] is None and dates["reader"]["confirmed_words"] == 0, "Open reading")
    require(dates["reader"]["dictionary_total"] == gaps["reader"]["dictionary_entries"] + dates["reader"]["added_phrases"], "Dictionary history")
    require(dates["reader"]["passage_rank_changes"] == dates["search"]["accepted_open_readings"] == 0, "Conserved scores")
    notes = json.loads((RESULTS / "V5-Patch-20.json").read_text(encoding="utf8"))
    require(notes["release"] == labels["52"]["name"], "Crack notes milestone")
    require(notes["reader"]["readings"] == 52 and notes["reader"]["notes"] == 438, "Corrections and notes")
    require(notes["reader"]["confirmed_words"] == 0 and notes["reader"]["passage_rank_changes"] == 0, "Provisional status")
    controls = notes["placement"]["test"]
    ends = controls["terminal"]
    require(ends["winner"] == ends["near"] + ends["recovered"] - ends["lost"] == 238, "Endpoint comparison")
    require(ends["passed_right"] <= ends["passed"] <= ends["n"] and controls["mark"]["passed"] == 1, "Placement gate")
    block = notes["blocks"]
    for label0 in ("swap", "missing"):
        subset = block["known"][label0]
        require(subset["raw"] == subset["bigrams"] + subset["recovered"] - subset["lost"], "Order contrast")
    require(block["physical"]["test"]["position"] == block["physical"]["test"]["n"] == 174, "Two-choice test")
    require(not block["default_changed"], "Reading order comparison stays optional")
    aux = notes["notes"]
    require(aux["complete_sentence"] + aux["complete_outside"] == aux["horizontal"] == 28, "Complete groups")
    require(aux["sentence"] + aux["outside"] == 31 and aux["groups"] == 30, "Annotation coverage")
    require(notes["family"]["HD391"]["drawing"]["separated"] and notes["family"]["HD391"]["paired"]["separated"], "Dance comparison")
    require(notes["negative"]["inventory"]["n"] == sum(r["n"] for r in notes["negative"]["groups"].values()), "Inventory scope")
    require(notes["components"]["test"]["drawing"]["unseen"]["n"] == 2198 and notes["components"]["direct_accepted"] == 0, "Shape evidence")
    paths = json.loads((RESULTS / "V5-Patch-21.json").read_text(encoding="utf8"))
    require(paths["release"] == labels["53"]["name"], "Rubbing comparison milestone")
    earlier = paths["metrics"]["patch18"]
    chosen = paths["metrics"][paths["primary"]]
    details = paths["counts"]
    require(chosen["exact"] == earlier["exact"] + details["complete_gained"] - details["complete_lost"] == 664, "Paths")
    require(chosen["hit_links"] == earlier["hit_links"] + details["gained"] - details["lost"] == 5081, "Correct neighbors")
    require(chosen["splits"] == 232 and chosen["cross_edges"] == 105, "Boundary counts")
    require(details["after_joint"] == details["before_joint"] + details["joint_gained"] - details["joint_lost"] == 311, "Labels and order")
    require(details["scored_changes"] == 27 and paths["reader"]["visual_ranks"] == chosen["sequences"] == 1569, "Visual ranking")
    require(paths["reader"]["archive_ranks_changed"] == 0 and not paths["reader"]["default_order_changed"], "Archive preservation")
    require(paths["training"]["test_pages"] == 994 and paths["bootstrap"]["units"] == 990 and len(paths["metrics"]) == 13, "Cohort")
    safety = json.loads((RESULTS / "V5-Patch-22.json").read_text(encoding="utf8"))
    require(safety["release"] == labels["54"]["name"], "Safety questions milestone")
    sr = safety["reader"]
    require(sr["passages"] == 17150 and sr["readings"] == 77 and sr["positions"] == 1363, "Reader coverage")
    require(sr["strict"] == 2 and sr["confirmed_words"] == sr["archive_ranks_changed"] == 0, "Unresolved signs")
    g = safety["grammar"]
    require(g["known"]["wuw"]["correct_family"] == 158 and g["known"]["wuw"]["passed"] == 160, "Family test")
    require(g["adversarial"]["n"] == 9 and g["adversarial"]["exact"] == 0, "Exceptions")
    require(g["query"]["full"]["ten"]["passed"] == sr["accepted_contexts"] == 73, "Eligible interpretations")
    ri = safety["recognition"]
    jj = ri["control"]
    require(jj["joint"] == jj["shape"] + jj["recovered"] - jj["lost"] == 13947, "Joint label comparison")
    require(ri["target_accepts"] == 0 and not ri["parts"]["passed"], "Withheld assignments")
    follow = safety["follow_up"]
    rb = follow["rubbing"]
    require(rb["all"]["n"] == jj["samples"] == 14462 and follow["changed"] == 2575, "Held positions")
    for segment in ("all", "low", "higher"):
        subset = rb[segment]
        require(subset["pred"] == subset["raw"] + subset["recovered"] - subset["lost"], "Rubbing changes")
    require(rb["all"]["pred"] == rb["low"]["pred"] + rb["higher"]["pred"] == 12643, "Rubbing totals")
    context = context_chart(g["query"])
    chart_path = RESULTS / "ten-day-context.svg"
    if args.render:
        chart_path.write_text(context, encoding="utf-8", newline="\n")
    require(chart_path.read_text(encoding="utf-8") == context, "Rebuild the context chart with --render")
    ElementTree.parse(chart_path)
    guide = (ROOT / "docs/patch-guide.md").read_text(encoding="utf-8")
    listed = re.findall(r"^\| \*\*(V\d+(?:\.\d+){0,2})\*\* \|", guide, re.M)
    require(sorted(listed) == sorted(entry["name"] for entry in labels.values()), "Patch guide coverage")
    check_patch_23(labels)
    check_patch_24(labels)
    check_patch_25(labels)
    check_patch_26(labels)
    check_patch_27(labels)
    check_patch_28(labels)
    check_patch_29(labels)
    check_patch_30(labels)
    check_patch_31(labels)
    check_readings(labels)
    check_archive_notes(labels)
    if __package__:
        from .eight_bones import check as check_eight_bones
    else:
        from eight_bones import check as check_eight_bones
    check_eight_bones(render=args.render)
    if __package__:
        from .reading_audit import check as check_reading_audit
    else:
        from reading_audit import check as check_reading_audit
    check_reading_audit()
    if __package__:
        from .repeated_references import check as check_repeated_references
    else:
        from repeated_references import check as check_repeated_references
    check_repeated_references()
    if __package__:
        from .meaning_checks import check as check_meanings
    else:
        from meaning_checks import check as check_meanings
    check_meanings()
    if __package__:
        from .rare_readings import check as check_rare_readings
    else:
        from rare_readings import check as check_rare_readings
    check_rare_readings()
    if __package__:
        from .joined_signs import check as check_joined_signs
    else:
        from joined_signs import check as check_joined_signs
    check_joined_signs()
    if __package__:
        from .missing_labels import check as check_missing_labels
    else:
        from missing_labels import check as check_missing_labels
    check_missing_labels()
    if __package__:
        from .form_context import check as check_form_context
    else:
        from form_context import check as check_form_context
    check_form_context()
    if __package__:
        from .source_agreement import check as check_source_agreement
    else:
        from source_agreement import check as check_source_agreement
    check_source_agreement()
    if __package__:
        from .source_coverage import check as check_source_coverage
    else:
        from source_coverage import check as check_source_coverage
    check_source_coverage()
    if __package__:
        from .offering_lists import check as check_offering_lists
    else:
        from offering_lists import check as check_offering_lists
    check_offering_lists()
    if __package__:
        from .written_units import check as check_written_units
    else:
        from written_units import check as check_written_units
    check_written_units()
    if __package__:
        from .sound_clues import check as check_sound_clues
    else:
        from sound_clues import check as check_sound_clues
    check_sound_clues()
    if __package__:
        from .rain_check import check as check_rain
    else:
        from rain_check import check as check_rain
    check_rain()
    if __package__:
        from .prayer_check import check as check_prayer
    else:
        from prayer_check import check as check_prayer
    check_prayer()
    if __package__:
        from .same_words import check as check_words
    else:
        from same_words import check as check_words
    check_words()
    if __package__:
        from .words_around import check as check_surrounding
    else:
        from words_around import check as check_surrounding
    check_surrounding()
    if __package__:
        from .independent_examples import check as check_independent
    else:
        from independent_examples import check as check_independent
    check_independent()
    if __package__:
        from .when_outlines_match import check as check_outlines
    else:
        from when_outlines_match import check as check_outlines
    check_outlines()
    if __package__:
        from .missing_answers import check as check_missing_answers
    else:
        from missing_answers import check as check_missing_answers
    check_missing_answers()
    if __package__:
        from .earlier_prints import check as check_earlier_prints
    else:
        from earlier_prints import check as check_earlier_prints
    check_earlier_prints()
    if __package__:
        from .two_dates import check as check_two_dates
    else:
        from two_dates import check as check_two_dates
    check_two_dates()
    if __package__:
        from .neighbor_control import check as check_neighbor_control
    else:
        from neighbor_control import check as check_neighbor_control
    check_neighbor_control()
    if __package__:
        from .rare_signs import check as check_rare_signs
    else:
        from rare_signs import check as check_rare_signs
    check_rare_signs()
    if __package__:
        from .combined_evidence import check as check_combined
    else:
        from combined_evidence import check as check_combined
    check_combined()
    if __package__:
        from .image_rivals import check as check_rivals
    else:
        from image_rivals import check as check_rivals
    check_rivals()
    if __package__:
        from .restoring_neighbors import check as check_neighbors
    else:
        from restoring_neighbors import check as check_neighbors
    check_neighbors()
    if __package__:
        from .grammar_check import check as check_grammar
    else:
        from grammar_check import check as check_grammar
    check_grammar()
    if __package__:
        from .grammar_cues import check as check_cues
    else:
        from grammar_cues import check as check_cues
    check_cues()
    if __package__:
        from .clause_and_form import check as check_form
    else:
        from clause_and_form import check as check_form
    check_form()
    if __package__:
        from .independent_comparisons import check as check_groups
    else:
        from independent_comparisons import check as check_groups
    check_groups()
    if __package__:
        from .unfamiliar_spellings import check as check_bundles
    else:
        from unfamiliar_spellings import check as check_bundles
    check_bundles()
    if __package__:
        from .dates_and_actions import check as check_dates
    else:
        from dates_and_actions import check as check_dates
    check_dates()
    if __package__:
        from .picture_index import check as check_addresses
    else:
        from picture_index import check as check_addresses
    check_addresses()
    if __package__:
        from .eight_sources import check as check_eight
    else:
        from eight_sources import check as check_eight
    check_eight()
    if __package__:
        from .visible_marker import check as check_marker
    else:
        from visible_marker import check as check_marker
    check_marker()
    if __package__:
        from .written_forms import check as check_forms
    else:
        from written_forms import check as check_forms
    check_forms()
    if __package__:
        from .animal_context import check as check_animals
    else:
        from animal_context import check as check_animals
    check_animals()
    if __package__:
        from .parallel_passages import check as check_parallels
    else:
        from parallel_passages import check as check_parallels
    check_parallels()
    if __package__:
        from .command_roles import check as check_commands
    else:
        from command_roles import check as check_commands
    check_commands()
    if __package__:
        from .rejection import check as check_rejection
    else:
        from rejection import check as check_rejection
    check_rejection()
    require(labels["113"]["name"] == "V7" and labels["113"]["version"] == 7, "V7 label")
    if __package__:
        from .bronze import verify_files as verify_bronze_files
    else:
        from bronze import verify_files as verify_bronze_files
    verify_bronze_files()
    require(labels["114"]["name"] == "V7.1" and labels["114"]["patch"] == 1 and
            labels["114"]["phase"] == labels["113"]["phase"], "V7.1 label")
    if __package__:
        from .marks import verify_files as verify_mark_files
    else:
        from marks import verify_files as verify_mark_files
    verify_mark_files()
    require(labels["115"]["name"] == "V7.2" and labels["115"]["patch"] == 2 and
            labels["115"]["phase"] == labels["113"]["phase"], "V7.2 label")
    if __package__:
        from .checks import verify_files as verify_reading_files
    else:
        from checks import verify_files as verify_reading_files
    verify_reading_files()
    require(labels["116"]["name"] == "V7.3" and labels["116"]["patch"] == 3 and
            labels["116"]["phase"] == labels["113"]["phase"], "V7.3 label")
    if __package__:
        from .roles import verify_files as verify_role_files
    else:
        from roles import verify_files as verify_role_files
    verify_role_files()
    require(labels["117"]["name"] == "V7.4" and labels["117"]["patch"] == 4 and
            labels["117"]["phase"] == labels["113"]["phase"], "V7.4 label")
    if __package__:
        from .lower_marks import verify_files as verify_mark_files
    else:
        from lower_marks import verify_files as verify_mark_files
    verify_mark_files()
    require(labels["118"]["name"] == "V7.5" and labels["118"]["patch"] == 5 and
            labels["118"]["phase"] == labels["113"]["phase"], "V7.5 label")
    if __package__:
        from .print_order import verify_files as verify_print_files
    else:
        from print_order import verify_files as verify_print_files
    verify_print_files()
    require(labels["119"]["name"] == "V7.6" and labels["119"]["patch"] == 6 and
            labels["119"]["phase"] == labels["113"]["phase"], "V7.6 label")
    if __package__:
        from .folios import verify_files as verify_folio_files
    else:
        from folios import verify_files as verify_folio_files
    verify_folio_files()
    require(labels["120"]["name"] == "V7.7" and labels["120"]["patch"] == 7 and
            labels["120"]["phase"] == labels["113"]["phase"], "V7.7 label")
    if __package__:
        from .shared_sources import verify_files as verify_source_files
    else:
        from shared_sources import verify_files as verify_source_files
    require(labels["121"]["name"] == "V7.8" and labels["121"]["patch"] == 8 and
            labels["121"]["phase"] == labels["113"]["phase"], "V7.8 label")
    if __package__:
        from .neighbours import verify_files as verify_neighbours
    else:
        from neighbours import verify_files as verify_neighbours
    verify_neighbours()
    if __package__:
        from .shape_controls import verify_files as verify_shape_files
    else:
        from shape_controls import verify_files as verify_shape_files
    verify_shape_files()
    if __package__:
        from .across_bones import verify_files as verify_contexts
    else:
        from across_bones import verify_files as verify_contexts
    verify_contexts(render=args.render)
    if __package__:
        from .missing_answer import verify_files as verify_withdrawals
    else:
        from missing_answer import verify_files as verify_withdrawals
    verify_withdrawals(render=args.render)
    if __package__:
        from .paired_evidence import verify_files as verify_paired_evidence
    else:
        from paired_evidence import verify_files as verify_paired_evidence
    verify_paired_evidence(render=args.render)
    if __package__:
        from .open_options import verify_files as verify_open_options
    else:
        from open_options import verify_files as verify_open_options
    verify_open_options(render=args.render)
    if __package__:
        from .mark_windows import verify_files as verify_mark_windows
    else:
        from mark_windows import verify_files as verify_mark_windows
    verify_mark_windows(render=args.render)
    require(labels["122"]["name"] == "V7.9" and labels["122"]["patch"] == 9 and
            labels["122"]["phase"] == labels["113"]["phase"], "V7.9 label")
    if __package__:
        from .context_holdout import verify_files as verify_context_holdout
    else:
        from context_holdout import verify_files as verify_context_holdout
    verify_context_holdout(render=args.render)
    require(labels["123"]["name"] == "V7.10" and labels["123"]["patch"] == 10 and
            labels["123"]["phase"] == labels["113"]["phase"], "V7.10 label")
    if __package__:
        from .shared_vote import verify_files as verify_shared_vote
    else:
        from shared_vote import verify_files as verify_shared_vote
    verify_shared_vote(render=args.render)
    require(labels["124"]["name"] == "V7.11" and labels["124"]["patch"] == 11 and
            labels["124"]["phase"] == labels["113"]["phase"], "V7.11 label")
    if __package__:
        from .source_removal import verify_files as verify_source_removal
    else:
        from source_removal import verify_files as verify_source_removal
    verify_source_removal(render=args.render)
    require(labels["125"]["name"] == "V7.12" and labels["125"]["patch"] == 12 and
            labels["125"]["phase"] == labels["113"]["phase"], "V7.12 label")
    if __package__:
        from .form_transfer import verify_files as verify_form_transfer
    else:
        from form_transfer import verify_files as verify_form_transfer
    verify_form_transfer(render=args.render)
    verify_source_files(render=args.render)
    check_links()
    print("Verified release numbering, milestone totals, benchmarks, figures, notebook structure and local links.")


if __name__ == "__main__":
    main()
