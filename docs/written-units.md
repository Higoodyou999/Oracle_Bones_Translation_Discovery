# When one sign looks like two

[Notebook 32](../notebooks/32-written-units.ipynb) · [Aggregate measurements](../results/V6-written-units.json) · [Previous study](offering-lists.md)

**Two tests agree on a possible split at H30940. The next sign is missing in the recorded passage.** H32673 has readable text around the target, but the two views disagree about its upper part. No occurrence supplies both kinds of evidence. The translation list stays unchanged.

## A control on the same bone

H23209 contains 父丁 (*Fù Dīng*, Father Ding) written together. Two positions later it has 二 (*èr*, two). The first image rule recognized the pair and also cut the numeral into two instances of 一 (*yī*, one). Our second model kept the first split and stopped the second. H25057 provides a counterexample where the same numeral still passed as a pair.

| Single-label controls | Positions | False splits before | False splits after |
| --- | ---: | ---: | ---: |
| Original controls | 3,591 | 105 | 2 |
| Additional controls | 5,214 | 70 | 2 |
| Familiar graph with proposed internal parts | 482 | 10 | 0 |
| Unfamiliar graph with proposed internal parts | 108 | 10 | 1 |

An internal part can be real even if the whole form has one written label. The last two rows count errors in the decision to propose two labels. They say nothing about which historical analysis of the components is correct.

## How we tested the decision

1. **Protect related material.** Group related sources, reserve the groups around unresolved positions and separate fitting groups from known test groups. Check for identical and mirrored crops across the split. A drawing and its rubbing count as one observation. The original evaluation influenced the design. The additional controls use previously unused positions for this experiment, with some of the same held source groups.
2. **Read whole signs.** Train a baseline and a model that can weight two local areas. Both see known combinations. On 195 positions with familiar joined spellings they recover 136 and 143 exact unordered pairs. On 84 positions with unfamiliar spellings that falls to four and one.
3. **Learn the parts separately.** Train three image classifiers on 17,395 individual signs, 499 labels and 4,569 groups. Search 12 line orientations in the drawing. Apply each proposed cut to both views. Keep up to four distinct cuts and include the strongest top-to-bottom division. Do not add strokes. Select the pair using the weaker scores, label agreement and ink crossing the line. This check was designed after we saw earlier results.
4. **Apply the image rule.** Require the same labels in both views for each part. The weakest part score must reach 0.60 and beat the weaker intact score. A normalized ink-crossing score above 0.36 vetoes the split. These internal scores are uncalibrated.
5. **Test the complete image again.** Train three binary detectors on 15,505 known positions in 3,778 groups, including 267 compact double spellings. The auxiliary tasks predict the full training label and the drawing. Set a cutoff using the higher empirical 99.75th percentile on 3,277 single-label controls in separate tuning groups. The weaker view must exceed the cutoff. This check can only remove a proposed pair.

## The cost of fewer false splits

| Double-label test | All positions | Forced pair correct | Correct / accepted before | Correct / accepted after |
| --- | ---: | ---: | ---: | ---: |
| Familiar expression | 195 | 71 | 31 / 46 | 31 / 45 |
| Unfamiliar expression | 84 | 28 | 9 / 14 | 7 / 11 |
| Extra expressions | 63 | 7 | 3 / 11 | 1 / 1 |
| Total | 342 | 106 | 43 / 71 | 39 / 57 |

Here a correct pair means both designated labels in either order. In ancestral expressions we compare the written component 且 (*qiě*) for 祖 (*zǔ*). A correct pair earns no credit for word order, pronunciation or translation. The original paired model lacks an answer component at seven unfamiliar positions. The separate reader covers all 84. On the extra set only 16 of 63 have both labels available. All missing labels count as misses.

**The improvement is concentrated.** Five of the seven surviving unfamiliar successes are 祖辛 (*Zǔ Xīn*). Two are 兄庚 (*Xiōng Gēng*). The other 16 spellings account for 63 positions. All four accepted pairs in those 63 were wrong. A geometry-only choice also recovered 28 of 84 under forced splitting. The score-based choice brought no net increase in that count.

**A rejection can hide a real pair.** HD472 preserves 三羊 (*sān yáng*, three sheep) and 一羊 (*yī yáng*, one sheep) in neighboring short lines. The stricter method kept the former and discarded the latter. H301 and H5515 show a different risk. The method allowed a split, yet returned two hundred where the catalogue has three hundred.

## The unresolved group

The models proposed 32 pairs across 1,914 unassigned positions. The separate detector favored 28. Only H30940 belongs to both sets. Requiring a usable image, position and a legible neighbor on both sides leaves 377 positions to test. None of these 377 cleared both visual checks.

| Plate | What the comparison shows | Reason to withhold a reading |
| --- | --- | --- |
| H30940 | The upper part resembles 尞 (*liáo*) and the lower part resembles 丁 (*dīng*) in both images | A gap follows the target before the next readable sign. |
| H32673 | The independent reader recognizes the separate 父 and 丁 in the same line | The upper part resembles 尞 in the drawing and 叀 (*zhuān*) in the rubbing. The earlier suggestion of 父丁 fails this check. |
| H32742 | The bottom resembles 丁 in both views | The top changes from 尞 to 未 (*wèi*). The earlier image hold still applies. |
| H32645 | Both parts pass the first comparison | The complete image falls below the detector cutoff. |

The labels in this table identify comparisons only. A lower square cannot be read independently without establishing that it was written independently. The two sides of the strongest argument come from different bones.

## Context and exclusions

In a separate four-fold test we hid known sign families and predicted nine broad role categories. Adding an auxiliary word prediction task changed the overall count from 1,143 to 1,135 correct out of 3,093 positions. For the 38 spellings represented by at most 16 test examples the count rose from 89 to 98 out of 313. Rarity here describes the held sample. No category cleared the full stability test on the known groups, so a failure of that test on a research group cannot rule out a meaning.

The catalogue already offers 豕 (*shǐ*, pig) in the parallel H32049 and H32050 uses. These are not independent discoveries. [Guō Xùdōng, 2009, printed pp. 121–122](https://www.lhp.sdu.edu.cn/__local/5/61/A0/A15D45762E445598BC606B6A64A_8B05C481_EF1B0B.pdf?e=.pdf#page=120) discusses the personal reference in H23716 with H23715 and H23717. We excluded that use from the ordinary-word search. An exclusion on one plate does not label a similar form elsewhere.

The public files reproduce the arithmetic from aggregate counts. Source images, restricted transcriptions, fitted weights and plate-level training records remain in the private archive.
