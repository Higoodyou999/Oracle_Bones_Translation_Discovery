# V5 Patch 12 · Does the sign match 行 or 祭?

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-12.json)

**H9055 may use a distinctive form to write a name. H22698 probably describes an ancestral rite.** The evidence still allows several readings for each sign. Neither has a confirmed identification.

## H9055 · A form resembling 行 (xíng)

The repeated question may ask whether someone would fail to bring something. The gap comes immediately before 弗其以 (fú qí yǐ). H674 has 行 (xíng) in this position, and H9025 has 畢 (Bì). H9037 and H9038 also pair 行 (xíng) with 以 (yǐ). The syntax allows a person as the subject. Both carvings on H9055 repeat a single question.

The paired image search chose 行 (xíng) for **24 of 25** occurrences in the catalogue group. The test that can reject every option accepted it for 23. That close resemblance leaves a second question. Can the model distinguish the two groups when it sees them side by side?

| Graphic comparison on different objects | Correct group assignments |
| --- | ---: |
| Known 行 (xíng) versus 延 (yán) | 39 / 40 |
| Random halves of known 行 (xíng) | 20 / 40 |
| H9055 group versus known 行 (xíng), excluding H9055 | 37 / 38 |

Each group contributed one crop per object, with each comparison object left out of its own fit. The 19 examples on each side excluded H9055. Both H9055 carvings then fell on the recurring form’s side, including when only the lower drawing was used. The inner bend is worth checking across scribes.

A variant can itself write a name. A model can also learn a scribal convention. The reference gallery is skewed toward a particular formula, with 74 of 89 known examples of 行 (xíng) following 卜 (bǔ). The evidence supports a distinctive written form. Its pronunciation, the identity of the subject and its relationship to the word 行 (xíng) remain open.

## H22698 · Is the rite 祭 (jì)?

The working interpretation is that the king would honor an ancestor and the diviner asked whether the rite would pass without harm. The specific ritual is uncertain.

- **In favor.** H35441 is the nearest paired example and has 祭 (jì) in related wording. H22692 has 祭 (jì) before 亡禍 (wú huò). A forced comparison of known 祭 (jì) against the other members of the unresolved group put H22698 on the known side.
- **Against.** The nearest drawing alone was on H25246 and the nearest rubbing on H25750. Both have a different ritual graph. Just one of 39 occurrences in the unresolved group had 祭 (jì) as its nearest paired match. The score for H22698 was below the fifth percentile of correct paired matches for known 祭 (jì). The five-reference matcher ranked it fourth and declined every label. This matcher also missed 19 of 46 known examples of 祭 (jì).
- **Grammar.** All four fits favored 祭 (jì) against a wider set of other rites. In 185 held-out examples with 王賓 (wáng bīn) and a following 亡 (wú), 15 actually had that label. Only 9 of 58 positive predictions were correct. Restricting the model to 祭 (jì) and 祼 (guàn) gave one of four votes for 祭 (jì), rising to four when the closing formula was hidden. The models share training data, so the votes measure sensitivity.

The exact word remains a hypothesis for H22698 alone. The catalogue grouping appears visually mixed. Applying one reading across the group would be premature.

## What was tested first?

The GPU runs reused two frozen visual encoders trained on 22,539 image pairs across 302 other signs. Five new visual matchers learned from 5,268 example positions across 239 signs. Threshold selection used 534 examples of 36 separate signs. Twenty visual test types were absent from encoder and matcher training. The benchmark is the same one used in Patch 11. It is a held-out comparison, with labels available for reference retrieval.

| Test on 1,800 masked known positions | Result |
| --- | ---: |
| Nearest paired image from another object, full gallery | 1,735 correct |
| Ten candidates with five reference objects each, forced choice | 1,528 correct |
| Same ten candidates with rejection | 1,269 correct among 1,369 accepted |
| True answer removed | 280 false acceptances |

The full gallery includes other control objects and always returns a nearest match. The rejection test has fewer references. These scores answer different questions. For the separate grammar test, target words were represented in training. Four folds held out object groups and excluded exact masked test and target contexts. All open target objects were excluded from fitting the grammar models. Results for known signs were recorded before scoring the open cases.

## Rubbing order and reader

Two conservative link checks made no changes. A third GPU model trained on boundaries with both endpoints mapped. Its threshold was selected on 48 calibration regions. Across 46 previously examined comparison regions it flagged four links. One crossed a passage on H12968, two were correct, and one lacked a mapped endpoint. Applying all four cuts lowered correct links from **236 of 293** to **234 of 289**, against 311 reference links. F1 fell from 78.15% to 78.00%. The reader keeps the earlier paths and offers a review overlay with projected reference labels shown after prediction.

The new list holds 19 possible place, polity or mixed site forms covering 81 occurrences. The active shape and grammar ranking has 13 entries. Two of the four independently screened unresolved forms remain active. Three passage drafts changed in English, Traditional Chinese and pinyin. All 17,150 passage completeness scores, ranks, source texts and verification levels are preserved.

[← V5 Patch 11](V5-Patch-11.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 13 →](V5-Patch-13.md)
