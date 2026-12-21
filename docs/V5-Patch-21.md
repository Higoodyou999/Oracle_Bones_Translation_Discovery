# V5 Patch 21 · Separating wind passages and checking lost links on whole rubbings

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-21.json)

**Ten complete paths recovered, one lost.** On H14294, the earlier model joined three passages about directions and winds. Removing two crossings recovered all three paths without adding a single correct internal link. On H30349 the new model wrongly separated two words about receiving help. Both cases appear in the reader.

In **Ranked translations → Compare rubbing order**, select a rubbing, then use **Compare** or switch to the unmarked image, drawing or reference order. Tap a word for the catalogue entry, predicted label and contextual interpretation. The visual ranking has filters for gains, losses and the six revised readings.

## How we checked the model

We kept all 9,112 proposals, estimated labels and decisions about main-text signs from [Patch 18](V5-Patch-18.md). The new model compares up to four positions on each side of a potential break. We trained it on the NVIDIA GPU using nearby text from the same bone, interruptions and missing positions. One network combined sign evidence and layout. Another used layout alone. The selected setting averages the two when revising links. A third network used sign evidence without the same layout features.

The fitting pool had 7,419 images. We used 135,808 training windows, 11,705 validation examples and a separate set of 992 calibration pages. We first explored 1,268 settings and then screened 1,572 for the wider comparison. Fourteen satisfied the joint calibration checks and six had a positive utility in all five folds. The selected setting reduced splits by four and crossings by three on calibration. We fixed the settings and alternatives before scoring on 994 images from 990 object groups. Earlier releases have used this benchmark. Generalization to other collections remains untested.

## Results with the same detections

| Measure | Patch 18 | Patch 21 | Change |
|---|---:|---:|---:|
| Correct links out of 7,045 | 5,077 | 5,081 | +4 |
| Proposed links | 6,628 | 6,621 | −7 |
| Link F1 | 74.263% | 74.360% | +0.097 points |
| Correct links touching a faint sign | 1,728 | 1,731 | +3 |
| Unnecessary splits | 235 | 232 | −3 |
| Cross-passage links | 110 | 105 | −5 |
| Pages with mixed passages | 82 | 76 | −6 |
| Complete paths out of 1,569 | 655 | 664 | +9 |
| Complete paths on multi-passage pages | 397 | 405 | +8 |
| Order and labels both correct out of 1,161 eligible | 308 | 311 | +3 |

Across 20,000 paired resamples of related groups, the middle 95% intervals were +2 to +18 complete paths, −3 to +11 correct links, −10 to +4 splits, −11 to 0 crossings, −11 to −2 mixed pages and +0.011 to +0.191 points of link F1. The evidence is strongest for more complete paths. A complete path covers the scored positions only. For example, H10870 starts with an unscored gap.

**Every regression remains visible.** Eight correct links returned and four were lost, on HD179, H16846, H22956 and H30349. Four of the gains and one loss touch a faint sign. A crossing can appear as a warning on both passages but counts once in the totals. The original archive order has fewer absolute splits (224) and crossings (92) with fewer matched boxes. We kept the new model optional.

We also tried learning from image strips between neighboring signs. Against a matched control that model gained nine correct links, reduced crossings by two and added a split. It tied the control on complete paths. The selected setting does not use those strips. The local comparison retains all 13 methods. We did not reselect a winner on the benchmark.

## What changed in the readings

- **H24733** asks whether it will rain today. The model recovered all seven links and only six of eight labels. **H10870** appears to add a confirmation of a capture. The object is missing. The distinction between a prediction and its recorded outcome follows the discussions at [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=81) and [National Taiwan University](https://case.ntu.edu.tw/blog/?p=45352).
- **HD241.11** sets out two possibilities for an ill person on the same day, death or recovery. The reader credits 瘳 (*chōu*, recover) to [Schwartz, HD241.11](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=253). The catalogue has a gap there. Neither outcome is established. **HD179.2** asks who should pray during an offering. [Schwartz, HD179.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=207) presents the offering list in a different order.
- **H32524** may concern a protective rite associated with Ancestor Yǐ. One sign is unclear. **H30349** ends with 王受佑 (*wáng shòu yòu*), the king receiving aid or protection. Compare the [Fudan discussion of receiving aid](https://www.fdgwz.org.cn/Web/Show/11131). The link to the preceding action is uncertain.

The local reader adds six interpretations in English and Traditional Chinese, modern Mandarin pinyin, 60 position notes and four dictionary entries. Twenty-seven passages changed their measured visual results. This moved 1,344 positions in the separate visual ranking. All 17,150 historical translation ranks, 196 review grades and place holds are preserved. No word is newly deciphered. The public repository contains the method and aggregate checks. Images, position-level exports and weights remain local.

[← V5 Patch 20](V5-Patch-20.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 22 →](V5-Patch-22.md)
