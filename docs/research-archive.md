# Archived research overview through V3 Patch 5

[Patch Notes](../CHANGELOG.md) · [Full patch guide](patch-guide.md) · [Catalogue review](V4-Patch-5.md)

**甲骨文 · Jiǎgǔwén** &nbsp; / &nbsp; Research log through V3 Patch 5

What can we learn about an unknown sign before we know how to read it? Project Oracle studies whole Shang oracle bone inscriptions. It compares the shape of a sign, its position in a passage and the words that surround similar signs on other bones.

[Research history](../CHANGELOG.md) · [Evidence for individual signs](field-notes.md) · [Methods and tests](evaluation.md) · [Data and scope](sources.md)

## V3 Patch 5 · What kind of offering?

The two recurring signs most likely **name an animal and convey its sex together**. In Adam Schwartz’s published readings, the strongest parallels are a [sow, 母豬 (*mǔ zhū*), at HD296](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=214) and a [ewe, 母羊 (*mǔ yáng*), at HD228](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=156). These are modern glosses. A boar at HD142 and disagreement over HD267 caution against applying a single gloss to every example.

With whole written types withheld, the model matched **224 of 371** known roles. Only 9 of its 25 predictions of a sex-specific animal were correct. The published parallels carry more weight for the exact meanings.

[Review the two cases and their sources](V3-Patch-5.md) · [Recheck the numbers](../analysis/offerings-V3-Patch-5.ipynb)

![Matches among 371 known signs fell from 352 to 224 with sign types withheld. The unit comparison has one test case.](../results/offerings.svg)

## V3 Patch 4 · Does the meaning travel to a different bone?

The cross-bone test covered **12 recurring forms at 246 positions on 131 objects**. Two offering hypotheses recurred in different wording without a strong contradiction. Three forms gave mixed results. Five were inconclusive. Two occurred only in the same wording pattern. No new sign has a confirmed decipherment.

[Read the V3 Patch 4 findings](V3-Patch-4.md) · [Run the analysis notebook](../analysis/cross-bone-V3-Patch-4.ipynb) · [Explore the dictionary method](dictionary.md)

![On 5,881 known positions, the local model matched 24.6%, other bones alone 29.1%, the weighted blend 28.7% and the fitted profile blend 26.2%.](../results/context-transfer.svg)

## One sign, 24 objects

The same catalogue form appears **40 times on 24 objects**. On 17 of them, the numeral 一 (*yī*, one) immediately follows it. In similar passages, known animal terms occupy that position. This suggests a question we can test. Could this sign specify a counted animal intended for a ritual offering, 祭牲 (*jì shēng*)?

In V3 Patch 4, 17 of the 24 objects had at least one position supporting this use when the query bone and its local wording were withheld. Three objects also had a disagreement. The count supports a possible function. The animal, the word and the ancient pronunciation remain unresolved. [See the competing explanations and what would distinguish them.](field-notes.md)

## How far the evidence goes

| V3 Patch 3 archive review | Count |
| --- | ---: |
| Unresolved sign positions examined | 2,449 |
| Positions left open | 1,934 |
| Positions with a broad category only | 158 |
| Positions with a narrower hypothesis | 357 |

Of the **357 narrower hypotheses**, 223 refer to **64 catalogue forms**. The remaining 134 describe positions with no form ID. Twelve forms have narrower proposals on more than one object. The V3 Patch 4 study revisited all eligible occurrences of these 12 forms, including those previously left open.

**The V3 Patch 3 test** hid whole written sign types and required the model to infer the broad category too. It matched the glossary family at **1,600 of 6,001 positions (26.7%)**. This measures performance on known signs. We have no verified accuracy figure for the genuinely unresolved signs.

## Reading a whole rubbing

![V2 Patch 2 to V3 Patch 5 on 994 rubbings. Unnecessary splits fell from 376 to 225, and cross-passage links fell from 104 to 92.](../results/reading-order.svg)

V3 Patch 5 gained three correct neighboring links and lost none on this benchmark, bringing the total to 4,744 of 7,045. Unnecessary splits stayed at 225 and cross-passage errors stayed at 92. A drawing from the same archive object helps check the reading path. Unmatched uploads still use V3 Patch 2.

[Download the chart data](../results/reading-order.csv) · [Inspect the aggregate results](../results/summary.json) · [Understand the benchmarks](evaluation.md)

## A dictionary example

**來癸亥 · lái guǐ hài** means “on the coming Guǐhài day” in the working reading of H1742. This is the sixtieth day of the cycle. It does not specify how many days away the event is. The [dictionary notes](dictionary.md) explain the evidence and point to a published parallel.

## What the local reader does

1. Shows the source rubbing and predicted reading path beside a transcription, modern Mandarin pinyin and a tentative English interpretation.
2. Lets a reviewer compare candidate characters with other inscriptions, including examples that disagree.
3. Separates **By symbol** from **Specific meanings** so a repeated form can be investigated separately from a gap with no form ID.
4. Provides a searchable phrase dictionary with 236 entries and links to matching passages.
5. Ranks 196 proposed readings and 17,150 complete or fragmentary catalogue passages for review. A higher rank indicates stronger evidence under the scoring rules. The offering review distinguishes published parallels from the original predictions.

## Using this repository

This is the documentation and aggregate results repository. The working reader, scans, transcriptions, trained weights and local training pipeline stay in the research archive. The [source inventory](sources.md) explains the boundaries.

