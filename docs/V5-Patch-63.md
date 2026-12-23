# V5.10.4 · Testing a proposed reading

[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 06](../notebooks/06-testing-a-reading.ipynb) · [Measurements](../results/V5-Patch-63.json) · [Previous study](V5-Patch-62.md)

**The archive gives us a direct check on the strongest grammatical clue for H32397.** Six of seven comparison families favor 歲 (*suì*) in the frame 其佑◇于 (*qí yòu ◇ yú*). The identical seven examples led to an incorrect answer for a known sign on H32378. Both gaps on H32397 remain open.

## A check with known answers

We searched 25,027 labeled positions in complete stretches of at least five signs. We grouped copies and related records into families and kept the comparison families separate from the targets. For each test we hid the answer and its repetitions in that passage. The search used the original sequence on either side of the gap.

We tried the longest match first, up to six neighbors in total and four on each side. An interior gap needs text from both sides. At a passage boundary the match can use one side. We stopped at the first width that produced a usable vote from at least three families.

A family with conflicting answers counts once in the denominator and casts no vote. A candidate needs at least three supporting families, two distinct normalized passage patterns, a clear lead and at least 80% of all matching families. It must also appear on our list of 185 ordinary word candidates.

| Minimum neighbors | Hidden positions | With parallels | Answers | Correct | Precision | Coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Two | 3,422 | 910 | 35 | 29 | 82.9% | 1.02% |
| Three | 3,422 | 273 | 17 | 16 | 94.1% | 0.50% |

The stricter rule answered on 15 of the 271 test families. **Its 94.1% describes just 17 answers.** The rule declined to answer for 3,405 positions. Both rows use the same test set.

## The mistake that matters for H32397

On H32378 the archive label is 匚 (*fāng*). We use it as the test key and leave its historical sense open. Six families voted for 歲 across five different passage patterns. One voted for 未 (*wèi*). The incorrect answer still wins when we remove any one family and hold the frame fixed.

| Object | Observation | Effect on the proposed word |
| --- | --- | --- |
| H32378 | The six votes favoring 歲 disagree with a known label. | The phrase can mislead the search. |
| H32397 | Two gaps share the same form, neighbors and seven source families as the test error. | Count one target family and one set of votes. |
| H32673 | A different form has four matching neighbors. Five of its six voters are among the same supporters. | Examine this form separately. |
| H377 | The form found on H32397 appears immediately before a separately labeled 歲. | Check adjacent signs before making a substitution. |

The H32397 form occurs 43 times in 33 families within the screened set. **Twenty instances across 15 families** are followed immediately by 歲. Replacing the form everywhere would yield 歲歲 (*suì suì*) at all 20 positions. Repetition is possible, so this observation weighs against an automatic replacement without settling the reading.

## Independent checks

The initial image review retained 334 open positions. A further check on the quality of paired views left 318 positions in 240 families, representing 154 written forms. Some may be familiar signs with a missing catalogue entry. The held test and this screen share 87 artifact families, so the open screen provides no independent accuracy estimate.

- **Grammar.** Of 318 positions, 27 had enough parallels, and three passed the voting rule. All three proposed 歲. The visual search placed 歲 outside its first three candidates in all three cases.
- **Another catalogue.** A separate check of 29 proposals, including weaker matches, found no exact agreement in 5,135 longer passages. This comparison was excluded from training. Missing coverage remains possible.
- **Repeated forms.** We compared 225 known recurring forms. Of 131 with enough examples, images alone ranked 82 correctly, grammar alone ranked 12 correctly, and the combination ranked 90 correctly. On the 41 eligible ordinary words, images and the combination each ranked 26 correctly. None of the 13 open recurring forms met the full acceptance conditions.
- **Orientation.** Using a mirrored view only when both rubbing and drawing improved changed 446 correct answers to 445 among 620 eligible examples. On a second panel the count rose from 139 to 141 of 191. We kept the original orientation.
- **Grouping.** We scored trios of visually similar signs from different families by their weakest pair. Of 324 high-scoring trios, 307 shared one known label. For trios spanning different written variants the count fell to 11 of 28. No open trio cleared the threshold.

## Requiring complete agreement

We divided the reference material into five family groups and tested each group against the others. This exploratory check reused reference data. It yielded 2,000 supported positions among 11,249 tested in 3,030 families.

| Agreement required | Answers | Correct | Wrong |
| --- | ---: | ---: | ---: |
| At least 80% | 104 | 99 | 5 |
| All families | 85 | 81 | 4 |

Unanimity would have avoided one error at the cost of 18 correct answers. We retained the original rule for finding comparisons. No new reading passed the full review, and all 17,150 passage scores remain unchanged.
