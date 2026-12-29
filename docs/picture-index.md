# Locating the right drawing

[Notebook 54](../notebooks/54-picture-index.ipynb) · [Audit counts](../results/V6-picture-index.json) · [Check the arithmetic](../tools/picture_index.py) · [Previous experiment](dates-and-actions.md)

A correct catalogue number can still lead a reader to the wrong page. In two stretches of the Huayuanzhuang index, the rubbing repeatedly fits the figure **one entry earlier** than the digital address. This matters when several signs differ by only a stroke.

We marked 31 possible shifts among 71 selected figures. Seventeen others matched the existing index or one of its components. We left 23 open. These examples were chosen because the records were long or an address looked doubtful. The counts cannot estimate the error rate of an entire catalogue.

## Five comparisons that explain the problem

| Printed figure | Rubbing favored by the images | Digital entry for that rubbing | Matching interior regions |
| ---: | --- | ---: | ---: |
| 63451 | HD267 | 63452 | 25 |
| 63458 | HD142 | 63459 | 26 |
| 63468 | HD17 | 63469 | 20 |
| 63471 | HD13 | 63472 | 19 |
| 63622 | HD113 | 63623 | 18 |

At 63451 the digital register repeats the reference from the preceding entry. A second repetition occurs at 63614. The pattern breaks elsewhere. For instance, HD170 fits figure 63481 at its original address. A global renumbering would move valid entries. We retained the original references and added a separate review register.

The digital address for 63622 points to one page. The next page is unassigned in the plate index. Together they contain the drawing, including its central cut and printed number. Ten additional two-page checks showed front and reverse views. A reverse view can help identify an object, but it cannot count as another occurrence of the word.

## A failed image rule

The source collections have different roles. The [Tiānyǐtáng index](https://eoracle.asia/) locates edition pages for visual inspection. The paired archive includes [OBIMD](https://doi.org/10.1038/s41597-026-06967-0) and separate AYNU rubbing records. Figures from the edition stay outside the language and image training sets.

1. Compare the outer boundary and internal line work. Similar shell shapes and restored edges can mislead this step.
2. Compare local cut patterns and ask whether the offsets agree across the surface. The first rule admitted **284 of 1,264 deliberately different addresses** on 79 panels. Some alternatives can be genuine index conflicts. This is an acceptance count for distractors.
3. After inspecting those mistakes, require at least 15 consistent regions spanning six areas, nine strong local matches and additional checks on correlation and combined score. Treat this higher threshold as an exploratory screen. It still needs independent testing.
4. Compare 63 drawing regions against 437 potential rubbing sources, then inspect 11 page pairs against the same collection. Some regions share a figure, and the two-page check revisits the incomplete figure. The 32,338 image comparisons reduce to 71 printed figures. Each local match describes part of an image. It confers no extra vote on a translation.

The [results](../results/V6-picture-index.json) record each flagged triple in the order printed number, HD number, count of aligned regions. The images and private transcriptions are omitted.

## Keeping the animal positions separate

The animal form on HD267 lines 4–6 differs from the one on line 10. The latter resembles the disputed form on HD142. The [published edition of HD267](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=274) gives an ewe reading in the offering context. The matching drawing helps compare the actual signs. A repeated gloss cannot establish that they have the same written form. The [earlier animal study](animal-review.md) remains a record of competing interpretations.

## A separate grammar test

After a day name the next graph can begin the subject of a command. For a deliberately hard test we hid the sign and everything to its left. We used at most nine following positions. The training set held 627 positions in 547 linked groups outside Huayuanzhuang. Approximate labels distinguished calendar branches from referring expressions. The spellings 子 (*zǐ*) and 巳 (*sì*) were excluded from visible words and training answers.

Four input choices with three GPU starts each gave 12 fits. We selected the combination of word identities and usage categories by balanced accuracy on 96 development cases. We then reused the fixed predictions in a second, exploratory comparison. It drew examples from other dependency groups in the same collection and gave no group more than one vote. A match on the first following word was required. Further shared words could increase its weight. The model prediction carried the weight of three initial votes.

| Panel | Length control | Selected system | With comparisons | Positions |
| --- | ---: | ---: | ---: | ---: |
| Primary | 207 | 249 | 253 | 313 |
| Transfer | 152 | 203 | 207 | 270 |
| Huayuanzhuang | 98 | 139 | 157 | 182 |

These were selected uses on previously inspected material. A rule that sees the preceding stem would have scored 182 of 182 on the last panel by construction. The right side supplies a second opinion only. Among the 30 Huayuanzhuang cases without a match for the next word, 19 were correct. Supplementing the model with just that first word scored 158 of 182. Longer comparisons did not improve this result.

HD150, HD336 and HD487 illustrate why event dependence matters. The records describe a closely related question in [Schwartz’s notes](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=194). Two local labels on HD487 differ at a position where the [edition](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=389) reads a title. The project now counts those three records together for this comparison.

## Decision

The important result is a way to prevent an address mismatch or repeated event from inflating the evidence. The priority for new readings is a sign used in several independent expressions whose sense changes predictably with grammar. This study added no accepted translation.
