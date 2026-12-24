# V5.11.3 · Recovering known words and leaving unknowns open

[Patch Notes](../CHANGELOG.md) · [Notebook 14](../notebooks/14-missing-answers.ipynb) · [Measurements](../results/V5-Patch-71.json) · [Methods index](README.md)

**A blank is sometimes the most informative output.** After we removed 月 (*yuè*, month) from both word lists, 29 of 63 families supported 夕 (*xī*, evening) across the images and grammar. At least 42 were required. Even the drawing and rubbing together can preserve a misleading resemblance.

## Three decisions

| Decision | Evidence |
| --- | --- |
| Rank the candidate | Compare word scores even if the explicit blank leads. This measures retrieval. |
| Select a word for review | Require a mean score of 0.90 across the sources. The score depends on training and sampling. Treat it as a selection criterion. |
| Retain a research lead | Check the same word against physical views, grammar, distinct contexts and competing explanations. A pass still needs separate evidence of meaning and novelty. |

The two earlier classifiers covered 219 and 360 labels. Each used three independent fits. A new network assigns scores to 24 candidate slots and competes against a blank. For each candidate it receives rank, score differences, disagreement between runs and image quality measurements. It sees whether the smaller vocabulary can offer the word. It receives no plate ID, character identity or editorial answer.

We fitted five networks on an RTX 5070 Ti using 2,778 positions from 585 validation families. These included 170 natural absences and 68 answers found only in the larger vocabulary. A second pass removed the correct answer at the 2,608 remaining positions and rebuilt the shortlist. An additional check held out 1,032 positions from 190 other validation families. The primary written forms, words and families were excluded from the new fitting step. Earlier models had learned the reference words from other examples. These research panels have been used before.

Repeated occurrences are averaged within a normalized phrase. Distinct phrases have equal weight in a family. Families have equal weight in the final result. The paired check requires both views in the top five and both combined shape and grammar in the top three, with and without capping large score differences. The same word must remain first after removing individual families and each most frequent local pattern. We require eight joint votes, two thirds of all families, three distinct normalized phrases and two families with substantial inscriptions. The earlier fixed-weight rule must also agree.

## Known words first

| Written forms | Fixed first | New first | New top three | Score at least 0.90 | Full screen |
| --- | ---: | ---: | ---: | ---: | ---: |
| 60 unfamiliar spellings | 41 | 45 | 51 | 3 | 0 |
| 41 familiar spellings on other bones | 40 | 41 | 41 | 9 | 3 |
| 67 answers added in V5.11.2 | 52 | 59 | 63 | 3 | 0 |
| 98 additional forms on long inscriptions | 88 | 90 | 96 | 27 | 10 |

These rows can share source families. Do not sum them. Of the 67 added answers, only four written subtypes were absent from image fitting. Three ranked first. On the 60 unfamiliar forms, four answers moved up to first place, while top-three recovery fell from 52 to 51. The ten strict successes in the long test all had familiar spellings. They include 牛 (*niú*, cattle) and 禱 (*dǎo*, pray).

The model ranked a blank first for all 64 groups with unavailable answers. On individual validation positions it selected 3 wrong words among 58 such cases. The separate long test covered 8,399 positions across 226 families. Each target belonged to a passage of at least six slots with three other known words, on a bone with two distinct passages containing six known signs apiece. These positions were additional, though earlier tests had used other positions on the same bones.

The long test yielded 5,168 selections and 100 errors. Among 664 selections on unfamiliar spellings, 72 were wrong. Five high scores for 禍 (*huò*, calamity) came from positions recorded as 肩 (*jiān*, shoulder) on H33133 and H33134. A familiar forecast formula can narrow the topic while leaving the word itself uncertain.

## Wider search for recurring words

The initial pool of 1,432 unassigned positions included 223 from the previous test. Of 470 written forms, 22 spanned at least eight families. Those forms account for 561 positions on 380 families. Only three retained eight or more families with the longer passage rule. None cleared the selection cutoff. A missing catalogue translation alone does not qualify a sign as undeciphered.

| Study | Earlier families | Wider search | Long passages | Illustrated pairs |
| --- | ---: | ---: | ---: | ---: |
| Branching figure | 12 | 21 | 5 | 9 |
| Forecast sign | 9 | 19 | 6 | 6 |
| Arrow-shaped sign | 8 | 13 | 2 | 3 |

We inspected 135 paired examples, including three from the separate enclosure comparison. The Reader offers 18 clearer examples in the expanded comparison. Selecting illustrations after scoring does not change the test population. Cracks, incomplete strokes and nearby signs remain reasons to consult the full image.

A separate search for an action found two similar positions. Scanning another 63,969 candidate regions failed to establish a third family. On a known control, 34 of 51 pairs assigned to the same unread image group had different catalogue answers. Image retrieval alone provided no reliable identity test.

## Passage order and sources

The paired test added 14 correct links from 25 proposals on 3,628 held plates, without losing a correct link. Ten proposals were unusable. A drawing-only rule recovered 13 with one crossing. On a separate test of 734 pairs, the geometry-only comparison recovered 629 and the version using the rubbing recovered 596. The separate images provide pair order without annotated passage boundaries. No accepted link extended the context of an unmapped sign. Live order remains unchanged.

The [Kyoto register](https://chise.zinbun.kyoto-u.ac.jp/koukotsu/) grew by 69 rubbing sheets, 14 photograph sheets, seven index leaves and one independent scan of a damaged view. Among 150 target numbers on new sheets we found 83 earlier images, 64 candidates without an indexed overlap and three uncertain associations. A number alone cannot establish that a new object has been found.

The [Ochiai reference](https://koukotsu.sakura.ne.jp/top.html) now includes 2,636 records in the private Reader. The 1,265 additional line entries include 87 pointers to already stored sequences. We kept the source face marker separately when the spacing was unavailable. We rendered the original glyph outlines locally. None of these editorial forms supplied an answer to training.

[Sources and rights](sources.md) · [Run the calculations](../notebooks/14-missing-answers.ipynb) · [Previous study](V5-Patch-70.md)
