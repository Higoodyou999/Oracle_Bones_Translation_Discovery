# Matching parallel passages

[V6](../CHANGELOG.md) · [Notebook 59](../notebooks/59-parallel-passages.ipynb) · [Counts](../results/V6-parallel-passages.json) · [Previous study](animal-context.md)

**H16779 probably has a missing 旬 (*xún*, ten days).** The first passage supplies the comparison. Both forms have a short crossing stroke above a loop. In the second passage, the blank comes between 貞 (*zhēn*, introduce a question) and 亡 (*wú*, there is no). Both images and their surrounding words point to an existing reading. The archive label is unchanged.

## Local figure numbers

A repeated entry in a local OCR index could have associated the wrong drawing with this passage. We inspected the [printed figures](https://eoracle.asia/) around numbers 27572–27596. For H16779 the matching layout is 27574, one number lower than the lookup. The break across the fragment and the relative positions of the lines agree.

We recorded **18 inspected corrections**. Seven earlier figures and six later figures agree with the original lookup. The offset ends within the volume. Unchecked entries in the affected span stay on hold. None of these drawings entered training. The public [table of pairs](../results/V6-parallel-passages.json) lists the plate, OCR number and printed number in that order.

## Same-object retrieval

We trained three models to compare pairs of passages with both target positions hidden. Each input uses six neighboring positions on each side, grammatical classes and the alignment of equal words across the two passages. Complete day pairs are reduced to date markers. The training sample has 1,118 matches in 10,721 pairs from 593 linked groups. The matching score adds a fraction of the grammar score to a similarity computed from the rubbing and drawing.

Each known test uses one query from an object group held apart from fitting and development. The query spelling was withheld as a central training answer. A spelling may still appear in neighboring text. The test checks equality of recorded spellings. Variant spellings can be scored as mistakes even when they express the same word. Conversely, a match can hide a difference in meaning.

| Condition | Correct first choices out of 220 with an answer |
| --- | ---: |
| Context alone | 148 |
| Paired images alone | 210 |
| Combined | 214 |
| Combined, both compared spellings removed from the surrounding text | 214 |
| Combined, immediate neighbors removed | 213 |
| Combined, inverted forms allowed without penalty | 213 |

The last three rows are sensitivity checks applied after testing. The selected rule came from 236 development groups and did not favor inversion. The six gains and two losses give an exploratory two-sided paired sign test of *p* = 0.289. The measured advantage is small.

The cutoff on the difference between the top two positions retained 67 correct matches among 220 positive queries and no wrong ones there. In 271 additional queries without a match, H30518 passed incorrectly, confusing 日 (*rì*, day) with 丁 (*dīng*, a day stem). When every correct position was removed from the 220 positive lists, H32628 passed incorrectly, confusing 歲 (*suì*, here a ritual term) with 于 (*yú*, at or to).

## Evidence after testing

A further 215 study positions from 122 groups yielded 18 directed comparisons above the cutoff. These reduce to 11 pairs. Ten repeat a catalogue identifier. H16779 accounts for the remaining pair.

- **H35444.** The [1921 volume, scan 23](https://commons.wikimedia.org/wiki/File:SSID-13362440_龜甲獸骨文字_卷2.pdf) shows two pieces printed separately. The [early concordance](https://xiaoxue.iis.sinica.edu.tw/obm/) connects 龜 2.10.10 and 2.10.14 to a later join. The signs before 日 on consecutive days point in opposite directions. The model declined both comparisons. Earlier transcriptions under figure 42628 already group the forms. Identifying a connection to 協 (*xié*) does not supply the modern sense of this ritual expression.
- **H35749.** The source under figure 42981 already relates the three positions. The first has two similar candidates. Neither directional match clears the cutoff. A separate [order disagreement on this plate](V5-Patch-53.md) remains relevant.
- **H35477.** [Volume 1, scan 10](https://commons.wikimedia.org/wiki/File:SSID-12923461_殷虛書契_卷1-2.pdf) preserves a forked mark after two different recipients. The next annotated boxes fall in empty space. A [previous transcription on H32090](reading-review.md) has 升 (*shēng*) in a different setting. Its application to these two positions remains open.

## Matching a spelling across objects

Three new image networks trained on 12,378 positions, with both views of an example withheld from its own reference average. Each training episode sampled 36 spellings and four examples of each. Training used other instances of the same label, contrast between the two views, and local stroke geometry. The selected image score assigns 87% to drawings and 13% to rubbings after averaging the earlier and new models within each view.

| Trial with 98 possible spellings | Previous | Updated | Gains | Losses |
| --- | ---: | ---: | ---: | ---: |
| Images, 688 queries | 457 | 476 | 38 | 19 |
| Images and grammar, same 688 | 486 | 488 | 31 | 29 |
| Images, 115 more queries | 88 | 89 | 6 | 5 |
| Images and grammar, same 115 | 89 | 89 | 4 | 4 |

The spelling test has fixed references from other objects. Its scores are separate from the same-object retrieval results. A strict test kept 44 correct matches on the main panel and three on the additional panel. Removing the answer triggered one false match on the additional panel. A separate all-pairs visual check accepted 499 links, including 34 incorrect ones. Eleven positions with at least seven links had a mistake in the set. A large group of visual neighbors is insufficient evidence.

Of 1,000 study positions, four passed an initial filter. For H5253, H5256 and H5280, only 9, 5 and 10 of 128 repeated reference selections supported 去 (*qù*, leave) above the cutoff. Masking 王 (*wáng*, king) alone brought every count to zero. The fourth case, H31969, has a prior reading as 禱 (*dǎo*, pray).

**Decision.** Keep the translations unchanged. A different date or recipient on the same piece can help identify a grammatical position. Independent evidence still needs a new object, a comparable sign and a context that separates the alternatives.
