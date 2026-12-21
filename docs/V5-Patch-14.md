# V5 Patch 14 · Do two questions name the same person?

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-14.json)

**H9051 and H9037 may use the same grammatical role. Their surviving text does not identify a single person.** Among four forked signs, H22698 is the strongest candidate for 祭 (jì), to make a sacrificial offering. The reading remains provisional.

## The two name records

| Record | Short statement | Longer question |
| --- | --- | --- |
| H9051 | □以 (□ yǐ) | 貞□弗其以 (zhēn □ fú qí yǐ) |
| H9037 | 行以 (xíng yǐ) | 貞行不其以 (zhēn xíng bù qí yǐ) |

The longer lines may ask whether someone would fail to bring something. The square marks a missing reading. H9051 uses the same catalogue form as H9055. In the visual test, both H9051 carvings had 行 (xíng) as their closest familiar sign among ten choices. Their similarity to H9037 depended on which carving was compared. The longer lines scored above the visual threshold, while the short pair fell below it.

The archive has no verified person identifiers for these two records. To test the method, we trained on 12 recurring signs that may write names. A masked position had to be paired with the same written label on another object, against a different label in a similar formula. Each fold withheld entire target sign types and object groups. We excluded matching complete test templates from training. The model selected the matching label in only **134 of 364** difficult comparisons, with 26 ties. Repeated labels themselves cannot prove personal identity.

Removing the shared words and the negative markers leaves no other readable detail on either record. All four fits tied H9037 with H9025 in that comparison. A date, identifying title or independently linked event could change the assessment. The two name readings remain separate.

## Four forked signs and 祭 (jì)

Each number is the count out of five overlapping fits supporting 祭 (jì). The first two tests use thresholds chosen on separate calibration objects. The last forces a choice between 祭 (jì) and the similar ritual sign transcribed on H25246.

| Record | Shape | Shape and text | Two choices | Ten-way visual rank of jì |
| --- | ---: | ---: | ---: | ---: |
| H22698 | 1 | 4 | 5 | 5 |
| H22706 | 0 | 0 | 0 | 6 |
| H23038 | 0 | 0 | 0 | 6 |
| H4104 | 0 | 0 | 0 | 5 |

H22698, H22706 and H23038 share a catalogue subtype. H4104 has a different subtype and ends with two unresolved positions after a date. The shapes were grouped for review in Patch 13. None of those labels establishes the meaning.

**H22698** may ask whether the king’s rite for an ancestor would pass without harm. The direct visual comparison favored jì in all five fits using the left side and none using the right side alone. The other three remain unresolved. H22706 has a similar royal formula, H23038 mentions Ancestor Dīng, and H4104 lacks a secure event reading.

### What the controls show

- **Previously unseen sign types.** The visual matcher trained on 19,389 comparisons, including 6,317 in which the positive example used a different catalogue subtype. Twenty test types were absent from training. The benchmark used 1,799 known positions after reserving H9037. An initial model trained only against the closest lookalikes failed the ten-way task. After adding ordinary competitors the model recovered 1,192 of 1,799. The benchmark was reused after this change. Swapping the 100 reference objects into the test role gave 66 correct. We kept the earlier general recognizer.
- **Supervised ritual test.** The target labels appeared in training, with separate object groups for training, calibration and testing. Across 1,067 held-out positions the joint model identified 43 of 51 known examples of jì and made no false calls. No grammar-only fit met the calibration rule of at least four correct calls and 80% precision. Overlapping fits cannot be interpreted as independent probabilities.
- **Unfamiliar alternatives.** We then withheld each of nine competing ritual signs in turn. Five of 1,016 non-jì examples attracted four or more votes. One was H25246, the nearest drawing to H22698 in the earlier search. That specific error weakens the case for a definite reading.
- **Focused comparison.** The follow-up classifier separated 169 of 170 known examples of the two written labels. It could only choose between those labels. Both may be wrong for an unresolved form.

## Rubbing order

Eight GPU models learned to compare candidate links, nearby signs and possible skipped positions. Training used 36,700 directed examples and 10,899 competing pairs. We selected the rule on 48 calibration regions and compared it on 46 held-out regions already used in earlier patches.

| Layer | Correct links | Proposed links | F1 against 311 reference links |
| --- | ---: | ---: | ---: |
| Retained order | 236 | 293 | 78.15% |
| Spacing experiment | 238 | 295 | 78.55% |

The corrections on H11885 and H35636 matched the projected reference. H5756 and H10194 each gained an unsupported link. No earlier correct link was lost. The optional comparison layer shows all four changes. The default paths are preserved.

The local RTX 5070 Ti ran training. The reader now compares four name passages and four ritual passages in English, Traditional Chinese and pinyin. H22698 moved to third among 14 research entries. The 19 geographic groups remain on hold. All 17,150 passage scores, ranks and verification levels are unchanged. No new decipherment is claimed.

[← V5 Patch 13](V5-Patch-13.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 15 →](V5-Patch-15.md)
