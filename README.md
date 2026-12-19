# Project Oracle · Reading Oracle Bones with AI

**甲骨文 · Jiǎgǔwén** &nbsp; / &nbsp; Research log through V20

What can we learn about an unknown sign before we know how to read it? Project Oracle studies whole Shang oracle bone inscriptions. It compares the shape of a sign, its position in a passage and the words that surround similar signs on other bones.

[Research history](CHANGELOG.md) · [Evidence for individual signs](docs/field-notes.md) · [Methods and tests](docs/evaluation.md) · [Data and scope](docs/sources.md)

## One sign, 24 objects

The same catalogue form appears **40 times on 24 objects**. On 17 of them, the numeral 一 (*yī*, one) immediately follows it. In similar passages, known animal terms occupy that position. This suggests a question we can test. Could this sign specify a counted animal intended for a ritual offering, 祭牲 (*jì shēng*)?

The count supports a possible function. The animal, the word and the ancient pronunciation remain unresolved. [See the competing explanations and what would distinguish them.](docs/field-notes.md)

## How far the evidence goes

| V20 archive review | Count |
| --- | ---: |
| Unresolved sign positions examined | 2,449 |
| Positions left open | 1,934 |
| Positions with a broad category only | 158 |
| Positions with a narrower hypothesis | 357 |

Of the **357 narrower hypotheses**, 223 refer to **64 catalogue forms**. The remaining 134 describe positions with no form ID. Twelve forms have narrower proposals on more than one object. These are the next candidates for cross-checking.

**The hardest test so far** hid whole written sign types and required the model to infer the broad category too. It matched the glossary family at **1,600 of 6,001 positions (26.7%)**. This measures performance on known signs. We have no verified accuracy figure for the genuinely unresolved signs.

## Reading a whole rubbing

![V10 to V20 on 994 rubbings. Unnecessary splits fell from 376 to 227, and cross-passage links fell from 104 to 92.](results/reading-order.svg)

V20 recovered 19 correct neighboring links and lost four compared with V19. Cross-passage errors stayed at 92. A drawing from the same archive object helps check the reading path. Unmatched uploads still use V19.

[Download the chart data](results/reading-order.csv) · [Inspect the aggregate results](results/summary.json) · [Understand the benchmarks](docs/evaluation.md)

## What the local reader does

1. Shows the source rubbing and predicted reading path beside a transcription, modern Mandarin pinyin and a tentative English interpretation.
2. Lets a reviewer compare candidate characters with other inscriptions, including examples that disagree.
3. Separates **By symbol** from **Specific meanings** so a repeated form can be investigated separately from a gap with no form ID.
4. Ranks 196 proposed readings and 17,150 complete or fragmentary catalogue passages for review. A higher rank indicates stronger evidence under the scoring rules.

## Using this repository

This is the documentation and aggregate results repository. The working reader, scans, transcriptions, trained weights and local training pipeline stay in the research archive. The [source inventory](docs/sources.md) explains the boundaries.

To verify the published figures, chart and document links from the repository root, run this with Python 3.10 or newer. It uses only the standard library.

```sh
python tools/check.py
```

For the next experiment, see the [research plan](docs/next-experiment.md) and [experiment record template](docs/experiment-template.md).
