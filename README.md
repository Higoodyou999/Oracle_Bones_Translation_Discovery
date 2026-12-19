# Project Oracle · Reading Oracle Bones with AI

**甲骨文 · Jiǎgǔwén** &nbsp; / &nbsp; Research log through V22

What can we learn about an unknown sign before we know how to read it? Project Oracle studies whole Shang oracle bone inscriptions. It compares the shape of a sign, its position in a passage and the words that surround similar signs on other bones.

[Research history](CHANGELOG.md) · [Evidence for individual signs](docs/field-notes.md) · [Methods and tests](docs/evaluation.md) · [Data and scope](docs/sources.md)

## V22 · What kind of offering?

The two recurring signs most likely **name an animal and convey its sex together**. In Adam Schwartz’s published readings, the strongest parallels are a [sow, 母豬 (*mǔ zhū*), at HD296](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=214) and a [ewe, 母羊 (*mǔ yáng*), at HD228](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=156). These are modern glosses. A boar at HD142 and disagreement over HD267 caution against applying a single gloss to every example.

With whole written types withheld, the model matched **224 of 371** known roles. Only 9 of its 25 predictions of a sex-specific animal were correct. The published parallels carry more weight for the exact meanings.

[Review the two cases and their sources](docs/v22.md) · [Recheck the numbers](analysis/offerings-v22.ipynb)

![Matches among 371 known signs fell from 352 to 224 with sign types withheld. The unit comparison has one test case.](results/offerings.svg)

## V21 · Does the meaning travel to a different bone?

The cross-bone test covered **12 recurring forms at 246 positions on 131 objects**. Two offering hypotheses recurred in different wording without a strong contradiction. Three forms gave mixed results. Five were inconclusive. Two occurred only in the same wording pattern. No new sign has a confirmed decipherment.

[Read the V21 findings](docs/v21.md) · [Run the analysis notebook](analysis/cross-bone-v21.ipynb) · [Explore the dictionary method](docs/dictionary.md)

![On 5,881 known positions, the local model matched 24.6%, other bones alone 29.1%, the weighted blend 28.7% and the fitted profile blend 26.2%.](results/context-transfer.svg)

## One sign, 24 objects

The same catalogue form appears **40 times on 24 objects**. On 17 of them, the numeral 一 (*yī*, one) immediately follows it. In similar passages, known animal terms occupy that position. This suggests a question we can test. Could this sign specify a counted animal intended for a ritual offering, 祭牲 (*jì shēng*)?

In V21, 17 of the 24 objects had at least one position supporting this use when the query bone and its local wording were withheld. Three objects also had a disagreement. The count supports a possible function. The animal, the word and the ancient pronunciation remain unresolved. [See the competing explanations and what would distinguish them.](docs/field-notes.md)

## How far the evidence goes

| V20 archive review | Count |
| --- | ---: |
| Unresolved sign positions examined | 2,449 |
| Positions left open | 1,934 |
| Positions with a broad category only | 158 |
| Positions with a narrower hypothesis | 357 |

Of the **357 narrower hypotheses**, 223 refer to **64 catalogue forms**. The remaining 134 describe positions with no form ID. Twelve forms have narrower proposals on more than one object. The V21 study revisited all eligible occurrences of these 12 forms, including those previously left open.

**The V20 test** hid whole written sign types and required the model to infer the broad category too. It matched the glossary family at **1,600 of 6,001 positions (26.7%)**. This measures performance on known signs. We have no verified accuracy figure for the genuinely unresolved signs.

## Reading a whole rubbing

![V10 to V22 on 994 rubbings. Unnecessary splits fell from 376 to 225, and cross-passage links fell from 104 to 92.](results/reading-order.svg)

V22 gained three correct neighboring links and lost none on this benchmark, bringing the total to 4,744 of 7,045. Unnecessary splits stayed at 225 and cross-passage errors stayed at 92. A drawing from the same archive object helps check the reading path. Unmatched uploads still use V19.

[Download the chart data](results/reading-order.csv) · [Inspect the aggregate results](results/summary.json) · [Understand the benchmarks](docs/evaluation.md)

## A dictionary example

**來癸亥 · lái guǐ hài** means “on the coming Guǐhài day” in the working reading of H1742. This is the sixtieth day of the cycle. It does not specify how many days away the event is. The [dictionary notes](docs/dictionary.md) explain the evidence and point to a published parallel.

## What the local reader does

1. Shows the source rubbing and predicted reading path beside a transcription, modern Mandarin pinyin and a tentative English interpretation.
2. Lets a reviewer compare candidate characters with other inscriptions, including examples that disagree.
3. Separates **By symbol** from **Specific meanings** so a repeated form can be investigated separately from a gap with no form ID.
4. Provides a searchable phrase dictionary with 236 entries and links to matching passages.
5. Ranks 196 proposed readings and 17,150 complete or fragmentary catalogue passages for review. A higher rank indicates stronger evidence under the scoring rules. The offering review distinguishes published parallels from the original predictions.

## Using this repository

This is the documentation and aggregate results repository. The working reader, scans, transcriptions, trained weights and local training pipeline stay in the research archive. The [source inventory](docs/sources.md) explains the boundaries.

To verify the published figures, chart and document links from the repository root, run this with Python 3.10 or newer. It uses only the standard library.

```sh
python tools/check.py
```

For the next experiment, see the [research plan](docs/next-experiment.md) and [experiment record template](docs/experiment-template.md).
