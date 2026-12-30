# A name in a fishing passage

[Notebook 60](../notebooks/60-command-roles.ipynb) · [Study data](../results/V6-command-roles.json) · [Checks](../tools/command_roles.py) · [Previous study](parallel-passages.md)

**Decision for H10471**

A person is a plausible subject of 獲魚 (*huò yú*, catch fish). A personal name is an earlier published interpretation. We set the sign aside. We have no basis for reading it aloud as 夾 (*jiā*) or translating it as the action of flanking.

## Three separate claims

| Claim | Evidence | Limit |
| --- | --- | --- |
| The position can hold a participant | 雀 (*Què*) on H10201 and H10202, 王 (*wáng*, king) on H10310 | The first two belong to one linked source. H10242 has a grammatical marker in this position. |
| The spelling could be related to 夾 | The H10471 drawing ranked 夾 second among 334 alternatives | The rubbing ranked it seventh. The lower element meets a fracture. The composite rank was third. |
| The sign is a personal name here | An independent check found a published name interpretation of this exact passage | The models have no label for a specific individual. A personal name can share a spelling with an ordinary word. |

The archive uses 𫯦 as a transcription. It has no modern pronunciation assigned in this study. H10472 preserves the lower figure more completely. H10473 has an intervening gap. We leave the missing words open.

## Command experiment

The earlier classifier often read a participant as an action. We annotated 69 command spans from 64 linked groups, with 41 participants or titles and 28 actions. An answer may contain more than one graph. We hid the entire span, its length and any repeated target forms inside the window. Only the surviving words, their grammar categories, boundaries and missing positions contributed features. We drew no labels from the articles below.

We fitted a linear model and a small neural network at each of three random starts. Each known question had a separate training mask. Related target forms, shared target characters, identical normalized windows, target pixel matches and linked sources were excluded. We averaged six outputs for each question. The 69 internal predictions are cross-fitted. The 74 earlier examples come from separate sources. We also report the 21 examples covering 16 answers completely absent from the 69 training labels. These targets were unfamiliar to this fit. Earlier work had already examined some of the objects.

| Task | Model | Following-word rule |
| --- | ---: | ---: |
| Cross-fitted command spans | 50 / 69 | 52 / 69 |
| Earlier command examples | 59 / 74 | 61 / 74 |
| Unseen answers within that panel | 14 / 21 | 19 / 21 |

The rule assigns a participant when the next word is a predicate and an action otherwise. On the 74 earlier examples, the model recovered 29 of 37 participants and 30 of 37 actions. The rule recovered 25 participants and 36 actions. The model gained seven answers and lost nine relative to the rule. The previous classifier got 39 of 74. The new experiment changed the context representation as well as the training material, so the difference cannot be attributed solely to the 69 annotations.

Hiding the following sign during fitting and testing reduced correct calls from 109 to 89 across the two panels. Removing two training examples with possible order gaps gave 108. The agreement screen required the three starts to favor the same side and the mean score for it to reach 0.85. It retained 37 answers, including four mistakes. The scores are uncalibrated.

Only H6561, H6563 and H689 preserve 令 (*lìng*, order) immediately before the study sign. H6561 favors an ordered participant. H6563 leans toward an action. H689 lacks a clear following sign. The evidence conflicts even before considering whether the three damaged forms belong together.

## Moving beyond commands

H10471 has no adjacent command marker. We ran a separate transfer test before 獲 (*huò*, capture), 擒 (*qín*, catch) and 執 (*zhí*, seize). The reference pool has 1,222 positions across 1,045 groups. For each test sign we excluded its family from training lines, withheld the study objects and kept the three capture constructions out of training. The main model masked which capture verb followed. We scored 98 cases across 15 answer forms and left 61 other positions unscored. Labels group known signs by typical use. These are imperfect proxies for the role in each passage.

A simple rule picked a participant after 卜 (*bǔ*, divine) or 貞 (*zhēn*, put a question) and a grammatical marker elsewhere. It got 80 of 98, missing all ten activity cases. The model got 41, recovering seven activity cases but missing 50 of 70 markers. With one case per source the counts were 60 and 28 of 75. The nearby 16 examples contain 13 participants and three markers. Both approaches called every one a participant. Neither distinguishes a personal name from a title.

## Checking the drawings against the rubbings

We used six existing image encoders and the earlier two-view cutoffs. The control panel used 334 spellings absent from visual fitting, each with three separate source groups. Each image took a turn as the unknown against two examples per spelling. The average of the two comparisons determined the rank. Neither the tested groups nor identical target crops were present in the fitting set.

The combined view recovered 500 of 1,002 in first place and 666 in the top three. Only 25 queries passed the stronger requirement of matching both correct examples in both views. Two queries matched two examples of the same wrong spelling. The rotations share images. The counts describe this test panel.

All three 夾 controls ranked first. Only the pair H20187 and H24241 passed the stricter test. H24242 illustrates a weak rubbing. We excluded H24240 and H24244 because other signs on their plates had appeared during visual training.

We then compared 31 catalogue occurrences on 30 plates in 28 linked groups. Each had three 夾 references. We also repeated the comparison with each pair separately. On H10471 the three pair choices gave ranks 3, 4 and 1. H4441 matched one 夾 and also matched two examples of 去 (*qù*, go). The result depends on how we sample references. None of the 31 positions matched two 夾 controls in both views.

## Independent reading check

We saved the model results and our provisional analysis before this literature check. The project had previously examined the plate. The test measures generalization to held sources. We make no claim of historical priority.

- [Huang Tianshu, preface to *Jiǎgǔ Pīnhéjí*, example 7, 2010](https://www.fdgwz.org.cn/Web/Show/1264) explicitly discusses H10471 and takes the graph as a personal name.
- [Jiang Boyi, National Taiwan University CASE, 2023](https://case.ntu.edu.tw/blog/?p=42916) leaves the graph open and presents the quantity as a divination about whether the catch might reach thirty thousand fish. His date reads 癸卯 (*guǐmǎo*). The local transcription gives 癸未 (*guǐwèi*). We did not resolve the discrepancy.

## Two other suggestions tested

A separate context model used 7,257 examples from 147 spellings. It recovered 12 of 24 held spellings in first place and 18 in the top three. It then screened 78 groups of recurring signs covering 864 selected positions. Two initial suggestions crossed the development threshold. Both fell below it when we expanded the list to 195 possible answers.

| Candidate | Positions | First in repeated searches | Initial margin | Wider margin |
| --- | ---: | ---: | ---: | ---: |
| 祭 (*jì*, sacrifice) | 16 | 30 / 30 | 0.465 | 0.225 |
| 尤 (*yóu*, trouble) | 17 | 19 / 30 | 0.466 | 0.069 |

The repetitions reuse evidence. H35530 and H35749 already show a separate known 祭 beside the proposed form. The second suggestion depends heavily on the formula with 亡 (*wú*, there is no). Neither clears the margin of 0.452 in the wider test.

## Source checks

We inspected 17 additional sheets for 18 long entries. Sixteen entries appeared directly on their requested sheets. Two volume 18 locators were one sheet late. The correct pages were already in the archive. Across 56 inspected sheets, 117 previously reviewed links still agreed with the printed ranges. We preserve the original addresses and use only inspected overrides. These editions stay outside training.

## Reproducing the analysis

Run `python tools/command_roles.py` from the repository root, or execute the notebook to inspect the confusion matrices, compare paired outcomes and vary the strength of a proposed match. The public files reproduce the calculations from aggregate data. The restricted images, per-position training rows and model weights stay in the local archive.
