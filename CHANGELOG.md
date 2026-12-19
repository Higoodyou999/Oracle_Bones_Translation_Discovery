# Research history

[Project overview](README.md) · [Benchmark definitions](docs/evaluation.md) · [Results by version](results/reading-order.csv)

The earliest work predates this repository. This retrospective follows the sequence recorded in the archive. Vision and Rubbing version numbers track the image and order work. Joint model numbers track the separate sign-ranking experiments.

## Archive and first reader

- **Acquisition and audit.** Indexed source files and labels, recorded rights conflicts and checked for unreadable images and duplicate material. Preserved original Unicode alongside later reference mappings.
- **Whole inscriptions.** Moved from isolated glyphs to complete objects. The offline reader linked the source image to individual signs, neighboring passages, pinyin and tentative English explanations.
- **Vision 4–5.** Added automatic detection and ordering with a 758-class visual model. Paired rubbing and drawing views supplied additional evidence for weak marks. The reader distinguished source boxes from AI predictions.
- **Vision 6–8.** Tested TongGu-assisted paraphrases and a Shang inscription context model on masked known signs. Combined visual and language evidence for the first joint readings. Retained alternative reading paths for direct comparison.

## Dividing adjacent passages

| Stage | Main change | Result or trade-off |
| --- | --- | --- |
| Rubbing 9–10 | Compared 186 uncertain readings with other objects and separated nearby passages on noisy surfaces. | V10 reached 4,493 correct neighboring links. Its paths still split 376 reference neighbors. |
| V11 | Used divination formulas as evidence for boundaries. | Splits fell to 304. Crossings rose from 104 to 109. |
| V12 | Learned when grammar should influence a proposed join. | Applying grammar everywhere yielded 380 splits. The selective model yielded 301. |
| V13 | Examined earlier regressions and added a boundary check. | 296 splits and 107 crossings. A simpler reader put the image, prediction and working interpretation side by side. |
| V14 | Trained for faint marks and ordered passages together. | Correct links rose to 4,690. Additional detections also changed the number of sign pairs available to score. |
| V15 | Filtered likely surface marks and rechecked passage boundaries. | Unmatched detections fell from 1,599 to 1,438. Splits rose to 318. |
| V16 | Rejoined fragments and reconsidered the order of paths. | 291 splits, with crossings up from 103 to 105. |
| V17 | Checked neighboring links before changing a boundary. | 269 splits and 93 crossings. Some previously correct links were lost. |
| V18 | Revisited lost links and restricted risky joins. | Recovered 11 of the 21 correct links lost in V17. Reached 245 splits and 92 crossings. |
| V19 | Reconsidered the sequence of signs and entire passages. | Three more correct local links. Splits and crossings were unchanged. |
| V20 | Checked proposed paths against an aligned drawing and the surrounding signs. | 227 splits and 92 crossings. The first trial had fewer splits but 103 crossings, so it was withheld. |

## From a proposed character to a proposed meaning

**Joint 2–4.** Compared neighboring inscriptions on the same object and matching language on other objects. Introduced context notes for recurring terms, including 癸 (*guǐ*) in dates. Expanded the review set from 186 to 196 proposals and added a separate ranking for all passages.

**Joint 5.** Added comparisons with labelled sign shapes from other objects. The paired masked test improved from 7,866 to 7,881 correct choices among 8,301 scorable positions. The local interface expanded to all 2,449 unresolved positions.

**V19.** Estimated a broad semantic category from the masked context. Grouped repeated catalogue forms, kept 515 category leads and left 1,934 positions open. The context model could propose a category even when the visual candidate remained uncertain.

**V20.** Added 61 finer glossary families and a separate animal-use task. The reader now shows 79 calendar suggestions, 77 conditional animal uses and 201 tentative comparisons with familiar wording. Only three of the 196 reviewed proposals earned an extra point from a compatible adjacent day-name pair. The analysis identified 12 recurring forms for the next stage.

## V21 · Cross-bone evidence and a phrase dictionary

The [recurring-form study](docs/v21.md) tests local predictions against other objects with different wording. It adds a check for changes when the model uses the predicted rubbing order. The [dictionary](docs/dictionary.md) covers 236 attested sequences, and 17 previously generic fragments now include a partial date interpretation.

The order model gained two correct links overall, from 4,739 to 4,741. Splits fell from 227 to 225. Crossings remained at 92. Eight of the 196 readings received a discount for repeated wording and one changed because of rubbing evidence. Twenty-one ranks moved.

## V22 · Offering terms and interrupted reading paths

The [two offering cases](docs/v22.md) link 16 catalogue positions to published parallels. The joint model matched 224 of 371 known roles with written types withheld. The archive reader preserves the earlier suggestions alongside the provisional readings. Six conflicting predictions lost model points. Eighty-four of the 196 review ranks moved.

The rubbing model gained three correct links and one ordered passage on 994 objects. One new link skipped a sign. Unnecessary splits and cross-passage errors stayed at 225 and 92.
