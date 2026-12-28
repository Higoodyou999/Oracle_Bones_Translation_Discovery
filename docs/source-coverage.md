# How many sources support a reading

[Research guide](README.md) · [Notebook 30](../notebooks/30-source-coverage.ipynb) · [Measurements](../results/V6-source-coverage.json)

**Five image pairs survive for the sign indexed under H32742. Only H32673 supplies a usable two-sided context.** An earlier test found a small box under the main strokes on H32742. Another test had already flagged the whole sign as a lookalike. The reader now displays that warning and excludes the position from support. A test on one part cannot clear the entire image.

## Where the evidence runs out

The screen starts with 1,914 positions in the main passages of [OBIMD](https://huggingface.co/datasets/KLOBIP/OBIMD). The local transcription lacks a modern character at those positions. The catalogue has 523 parent groups and 608 more specific forms. A single parent may contain different uses. Some positions already have a published reading or a font reference.

| Remaining evidence | Positions | Parent groups with at least eight sources |
| --- | ---: | ---: |
| All positions with an unmapped catalogue parent | 1,914 | 35 |
| After recorded exclusions and earlier checks | 1,014 | 17 |
| Also pass the new image-pair check | 1,013 | 17 |
| Readable neighboring signs on both sides, eligible slot and order | 377 | 6 |
| Longer line with a second substantial passage | 124 | 1 |
| Independent sources with different wording | Group comparison | 1 |

We counted related records as one source within a group and excluded duplicate or reflected crops. An image pair means a rubbing and drawing of the same position. For a longer example we required five other readable signs on the line and five on another ordered passage. We then found the largest set in which every pair of examples has a visible lexical difference within the comparison window, both before and after normalizing the text. Dates, numbers and gaps alone contribute nothing. A difference in wording can still reflect an identical ritual formula. The count is an upper bound on usable evidence.

Only one additional position fell out at the new image check. Previous checks already rejected many of the same examples. All counts are conditional on those earlier decisions. Passing eight sources opens a review of use and meaning.

| Group locator | Sources before → after | Two-sided text | What changed |
| --- | ---: | ---: | --- |
| H32742 | 9 → 5 | 1 | The remaining images rank 尞 (*liáo*, compare 燎, burn an offering) 91st of 689. H32742 itself is excluded. |
| H3140 | 4 → 3 | 0 | H3141 has a surface warning. 酉 (*yǒu*) ranks fifth by shape. A container, its contents and an action are still possible. |
| H4493 | 4 → 2 | 1 | H8032 supplies the text. The images rank 宜 (*yí*) 348th and 尞 (*liáo*) 497th. A personal name is still possible. |
| H35441 | 4 → 2 | 2 | H35459 and H35549 have identical wording. Both tests rank the existing catalogue label 𫩀 first, with only one distinct context. |
| H30319 | 4 → 0 | 0 | Three positions have earlier link warnings. H32154 failed a pairing check. The match to 禱 (*dǎo*, pray) drops out. |
| H32090 | 119 → 72 | 41 | Thirteen sources meet the longer-text rule. Eleven remain when all selected contexts must differ. |

A locator identifies the research group. It can be the very example we excluded. A group needs at least two usable query contexts and two suitable references for a text rank. The first three groups therefore have no current text rank. This corrects the impression given by the broader, exploratory comparisons.

### The one group with eleven varied contexts

The same form occurs immediately before 伐 (*fá*) on H32090 and 歲 (*suì*) on H32509. We used the eleven varied sources for a separate comparison. The image model puts 刀 (*dāo*, knife) first of 689 labels. Grammar puts it 271st of 387. The pictures may preserve an outline without settling the word. Neither this result nor the following ritual term identifies a specific procedure.

[Tsai Che-mao, 1987, p. 776, note 22](https://www1.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=22) prints 升 (*shēng*) in the corresponding passage. The printed day is 丁丑 (*Dīngchǒu*), while the archive has 己丑 (*Jǐchǒu*). The source is an earlier transcription of the same evidence. [The catalogue review](reading-review.md) discusses the identification. The precise action remains unresolved. We have no new modern translation to report.

## Two tests with different units

### Matching a drawing to its own rubbing

Two networks trained on 9,541 paired positions on 3,266 source groups. In each batch the models saw four sources for each of 24 sign labels. Each recorded pair competed with a replacement rubbing of the same sign and one from a similar drawing with a different label. We used independent small distortions of both views. We selected replacements from the drawing alone. A 676-position development set supplied the cutoffs. Training and evaluation shared no target sign families, source groups or duplicate crops under the archive checks.

Of 1,102 known test positions, 896 had another occurrence of the same sign to act as a distractor. These 896 trials span 191 labels and 716 source groups. The models chose the recorded pair 866 times, compared with 553 for a direct overlap score. The rare subset supplied 394 correct choices in 406 trials. Several trials share the same replacement image. The controlled swaps measure the ability to recover an archive pair. They cannot verify that a clean stroke in the drawing existed on the bone.

| At the stricter cutoff | Passed | Tested |
| --- | ---: | ---: |
| Recorded pair | 1,006 | 1,102 |
| Same sign, other source | 64 | 896 |
| Similar drawing, different sign | 17 | 1,102 |
| Other sign on the same plate | 1 | 453 |
| Random other sign | 0 | 1,102 |

When exactly one of the three choices cleared the strict cutoff, the original was the sole survivor 740 times and a wrong pair survived alone three times. In 75 trials several passed. In 78 none passed. On H20245 the original 火 (*huǒ*, fire) ranked first even though a swap with 卅 (*sà*, thirty) on H35353 also cleared the cutoff. On H1250 the model actually preferred the H32391 rubbing. The archive links remain unchanged.

### Matching a group to a catalogue label

We trained three image models on 9,554 positions and three text models on 7,633 masked contexts. The text models have no access to proposed readings. The development set tied at 50 correct choices out of 52 for six different grammar weights, so the prespecified tie rule gave grammar zero weight in the main image ranking. We report the text comparison separately.

The known test includes 397 labels. For the source comparison 90 had at least four query sources and two separate references. Thirty-three had at most 15 eligible sources before allocation. The ten with completely different query and reference subtypes make a small, harder comparison. Each label gets one vote. All methods below use the same 689-label gallery.

| First choice correct | All 90 | Rare 33 | Different subtypes 10 |
| --- | ---: | ---: | ---: |
| First query, best reference | 53 | 17 | 5 |
| Pooled drawings | 81 | 29 | 5 |
| Pooled rubbings | 72 | 22 | 6 |
| Combined views with coverage in both directions | 80 | 29 | 5 |
| Average of the best match for each query | 82 | 29 | 6 |

The simpler average led this comparison. The gain over a single query did not extend to every spelling. With four sources chosen in every possible way, the combined model was always correct for 54 labels, sometimes correct for 29 and never correct for seven. The 6,652 four-source combinations reuse observations. [The notebook](../notebooks/30-source-coverage.ipynb) weights labels equally and checks the simpler method on the same subsets.

Applying the stricter image filter before retrieval reduced the combined result from 80 to 79. The two-sided text requirement left 56 of 90 labels with a grammar ranking, of which 16 had a correct first choice. A separate wording test removed references sharing the immediate frame. Among the 80 groups that still had a comparable correct answer on both runs, text recovered 22 before removal and 15 after.

The same sources have appeared in earlier investigations. These held-out tests apply to the present training split. An external replication would require independent material. The [public check](../tools/source_coverage.py) verifies aggregate arithmetic. Original pictures, per-position scores and trained networks remain in the research archive.
