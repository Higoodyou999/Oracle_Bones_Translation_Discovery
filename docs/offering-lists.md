# Offering lists and early printings

[Notebook 31](../notebooks/31-offering-lists.ipynb) · [Data for the checks](../results/V6-offering-lists.json) · [Previous study](source-coverage.md)

**The numbers on H32090 add up in two columns. The verb remains uncertain.** An earlier [project comparison](V6.md) considered 分 (*fēn*, divide). [Tsai Che-mao, p. 776, note 22](https://www1.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=22) transcribed the mark as 升 (*shēng*). The [review of that reference](reading-review.md) records a disagreement over the written day. This follow-up tests whether the list supports a particular action. We leave the modern translation open.

## Three examples that constrain a reading

Each pair gives the amount for 羌 (*qiāng*) followed by 牢 (*láo*) or 牛 (*niú*, cattle). The order follows the archive. It does not assert which proposal was made first.

| Plate | Items | Recorded amounts | Constraint |
| --- | --- | --- | --- |
| H32090 | 羌 and 牢 | (5, 3) · (2, 1) · (3, 2) | Each smaller line begins with 其 (*qí*). Alternatives remain possible. |
| H32099 | 羌 and 牛 | (3, 3) · (2, 2) · (1, 1) | The first two headings repeat 六示 (*liù shì*). The last gives 小示 (*xiǎo shì*). Amounts per group need not form a total. |
| H32087 | 羌 and 牛 | (5, 3) · (3, 2) · (5, 3) | No two visible pairs sum to the third. The text has gaps. |

We searched 16,121 ordered passages. The narrow rule required consistent number placement before both items or after both. It recovered 23 pairs in 19 passages on 15 source groups. A wider rule allowed additional items and intervening actions. It recovered 55 pairs in 49 passages on 41 groups. Both rules found the same three complete comparisons. **We noticed the pattern before designing the test.** No significance estimate or success rate follows from two equalities here.

There is a separate check on shorter phrases. We matched 20 passages containing the mark to 20 without it, holding the surrounding formula, catalogue range and visible length constant. A number touched an item in nine cases with the mark and eight without. After excluding ambiguous contacts the counts were seven and eight. The windows were too short to test an entire list like H32099.

## Known signs first

The GPU experiment used four groups of held-out written labels. Each group had two models trained for 13 epochs. They shared the same contextual examples. One also counted training parallels where the words on the two sides were adjacent or separated by one sign. For each scored example, its linked character family was absent from the training labels, visible text and parallel index. Related source images stayed in one split.

| Correct reference category | Surrounding text | With parallel counts |
| --- | ---: | ---: |
| All 72 labels on 1,209 test groups | 855 / 2,209 | 850 / 2,209 |
| Longer lines and a second passage | 134 / 390 | 126 / 390 |
| Immediately before 歲 (*suì*) | 1 / 8 | 1 / 8 |
| Immediately before 伐 (*fá*) | 0 / 4 | 0 / 4 |
| Immediately before 于 (*yú*) | 36 / 108 | 38 / 108 |

Rows overlap. Eight hand-built reference sets approximate grammatical and semantic roles. A given word may have several uses. The added counts helped 33 positions and hurt 38. The mark on H32090 resembles a ritual word across 41 sources. Within the 11 longer and more varied comparisons it resembles a number when weighted by source and a ritual word when each wording has equal weight. We kept existing translation scores.

## A printed figure can cover only part of a plate

We used [Fudan’s publication concordance](https://www.fdgwz.org.cn/ZhuLuLab/Home) to find earlier references. The matching step used local image features, nearest-neighbour comparisons in both directions and a fit allowing rotation, scale and translation. The search did not use transcriptions. Several books can reproduce the same impression.

- **H32090.** [Yīnqì Shíduō II, figure 131](https://commons.wikimedia.org/wiki/File%3ASSID-12460934_%E6%AE%B7%E5%A5%91%E6%8B%BE%E6%8E%87_2.pdf), scan page 44, matches at 146 distinct points. The disputed position and both 其 positions have matching detail. The shorter lines sit above a visible break. The line with the proposed total lies below it.
- **H32639 and H32674.** Figures 35 and 34 on page 24 show different plates. One has the disputed mark before 歲. The other has 尞 (*liáo*) before 于. Page proximity carries no linguistic weight.
- **H32107.** The command matches [Hòubiān, lower volume](https://commons.wikimedia.org/wiki/File%3ASSID-13354373_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%BE%8C%E7%B7%A8_%E5%8D%B7%E4%B8%8B.pdf), leaf 34, scan page 69. The two quantities match [the upper volume](https://commons.wikimedia.org/wiki/File%3ASSID-13353015_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%BE%8C%E7%B7%A8_%E5%8D%B7%E4%B8%8A.pdf), leaf 26, scan page 56. Keep the readings separate unless independent evidence connects them. This does not adjudicate a physical join.
- **H5458.** Fourteen points matched one small fragment on page 31 of the second Shiduō volume. The projected target lies outside the sheet. We excluded that view for the sign.

The locator recovered 72 of 75 previously identified views, or 59 of 75 with only one source half. Neither test accepted any of 225 distractor pages. These are comparatively easy controls. The local check required normalized correlation of at least 0.60 after smoothing and a shift of up to four source pixels. It accepted 279 of 282 expected positions and 9 of 282 displaced positions on 62 plates. Requiring a page match alone would miss the H5458 problem.

The subsequent search used 1,877 plates across 116 pages. It returned 11 locations on ten sheets. They supply views for inspection. No additional bone or new translation follows from those matches.

## Reproduce the arithmetic

Run `python tools/offering_lists.py` at the repository root, or run Notebook 31. Both use the released counts. The private training data, scans and checkpoints stay outside this repository.
