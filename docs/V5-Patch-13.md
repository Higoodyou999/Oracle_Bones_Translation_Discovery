# V5 Patch 13 · A name, a spelling and two sets of ritual signs

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-13.json)

**H9055 may name someone. Its shape remains distinguishable from ordinary 行 (xíng) after a handwriting adjustment. The identity of the person and the spelling of the name remain open.** H22698 now has a narrower comparison set. No new word has been verified.

## H9055 · One question, two carvings

The divination may ask whether someone would fail to bring something. Both carvings repeat this question. A personal name and a scribal variant are compatible explanations. A name could be written with a variant of a familiar sign.

The most useful parallel comes from a search across 17,150 archived passages. For each record and catalogue form ID, we looked for a position followed by 以 (yǐ) at the end of a passage, and a second position followed by 弗其以 (fú qí yǐ) or 不其以 (bù qí yǐ). There were 47 record–form combinations with the first pattern and 18 with the second. Only two had both.

| Record | Short line | Longer line |
| --- | --- | --- |
| H9051, the same form ID as H9055 | □以 (□ yǐ) | 貞□弗其以 (zhēn □ fú qí yǐ) |
| H9037, known 行 (xíng) | 行以 (xíng yǐ) | 貞行不其以 (zhēn xíng bù qí yǐ) |

The square marks the unresolved form. The negatives differ. We found this parallel after inspecting the cases, so it is exploratory. A shared role in the question would allow different people to appear in the same position.

### Measuring handwriting effects

We used other signs on the same bone to estimate differences in writing and imaging. A GPU regression learned shifts within individual known signs from 6,463 training positions on 4,023 object groups. The input vocabulary contained 91 common neighboring signs. H9055 supplied eight different neighbors. This proxy can also capture image quality or collection differences.

We excluded H9055 itself, required at least two neighbors and matched 15 other examples to 15 examples of 行 (xíng) without reusing an object. Each prediction held out both members of one pair.

| Input | Correct group assignments out of 30 |
| --- | ---: |
| Surrounding signs alone | 20 |
| Unadjusted target images | 29 |
| Adjusted target images | 29 |
| Adjusted drawings alone | 30 |
| Adjusted rubbings alone | 25 |

Both H9055 carvings then fell on the recurring form’s side. H674 and H9037 stayed on the 行 (xíng) side. The remaining difference could reflect a conventional spelling. Style alone carried information, and a random split of known 行 (xíng) reached 26 of 36. The classifier distinguishes catalogue groups. It cannot identify scribes or people.

All four grammar folds favored a name on H9055. The model held out entire target sign types, object groups and matching full templates. In 20 test contexts before 弗其 (fú qí), 12 of 17 name calls matched the lexical role labels. Across 3,841 contexts, only 127 of 1,078 did. These labels are proxies and the folds overlap. The broader result argues for caution.

## H22698 · Separate the images before interpreting them

The reader now separates 39 carvings on 33 bones for inspection. The two methods used paired images and shared visual encoders. Grammar was checked after grouping.

| Comparison set | Carvings | Bones | Interpretation |
| --- | ---: | ---: | --- |
| Right fork | 4 | 4 | H22698, H22706, H23038 and H4104. A royal ancestral rite fits H22698. |
| Stacked form | 31 | 25 | Seven passages already have a separately transcribed 祭 (jì). The exact word is withheld. |
| Unassigned | 4 | 4 | H35451, H35459, H35460 and H35584. These were isolated by the pair model. |

The learned similarity model joined 35 and isolated four. Ward clustering suggested eight and 31. Intersecting those partitions leaves the four forked examples, the 31 stacked examples and four isolated ones. The broader split scored 0.157 against a calibrated threshold of 0.185. **These are provisional viewing groups.** Leaving out one object often preserved the groupings, but the between-group separation was weak.

Only H22698 among the four forked examples had 祭 (jì) as its nearest paired reference in Patch 12. Three of four examples received unanimous grammar votes for that word. In comparable known royal formulas, just 9 of 58 individual positive predictions matched the label. The updated text describes an ancestral rite and leaves its name open.

## Controls and reading order

The project used the local RTX 5070 Ti. Visual training excluded 20 known test types. This is the existing held-out benchmark. The new five-model scorer trained on 63,129 pairs and identified 1,270 of 1,800 masked signs with ten choices each. The earlier forced choice scored 1,528. The reader retains the earlier recognition model.

We tested grouping on 48 overlapping panels of known signs, including 12 single-sign panels. The learned metric joined 83.6% of same-sign pairs and 5.5% of different-sign pairs. It kept only three single-sign panels intact. The broader method kept ten intact. The two results show why isolated shapes deserve caution.

Eight GPU models learned to compare competing reading links using 36,700 directed examples and 10,899 rival comparisons. The optional overlay recovers two correct links on the 48 calibration regions, H2537 and H22663. On 46 previously examined held-out regions it made no changes. The retained order has 236 correct links among 293 proposed, against 311 reference links. No held-out improvement is claimed.

The reader revises five drafts in English, Traditional Chinese and pinyin. The sign ranking has 14 entries, including a separate withheld entry for the stacked group. Four isolated examples remain outside the ranking. The 19 possible geographic groups remain on hold. All 17,150 passage scores, ranks and verification levels are unchanged.

[← V5 Patch 12](V5-Patch-12.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 14 →](V5-Patch-14.md)
