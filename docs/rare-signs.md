# Rare signs and the direction of their strokes

[Notebook 44](../notebooks/44-rare-signs.ipynb) · [Aggregate measurements](../results/V6-rare-signs.json) · [Verification code](../tools/rare_signs.py) · [Patch notes](../CHANGELOG.md)

**The first rare-sign search made four strict matches. Three were wrong in exactly the same way.** On H32398, H32786 and H33029 it returned 左 (*zuǒ*) for the catalogue label 佑 (*yòu*). The references had branches on the other side. A model trained to ignore reflection can erase this difference.

We use this test to decide which images to compare manually. It yielded **no newly verified translation**. A sign can resemble a labelled example, fit the right part of a sentence and still have several plausible readings.

## Search with three examples

We trained three encoders on 8,168 paired occurrences of 181 common signs. The reference collection held three examples for each of 112 other, rarer signs. Reference and query images came from linked source groups excluded from training. We also removed repeated and reflected pixel matches. A drawing and a rubbing of the same inscription count as one occurrence.

In each training step we sampled 24 classes, four source groups per class and both image views. The loss combined ordinary classification with a contrastive term that brings examples of the same label closer. Three runs used weights of 0.32, 0.61 and 0.08 on that second term. The fit used 2,880 steps per model. The original runs allowed horizontal reflection at training and evaluation.

At retrieval time we centered the image features on training examples. Each reference label received a weighted score from its centroid (45%), the median of its three individual similarities (30%) and the weaker of the two view-specific similarities (25%). In the first trial 631 of 6,567 test positions had an answer among the 112 references. The other 5,936 were a check on false matches.

| Search signal | First choice, of 631 | In first five, of 631 | Labels found in first five source groups, of 112 |
| --- | ---: | ---: | ---: |
| Reduced pixels | 93 | 220 | 17 |
| Drawing | 501 | 585 | 103 |
| Rubbing | 379 | 511 | 92 |
| Centroid of both views | 487 | 587 | 104 |
| Prespecified combined score | 478 | 580 | 104 |

The last column reverses the search. For each requested label, the algorithm ranked candidate positions from all 970 plates, keeping one per linked group. The higher success count in this direction reflects a different task. Finding one good example of a form is easier than identifying every occurrence.

## The cost of ignoring direction

The strict filter required the drawing, rubbing and median matches to agree with the combined choice. We used the weaker view score plus half the lead over the runner-up. The acceptance threshold was the largest wrong score on the development set. A score is a ranking statistic, never a probability of decipherment.

After inspecting the three 佑 errors, we repeated training without reflection. The seeds, batches and remaining transformations stayed fixed. Each condition used its own development threshold. The original test is a diagnostic comparison after choosing this follow-up. Two further panels were reserved before running it.

| Training / evaluation | First choice, of 631 | Correct / accepted | 佑 read as 左 among strict errors |
| --- | ---: | ---: | ---: |
| Allow mirrors / average mirrors | 478 | 1 / 4 | 3 |
| Allow mirrors / preserve direction | 473 | 24 / 26 | 0 |
| Preserve direction / average mirrors | 469 | 2 / 4 | 2 |
| Preserve direction / preserve direction | 438 | 38 / 43 | 0 |

For each test 左, we compared its score for 左 against the scores of all 63 test examples of 佑. Preserving direction at both stages improved the count from 336 to 532 wins in 630 orderings. Those pairs reuse 73 positions. They do not represent 630 independent sources.

The broader check was less reassuring. On 29,356 additional labelled positions from protected sources, the original strict rule made seven errors. Preserving direction at both stages made **51 errors in 77 acceptances**. On another 7,752 positions with no possible correct answer, the two rules accepted six and seven false matches respectively. A separate check that searched from a single reference to the candidate and back still made 25 errors in 82 strict matches on the main panel.

**Decision.** Keep both directions available for retrieval. Flag conflicts for inspection and withhold all automatic word assignments. The failed examples are valuable because they expose a visual equivalence the model should not assume.

## H10321 and the limits of a familiar phrase

We trained language models on 3,264 positions from 1,983 groups. They considered seven signs on each side of a hidden word, without crossing a gap in the recorded order. The main task recovered one of 83 written answers. A second task recovered a broad lexical class. Three runs used the ordinary contexts, three hid animal vocabulary and four folds excluded groups of possible answers. We tested the models on known inscriptions before looking up earlier interpretations of the proposed readings.

