# When the outline matches

[Notebook 39](../notebooks/39-when-outlines-match.ipynb) · [Measurements](../results/V6-when-outlines-match.json) · [Checks](../tools/when_outlines_match.py) · [Patch notes](../CHANGELOG.md)

**The model kept choosing 宜 (*yí*), a ritual term, for signs that shared an outline but differed inside.** The first test looked reassuring. On 19 known examples it recognized 15. None of 400 alternatives scored high enough to pass. A wider search then found 270 false matches among 36,763 other labeled marks.

The change in results exposed a sampling problem. Selecting the 400 alternatives by visual similarity had missed many ordinary shapes that confused this particular network. Fifty-eight of its wider errors in the ordinary sample were 一 (*yī*, one).

## A fairer comparison

We kept the original 14 examples of 宜 for training. For each new model, we showed both the drawing and rubbing and compared the full sign with overlapping upper and lower regions. The revised models also saw the interior and the outside separately. They learned from 18,413 more examples of other signs, including 134 of the earlier mistakes. Related records and paired views stayed in the same split.

We set the decision cutoff above the largest score among 5,452 other marks in a separate calibration pool. We also applied that procedure to the original model. This separates the effect of retraining from the effect of raising the cutoff.

| Decision rule | Known 宜 recovered out of 47 | Other marks called 宜 out of 13,528 |
| --- | ---: | ---: |
| Original model and cutoff | 37 | 93 |
| Original model, wider calibration | 27 | 3 |
| Retrained model, wider calibration | 36 | 7 |
| Also require a passing interior | 26 | 0 |

The retrained model corrected 90 false matches and introduced four. It gained two correct examples and lost three. On the original 400 challenging alternatives it now makes two mistakes. The aggregate improvement therefore does not hold in every group.

The last rule came from inspecting errors. Its zero is an observation on this sample. It also sacrifices ten correct matches. An independent test is needed before adopting it. Totals omit the added training and calibration groups. Some counts share a source within each panel, and the same examples are scored by multiple methods. The frequencies in this deliberately selected sample do not estimate the probability that a newly proposed reading is correct.

## The three alerts

A separate text model used the surviving words while hiding the target. Rank 1 is the best fit among 806 written labels. It placed 宜 among its first five choices on only 4 of 35 known examples from withheld sources. Low ranks give little support but cannot rule a reading out.

| Plate | Upper part | Interior | Rubbing alone | Text rank for 宜 | Decision |
| --- | --- | --- | --- | ---: | --- |
| H17238 | Below cutoff | Pass | Pass | 495 | The context asks about continuation. The subject remains unclear. |
| H3159 | Pass | Pass | Below cutoff | 249 | The sign follows 子 (*zǐ*), possibly a title. Set aside as a potential name. |
| H3160 | Pass | Below cutoff | Below cutoff | 361 | The corresponding position also follows 子. Same caution. |

These are three alerts among 349 screened positions. The tests share the same images. None earned a translation. The two possible names leave **347 positions in 294 linked source groups** to review. Four recurring forms have at least eight sources and three different constructions in their first eight examples.

The older questions on H22698 and H32742 remain open. On the full-context test, 祭 (*jì*, offer a sacrifice) ranked first for H22698, and 尞 (*liáo*, burn an offering) first for H32742. Other encodings change the order. A model trained to identify 宜 cannot establish either proposed alternative.

## Counts and source corrections

The grammar model often guessed a number directly before an animal. On 519 positions the combined four-category model scored 323 correct, below the 347 achieved by always choosing a number. All 118 correct unanimous predictions were numbers. Agreement across fits preserved the bias.

The next experiment compared shapes with an explicit reference inventory. Removing the correct spelling from each of 905 additional cases led to 14 false matches. A check on parallel strokes reduced that to two. With the true answer present, the revised rule accepted 71 correct matches and one wrong one. Another 325 examples from entirely different spellings produced two false matches. The unresolved discrepancy on H24486 remains in the error count.

Before the image scan we set aside three uses before 犬 (*quǎn*, dog) and a fourth position with uncertain alignment. [Wang Ning discusses a ritual interpretation](https://www.fdgwz.org.cn/Web/Show/1073) that includes H2585. Comparing the original plates also shows that the longer wording cited under H15603 fits H15600 more closely. H15603 preserves a different, shorter fragment. Neither a repeated publication nor a second rendering of the same fragment adds another source.

[Previous study](independent-examples.md) · [Reader guide](../README.md) · [Research log](research-log.md)
