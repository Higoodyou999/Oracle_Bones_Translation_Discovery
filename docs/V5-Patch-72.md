# Whole signs and missing words

[V5.11.4](../CHANGELOG.md) · [Notebook 15](../notebooks/15-whole-signs.ipynb) · [Measurements](../results/V5-Patch-72.json) · [Study index](README.md)

**The image model favored an arrow where the reference records a day sign.** On H13361, position 33768, the shape resembles some forms labelled 矢 (*shǐ*, arrow). The reference reads 寅 (*yín*), the second half of 甲寅 (*jiǎ yín*). A separate model that could see the context but had never learned 寅 as an answer placed a day-pair ending first. Hiding the two surrounding signs removed that clue. The visible context supported a role without identifying a particular day.

## A whole sign and its parts

A candidate can account for nearly every stroke in the crop while requiring extra strokes that the crop lacks. We measured ink coverage in both directions, on the drawing and rubbing separately. We preserved aspect ratio and compared each candidate to three training families. The reference library has 15,028 signs on 4,196 families, with at most one observation per label per family. No example gave another vote to a proposed reading on the test bone.

We trained five matched pairs of decision models using the same 2,778 positions on 585 families, initialization, blank option, optimization and 24-word shortlist. The comparison run had the 64 new input columns set to zero. The prior model from [V5.11.3](V5-Patch-71.md) was frozen separately.

| Test | Prior | New inputs off | New inputs on |
| --- | ---: | ---: | ---: |
| Right first-place word among 362 fresh positions | 289 | 288 | 294 |
| High-scoring errors on those positions | 5 | 5 | 7 |
| High-scoring errors with the answer removed | 8 | 6 | 11 |
| High-scoring errors on 8,399 longer positions | 100 | 95 | 113 |
| Same longer test with the answer removed | 181 | 177 | 202 |
| Right first-place word on 60 unfamiliar forms | 45 | 45 | 44 |

The fresh test reserved 57 families outside recent training and testing. It includes 153 positions with writing subtypes absent from the image training set. These shorter contexts are a separate test from the 226 families on multiple long passages. Both may include plates inspected in other work. Removing a word from the candidate list applies only where that word was available. Scores of 0.90 or above count as selections.

The trial gained 203 correct selections on longer passages but lost 157 earlier ones. It stopped eight errors and introduced 21. It failed the acceptance criteria. We retained the prior decision model and the existing translation rankings.

## A role without a translation

A separate GPU study divided the 360 labels into five groups and trained three models for each omitted group. An omitted word never appeared as a target or visible neighbor during that fit. Each eligible label was tested using its omission group. A previously absent word was tested across all five groups. No image, online reading or catalogue proposal was an input. The role labels come from compatible calendar pairs and word lists. They approximate a use, especially for signs with several senses.

| Long-passage category | Reference positions | Correct high-scoring calls | All high-scoring calls |
| --- | ---: | ---: | ---: |
| First and second slots of a day pair | 1,474 | 1,052 | 1,175 |
| Number | 381 | 104 | 148 |
| Time | 302 | 7 | 10 |
| Animal | 56 | 4 | 29 |
| Outcome | 187 | 38 | 74 |
| Movement | 177 | 2 | 12 |
| Offering | 159 | 2 | 7 |
| Hunting | 40 | 1 | 1 |

The remaining 5,623 reference positions fall outside those categories. Hiding both immediate neighbors reduced the number of correct high-scoring calendar classifications from 1,052 to 631. On 613 shorter positions from 130 additional families, 64 of 66 selected specific roles matched their reference. None of those 66 concerned the last five rows. The apparent accuracy on the shorter sample says little about the ordinary words we are trying to discover.

## A possible offering on five families

The wider grammar study covered 589 positions, 407 families and 31 forms. Twenty-two forms appeared on at least eight families. The offering lead occurred 25 times on 17 families. Five retained high offering scores even with both adjacent signs hidden.

H35453, H35615, H35616, H35866 and H35867 share the same normalized frame ending in 亡尤 (*wú yóu*, free of fault or trouble). Only one of 20 normalized phrases supports the stronger scores. On H35749 the same unassigned form appears between occurrences of 祭 (*jì*) and 協 (*xié*). The group needs 12 agreeing families, three high-scoring contexts and the remaining evidence checks. Its mean score was 0.465. We kept it outside the proposed word ranking.

### Surface damage and contexts

All five confident substitutions of 禍 (*huò*) for 肩 (*jiān*) on the long test trace to one family. The nine wider exceptions trace to two. A light band on the H33134 rubbing follows the boundary between labels. The same division is visually stronger in the repeated 貞 (*zhēn*), where the label stays constant. We kept the originals. The Reader shows an approximate position on a photograph for H35751 and a second impression for H33164.

## Reading across turns

At fixed box positions, the trial recovered 18 direct links on 883 plates, taking the total from 3,302 to 3,320 of 7,288. Five additional three-sign turns were complete. Crossings stayed at 68. Extra splits rose from 144 to 145. Seven proposed steps lack a matched endpoint. On the 338 multi-passage plates, ten direct links and four complete turns were recovered. A drawing-only comparison recovered 19 links at the same proposal budget.

Changing the box positions too gave 97 gains and ten losses. The result includes effects from matching the locations. On 29 other plates with numbered lines the prior single-view system recovered 77 of 96 supported links and the trimmed rubbing model recovered 70. That external test lacks paired drawings. It cannot establish the performance of the full paired proposal. Automatic order remains unchanged.

## Signs in historical views

The [1917 volume by James M. Menzies](https://archive.org/details/cihm_990806) supplied 30 historical pages. Of 42 selected figures, 13 have plausible matches and eight have at least two groups of five assigned signs. In figure 412 the outline favored H20724. The arrangement of internal marks favored H23077. We retained the rejected comparison for inspection.

Two [Taipei museum](sources.md) views brought the total to 32 new files occupying 5,364,215 bytes. The 59 marked regions are visual guides only. They add no training targets, newly confirmed physical bones or independent translation votes. Historical pages and museum images remain in the private archive.
