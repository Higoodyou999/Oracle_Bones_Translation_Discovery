# V3 Patch 4 · Does a proposed meaning fit different bones?

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/summary.json) · [Notebook](../analysis/cross-bone-V3-Patch-4.ipynb) · [Dictionary](dictionary.md)

## The 12 recurring forms

We revisited 246 eligible positions across 131 catalogue objects. Some of those positions had no narrower V3 Patch 3 proposal. The objective was to test whether each form’s leading hypothesis survives changes in surrounding wording.

| Result | Forms | Interpretation |
| --- | ---: | --- |
| Consistent so far | 2 | A possible animal offering recurs in at least two objects and two different wording patterns, with no strong contrary vote. |
| Mixed | 3 | Some contexts support the hypothesis, while other local and cross-object votes disagree. |
| Inconclusive | 5 | The model did not produce enough agreement to endorse the use. |
| One pattern only | 2 | The repeated wording leaves no independent local pattern to test. |

The form illustrated by **HD296** had a fit on 9 of 10 comparable objects in six different patterns. The form illustrated by **HD228** had a fit on both of two comparable objects. Both suggest a possible ritual offering, 祭牲 (*jì shēng*). The evidence leaves species, identity and ancient pronunciation unresolved. These are candidates for review.

The form on **HD241** is a useful counterexample. V3 Patch 3 proposed an offering on all 24 objects. V3 Patch 4 found a fit on 17 objects under a stricter test, with disagreements on three objects. Counts can overlap when the same object contains multiple positions.

## How the comparison works

1. Eight GPU-trained context networks read up to ten positions on each side of a hidden center. Five models each withheld a group of normalized written types, including appearances as neighbors. The three full models supplied estimates for unresolved positions. The networks ran for 11 epochs each with validation checkpoint selection.
2. The query object and its matching local wording pattern are excluded from the other-object comparison. When either side is missing, the frame uses the nearest two slots on the available side. Date signs, kin, animals and numerals are grouped so small substitutions do not masquerade as different patterns. This is a local approximation. More distant wording can still be shared.
3. Other occurrences supply masked predictions without exposing their target labels. Predictions are averaged within object and pattern, then across patterns. A second estimate fits a probability distribution on the GPU by minimizing mean symmetric Kullback–Leibler divergence to the contributing distributions. The local prediction is excluded from that fit.
4. A fit requires the local estimate and both forms of pooling to select the original hypothesis. Local and fitted scores must each reach 0.25. No candidate spelling or source label is written back. The model can abstain.
5. The 12-form review list orders by number of supporting patterns, then supporting objects and available comparisons. High recurrence can coexist with disagreement. The markers on this list are separate from the ranks of translated passages.

## Known-sign controls

The test used 5,881 known positions from 181 written types. Each had at least two context signs and a differently worded comparison on another object. The broad category was hidden. Scikit-learn supplied the frequency baseline, accuracy and macro F1. Object splits were preserved, and mixing weights were selected on development objects outside the target type group.

| Estimator | Correct positions | Position accuracy | Mean accuracy per type |
| --- | ---: | ---: | ---: |
| Most frequent available family | 449 | 7.6% | 3.3% |
| Local wording | 1,446 | 24.6% | 23.2% |
| Other bones, arithmetic average | 1,710 | 29.1% | 26.2% |
| Local and arithmetic blend | 1,685 | 28.7% | 27.4% |
| Local and fitted profile blend | 1,539 | 26.2% | 22.1% |

The simpler other-object estimate leads on positions, and the arithmetic blend leads when each written type gets equal weight. The fitted profile serves as an additional agreement check. For 2,440 positions, the entire target glossary family was absent from the corresponding training fold. Only one test type carried more than one proxy label. These controls give limited information about words used in several senses.

**Abstention changes the picture.** The strict check retained 1,063 positions and matched 1,018. Calendar signs dominate those totals. Outside the stem and branch families it retained just 60 of 4,286, with only 15 correct. One retained prediction of a ritual offering matched. The fitted blend before filtering got only 4 of 49 animal examples right. The model cannot independently establish the proposed offerings.

## Reading order and rankings

Three additional link models trained on the RTX 5070 Ti for 14 epochs each, using 548,529 training pairs and 67,292 development pairs. The current rubbing path indicators were removed from the input. The first trial improved correct links but increased crossings to 97. The release restricted the model to one edit per object and stronger evidence for changes across paths. The selected policy moves boundaries or swaps connections. It uses a matched drawing. Standalone uploads retain V3 Patch 2.

| Internal benchmark, 994 rubbings | V3 Patch 3 | V3 Patch 4 |
| --- | ---: | ---: |
| Correct consecutive links | 4,739 | 4,741 |
| Unnecessary splits | 227 | 225 |
| Cross-passage links | 92 | 92 |
| Complete passages in order | 596 | 596 |
| Correct links on multi-passage rubbings | 2,853 | 2,854 |
| Correct known sign readings | 6,481 | 6,484 |

There were three gained links and one loss. Two crossings were corrected and two introduced. Whole-object resampling gave a descriptive 95% range of −2 to +6 for the net change in correct links. The test set was reused during development, so this small change needs an independent check.

We also placed known neighboring reference labels in predicted rubbing order. Of 199 comparable positions, the local winner changed at 71. Another 47 positions were unplaced or had insufficient context. This checks the sensitivity to order and lost neighbors. It is separate from reading unlabelled images end to end.

Eight of the 196 proposals lost 10% of the wording component because multiple matching objects had just one wider normalized pattern within four positions on either side. This is an editorial discount. One other score changed from rubbing evidence. In total 21 ranks moved. Among 17,150 passages, 15 order scores rose, five fell and 3,060 ranks moved. No score bonus was given for a recurring model guess.

## Reproduction

Use the [snapshot instructions](sources.md) to check the aggregate results. The notebook runs against the summary and CSV with a Python kernel and IPython. It performs no downloads or training. The training data, checkpoints and working reader remain in the local research archive.

[Full patch guide](patch-guide.md) · [All results](../results/README.md)
