# Learning without the right word

[V5.11.5](../CHANGELOG.md) · [Notebook 16](../notebooks/16-missing-words.ipynb) · [Measurements](../results/V5-Patch-73.json) · [Study index](README.md)

**A known sign can look convincingly like the wrong word when its own reading is missing.** In 20 passages on nine source families, a model trained without 宜 (*yí*) chose 且 (*qiě*) above the 0.90 cutoff. A character used for preparing an offering and one used in an ancestral name can both appear in a ritual account. A general topic is too weak to tell them apart.

## Reading through the neighboring words

On H33292 the sign is followed by a number and cattle. An offering interpretation fits the phrase. On H32535, a preposition and a stem frame another sign that can stand for 祖 (*zǔ*, ancestor). The stem belongs to a name in this interpretation. The written form and its contextual reading are both retained in the dictionary.

After removing repeated local phrases within each family, 232 cases of 且 remained on 211 families. The following word was 乙 (*yǐ*) in 91, 辛 (*xīn*) in 51 and 丁 (*dīng*) in 43. The corresponding sample of 宜 had 68 cases on 45 families. It also included examples with stems. A single following word cannot determine the reading.

This comparison was selected after observing the model errors. The [Chinese University of Hong Kong entry for 宜](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%AE%9C) and its [entry for 且](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E4%B8%94) supply lexical background. They provided no targets for the experiment. The archive stores source labels separately from modern spellings.

## Training and evaluation

1. Keep visual examples whose boxes share no area with other annotated positions. Require four or more training families per word. The complete vocabulary contained 307 labels, 11,975 paired image positions and 20,057 language examples from 5,187 families.
2. Create five frequency-balanced groups. Train the complete list and five reduced lists with three starts each. Exclude one group at a time from both training targets and nearby vocabulary, including category hints. Compare with suppressing exactly those choices only at scoring time. Earlier exposure, visible context and training volume change together.
3. Fit one decision model with five starts on 2,778 other positions from 585 families. Its 76 inputs describe scores, gaps, ranks, agreement and image quality. It sees neither the candidate names nor plate identifiers. It can decline the 24 shortlisted choices. Training includes both omission conditions.
4. Freeze the decisions before examining known tests. All test families remain outside these fits and calibration. Several panels reuse earlier diagnostics and may overlap one another. Each row reports one test separately. Each eligible position contributes one missing-answer comparison and four repeated trials with the word retained.

| Known positions with removable answers | Positions | Errors after hiding choices | Errors when trained without them |
| --- | ---: | ---: | ---: |
| Separate families from an earlier grammar test | 591 | 1 | 2 |
| Unfamiliar forms | 2,945 | 91 | 112 |
| Familiar forms | 1,715 | 14 | 61 |
| Long passages | 7,918 | 104 | 162 |
| Ordinary-word subset of the long passages | 1,309 | 17 | 33 |

In the long test, 64 errors occurred under both conditions. The reduced models introduced 98 errors and prevented 40. Affected families rose from 48 to 70. Correlated positions can fail together. The small separate-family change alone carries little weight.

With the full vocabulary, the model made 249 high-scoring choices on 613 separate positions. Of those choices 242 matched the reference. It abstained on 364. Across all 8,399 long-passage positions the number of high errors fell from 100 to 72 against the previous model, while correct high choices fell from 5,068 to 4,595. The trial failed the criteria for replacement.

## An open position in a ritual sequence

After the known tests, 22 of 31 unassigned forms appeared on eight or more source families. The greatest support for one word passing both the cutoff and agreement across all three channels came from five families. The minimum is eight and at least two thirds of related families. Different contextual frames and stable support after removing one family or the most common phrase are also required.

One separate schedule check examined 27 positions across 18 families. On H35885 the dates fit ten-day steps in the order of passages 3, 2 and 1. A possible rite appears between two other rites in the sequence. The three passages give a single family observation. The dates constrain the role without establishing an exact word. After the local analysis, [Ochiai’s study, pp. 59–60](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=59) showed that the sequence had already received scholarly attention.

## Image checks

The [source catalogue](sources.md) records the 1914 photographs, two 1916 rubbing volumes and photographs from Berlin and Paris. The archive retained 71 additional files totaling 80,644,794 bytes. A 1914 photograph and an existing drawing of H10405 place visible clusters on different sides. Both orientations remain as supplied.

Two passages were located for each of seven printed specimens. Of 132 positions, 107 had comparable windows and 100 retained detail in both views. A separate test of 47 locations on one Berlin specimen accepted 26 correct visual matches and abstained on 21. With the correct comparison removed, the visual cutoff accepted seven substitutes. Repeated markings remain a hazard under different lighting.

No new training labels, independent votes, translations or readings were adopted. The next comparison should hold the rate of answering known cases approximately steady while testing whether the model declines more convincing substitutes.
