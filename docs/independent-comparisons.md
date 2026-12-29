# Independent comparisons

[Notebook 51](../notebooks/51-independent-comparisons.ipynb) · [Published counts](../results/V6-independent-comparisons.json) · [Research guide](README.md)

Eight inscriptions can supply just two clues. The model found seven other plates for the mark on **H313**. Seven of the eight have 歲 (*suì*, a rite in this context) next. The remaining example has 伐 (*fá*). A change of date or recipient often leaves the grammatical question unchanged.

## Finding another example without its label

We hid one known sign per linked object and asked a model to find other examples from their images. It could see neither the missing spelling nor the catalogue code. Reprints, linked views, equal masked prompts and identical or reflected copies of a crop could not serve as independent partners.

The image networks used 8,064 examples of 179 known spellings. An added model kept the original direction, allowing comparison with both the observed image and a reflection. Three language models trained on 15,390 positions in 3,092 groups. They compared masked windows of seven positions on each side and learned to reject some mismatched pairs with similar neighbors.

A separate verifier learned from 16,368 candidate links per view in 295 development groups. The other 184 development groups set the selection thresholds. For each query it chose the largest compatible group from twelve distinct neighboring examples. Every two members had to meet the cutoff. We averaged word scores across all pairs. If fewer than three sources qualified, the model kept its single-clause answer.

## Known words first

The earlier panel informed the design. The separate panel held out the current models from 1,079 additional source groups. These plates had been reserved for rare signs. We removed the protected positions and masked their readings, then tested other known signs on the same objects. Each panel contains difficult prompts where the correct word is outside the 278 choices.

| Query and panel | Queries | One clause | Best pair | Several clauses | Gained vs one | Lost vs one |
|---|---:|---:|---:|---:|---:|---:|
| Both images, earlier | 1,258 | 314 | 455 | 459 | 165 | 20 |
| Rubbing, earlier | 1,258 | 314 | 413 | 407 | 104 | 11 |
| Both images, separate | 1,079 | 208 | 304 | 346 | 161 | 23 |
| Rubbing, separate | 1,079 | 208 | 287 | 316 | 119 | 11 |

The references retained both images in the rubbing test. Multiple passages lost six correct first choices overall against the best pair on earlier rubbings. On the separate paired panel, switching from one partner to a group fixed 90 mistakes while introducing 48. Eight of 193 missing-answer controls still attracted a group.

## The eight-source test

For the paired check every link had to score at least 0.999. This is a learned cutoff. It cannot measure confidence in a translation. Each set needed eight sources including the query, three types of immediate neighboring roles and the same first word after removing each member in turn. A human still needs to verify that the passages use genuinely different constructions.

| Paired panel | Tested | Accepted | All members matched | All members and word matched |
|---|---:|---:|---:|---:|
| Earlier | 1,258 | 174 | 173 | 169 |
| Separate | 1,079 | 130 | 129 | 113 |
| Selected ordinary-word roles in the separate panel | 191 | 28 | 28 | 27 |
| Rare queries in the separate panel | 289 | 0 | 0 | 0 |

The last two rows are overlapping subsets. One wrong group and sixteen correct groups with the wrong word account for all seventeen failures in the separate panel. Repeated evidence for a shape cannot by itself distinguish one numeral or date from another.

The 130 accepted queries reuse supporting plates. A stricter audit kept only sets where no source appeared in another accepted comparison. In a fixed order 17 sets survived, with 11 entirely correct. The small sample and order dependence limit interpretation. No claim of independent replication follows from the 130.

## New words

**Confirmed translations** · None. We examined 1,536 of 2,771 open positions from 1,043 linked groups. The other 1,235 failed source, image, position or context checks. The search used the images and masked clauses without the catalogue grouping. Only H313 reached eight sources in the strict paired search. It had two automatic frame types. No group passed the full check.

**H313** · The proposal 佑 (*yòu*) would duplicate an immediate neighbor on H32508 and H32670. Two other images, H32248 and H32421, have no assigned code at that position. Compare the [earlier review](reading-review.md) of 升 (*shēng*). Neither reading was promoted.

**H32673 and H32742** · Three sources stayed together for H32673 and two for H32742, counting the queries. On H32645 a separate 歲 looks different. The early rubbing of H34622 also shows a six-spoked mark over a box. On H30937 and H30981 the index puts the lower mark in a separate sequence. The original [segmentation issue](V5-Patch-75.md) still matters.

**Prior comparison** · A related-looking drawing on H34623 has an existing indexed reading as 燎 (*liáo*, burn an offering). The local correspondence is marked medium confidence. We have not verified that reading against its original rubbing. H34622 and H34623 were inspected after the experiment. Neither was added as a training label or counted toward the eight.

**H35399 and H4493** · The ten-day question favored 禍 (*huò*, misfortune) in the model. A prior reading gives 憂 (*yōu*, worry). For H4493 the model found no qualifying partner in this particular test. A common reference to a plate cannot identify the intended position.

## Source locations

- [OBIMD](https://www.nature.com/articles/s41597-026-06967-0) supplies the local paired views and recorded positions. The study uses supplied boxes and transcription order.
- [Luo Zhenyu, volumes 3–4](https://commons.wikimedia.org/wiki/File%3ASSID-12923462_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91_%E5%8D%B73-4.pdf), scan 99, volume 4, leaf 16, item 3. Compare the upper-left fragment with H34622.
- Tiānyǐtáng drawing index, volume 22, scans 163–164, entries 56514–56516. The separate [ASDC search guide](https://inscription.asdc.sinica.edu.tw/lbb_c_help.php) describes lookup by record. Consult Jiǎgǔwén Héjí 34623 and compare the adjacent drawings. The public files omit the private scans and edition text.