| Evaluation | Model first | Literal first | Model top five |
| --- | ---: | ---: | ---: |
| All 998 linked sources | 436 | 379 | 652 |
| 918 after excluding exact repeated inputs | 384 | 331 | 581 |
| 761 after excluding repeats across alternative encodings | 304 | 264 | 474 |
| 146 rare examples within the 918 | 28 | 22 | 59 |
| 83 interrupted contexts, separate panel | 29 | 26 | 51 |

The literal score weights exact matches most heavily next to the gap. It had 333 tied first choices on the 918-position panel. The report uses deterministic tie breaking. No strict word nomination survived the cross-check. Removing the correct answer also exposed weak generalization. On 42 unrepeated examples of six hunting verbs, only three recovered the intended activity group. All six belong to the same class, so this is a stress test of the broader model.

On H10321 the same form appears before 鹿 (*lù*, deer) and after 允 (*yǔn*, indeed). The model preferred 逐 (*zhú*, pursue) twice. With animal terms hidden it ranked 逐 second both times. H10310 supplies an important control. Its accepted 獲 (*huò*, capture) occupies both positions. In the narrower construction 其 … 鹿 (*qí … lù*), all seven eligible parallels have 獲. This explains how a model can be highly consistent and still miss the word.

[Shan Yuchen, examples 1, 4 and 5](https://www.ctwx.tsinghua.edu.cn/__local/5/75/AC/64BBBF672D692BFD7DA4DEF25DB_CF03D9F4_6CDC5.pdf?e=.pdf#page=2) had already proposed 逢 (*féng*, encounter) on H190, H10303 and H10321. The article [sets aside six other fragments in this archive](https://www.ctwx.tsinghua.edu.cn/__local/5/75/AC/64BBBF672D692BFD7DA4DEF25DB_CF03D9F4_6CDC5.pdf?e=.pdf#page=4). An [alternative account of the hunt on H190](https://www.zywhyj.cn/Uploads/PdfFile/2024-09-30/66fa049fca9c4.pdf#page=12) involves following tracks. We keep the two interpretations separate. The passage numbers matter, since a catalogue code can cover different uses.

## The boundary of a sign

We trained a separate image test on 10,731 isolated signs from 193 classes, 1,880 pairs of adjacent signs and 1,880 tall single signs. The evaluation used 1,397 source groups.

- A learned cut recovered both labels on 471 of 580 real adjacent pairs. A midpoint cut got 407. Learning the boundary recovered 70 and lost six.
- Among 102 boxes already annotated with multiple characters, the learned cut recovered 19. Only 66 had both answers in its vocabulary. Its sole strict acceptance was wrong on H30500.
- H35986 resembles 羊 (*yáng*, sheep) above 牛 (*niú*, cattle). Of 36 occurrences in this family, 19 supported both parts in both views. Three passed the strict check across two linked sources. [Wang Tao, printed p. 73](https://rhinoresourcecenter.com/wp-content/uploads/2006/12/1175860225.pdf#page=11) and [Guo Shichao](https://m.fx361.com/news/2017/0703/16006701.html) discuss the earlier colour interpretation on H36003. It cannot be transferred to every similar outline.
- We compared 14 uses of another catalogue form with [Schwartz’s Huayuanzhuang East edition](https://doi.org/10.1515/9781501505294). Seven uses on five sources pointed to a participant. HD181 had a segmentation disagreement. The remaining six need separate work.

## Consequence for the ordinary-word search

Across 192 screened positions, the closest visual match from 48,084 comparison examples had a spelling in the grammar vocabulary only 64 times. Three of those 64 were among the first five language choices. None ranked first in both.

| Plate | Reason to withhold the reading |
| --- | --- |
| H32513 | The image suggested 犬 (*quǎn*, dog). The analogous line on H32512 already has a [published pig reading](https://www.dl-library.net.cn/publication/pub_content.php?flag=10&id=272). The shared parallel supplies no independent confirmation. |
| H35549 | The edge intersects the form. 伐 (*fá*) ranks third in the grammar test. |
| H30953 | The image box may contain more than one component. A whole-box match with 狩 (*shòu*, hunt) cannot decide the reading. |

The local reader now has 114 comparisons. Seventeen new entries and twelve revised bilingual summaries record these checks without changing historical labels or translation scores. The public notebook rebuilds the arithmetic from aggregate counts. Source images, transcriptions, trained weights and private reference collections stay outside this repository.