To verify the published figures, chart and document links from the repository root, run this with Python 3.10 or newer. It uses only the standard library.

```sh
python tools/check.py
```

For the next experiment, see the [research plan](next-experiment.md) and [experiment record template](experiment-template.md).

# Earlier experiment history

[Project overview](../README.md) · [Benchmark definitions](evaluation.md) · [Results by version](../results/reading-order.csv)

The earliest work predates this repository. This retrospective follows the sequence recorded in the archive. Vision and Rubbing version numbers track the image and order work. Joint model numbers track the separate sign-ranking experiments.

## Archive and first reader

- **Acquisition and audit.** Indexed source files and labels, recorded rights conflicts and checked for unreadable images and duplicate material. Preserved original Unicode alongside later reference mappings.
- **Whole inscriptions.** Moved from isolated glyphs to complete objects. The offline reader linked the source image to individual signs, neighboring passages, pinyin and tentative English explanations.
- **V1 Patch 4 to V1 Patch 5.** Added automatic detection and ordering with a 758-class visual model. Paired rubbing and drawing views supplied additional evidence for weak marks. The reader distinguished source boxes from AI predictions.
- **V1 Patch 6 to V1 Patch 8.** Tested TongGu-assisted paraphrases and a Shang inscription context model on masked known signs. Combined visual and language evidence for the first joint readings. Retained alternative reading paths for direct comparison.

## Dividing adjacent passages

| Stage | Main change | Result or trade-off |
| --- | --- | --- |
| V2 Patch 1 and V2 Patch 2 | Compared 186 uncertain readings with other objects and separated nearby passages on noisy surfaces. | V2 Patch 2 reached 4,493 correct neighboring links. Its paths still split 376 reference neighbors. |
| V2 Patch 3 | Used divination formulas as evidence for boundaries. | Splits fell to 304. Crossings rose from 104 to 109. |
| V2 Patch 4 | Learned when grammar should influence a proposed join. | Applying grammar everywhere yielded 380 splits. The selective model yielded 301. |
| V2 Patch 5 | Examined earlier regressions and added a boundary check. | 296 splits and 107 crossings. A simpler reader put the image, prediction and working interpretation side by side. |
| V2 Patch 8 | Trained for faint marks and ordered passages together. | Correct links rose to 4,690. Additional detections also changed the number of sign pairs available to score. |
| V2 Patch 9 | Filtered likely surface marks and rechecked passage boundaries. | Unmatched detections fell from 1,599 to 1,438. Splits rose to 318. |
| V2 Patch 10 | Rejoined fragments and reconsidered the order of paths. | 291 splits, with crossings up from 103 to 105. |
| V2 Patch 11 | Checked neighboring links before changing a boundary. | 269 splits and 93 crossings. Some previously correct links were lost. |
| V3 Patch 1 | Revisited lost links and restricted risky joins. | Recovered 11 of the 21 correct links lost in V2 Patch 11. Reached 245 splits and 92 crossings. |
| V3 Patch 2 | Reconsidered the sequence of signs and entire passages. | Three more correct local links. Splits and crossings were unchanged. |
| V3 Patch 3 | Checked proposed paths against an aligned drawing and the surrounding signs. | 227 splits and 92 crossings. The first trial had fewer splits but 103 crossings, so it was withheld. |

## From a proposed character to a proposed meaning

**V2 Patch 1, V2 Patch 6 and V2 Patch 7.** Compared neighboring inscriptions on the same object and matching language on other objects. Introduced context notes for recurring terms, including 癸 (*guǐ*) in dates. Expanded the review set from 186 to 196 proposals and added a separate ranking for all passages.

**V3 Patch 1.** Added comparisons with labelled sign shapes from other objects. The paired masked test improved from 7,866 to 7,881 correct choices among 8,301 scorable positions. The local interface expanded to all 2,449 unresolved positions.

**V3 Patch 2.** Estimated a broad semantic category from the masked context. Grouped repeated catalogue forms, kept 515 category leads and left 1,934 positions open. The context model could propose a category even when the visual candidate remained uncertain.

**V3 Patch 3.** Added 61 finer glossary families and a separate animal-use task. The reader now shows 79 calendar suggestions, 77 conditional animal uses and 201 tentative comparisons with familiar wording. Only three of the 196 reviewed proposals earned an extra point from a compatible adjacent day-name pair. The analysis identified 12 recurring forms for the next stage.

## V3 Patch 4 · Cross-bone evidence and a phrase dictionary

The [recurring-form study](V3-Patch-4.md) tests local predictions against other objects with different wording. It adds a check for changes when the model uses the predicted rubbing order. The [dictionary](dictionary.md) covers 236 attested sequences, and 17 previously generic fragments now include a partial date interpretation.

The order model gained two correct links overall, from 4,739 to 4,741. Splits fell from 227 to 225. Crossings remained at 92. Eight of the 196 readings received a discount for repeated wording and one changed because of rubbing evidence. Twenty-one ranks moved.

## V3 Patch 5 · Offering terms and interrupted reading paths

The [two offering cases](V3-Patch-5.md) link 16 catalogue positions to published parallels. The joint model matched 224 of 371 known roles with written types withheld. The archive reader preserves the earlier suggestions alongside the provisional readings. Six conflicting predictions lost model points. Eighty-four of the 196 review ranks moved.

The rubbing model gained three correct links and one ordered passage on 994 objects. One new link skipped a sign. Unnecessary splits and cross-passage errors stayed at 225 and 92.
