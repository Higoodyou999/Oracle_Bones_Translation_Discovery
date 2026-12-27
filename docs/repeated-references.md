# The risk of counting the same evidence twice

[Run Notebook 23](../notebooks/23-repeated-references.ipynb) · [Aggregate measurements](../results/V6-repeated-references.json) · [Reading audit](reading-audit.md) · [Source policy](sources.md)

## The finding

On H9055 an unmapped sign resembles 行 (*xíng*). Two separately sourced comparison sets favored that label on eight of eight query sources. In the second set, seven searches returned to the same closest example. Across both sets only five distinct reference families supplied the nearest examples. The eight queries are distinct. Their evidence is partly shared.

The grammar did not place 行 (*xíng*) in the first five in both sets for any of the eight. On the corresponding known group the context models did so six times. All six followed 卜 (*bǔ*, divination), a position that can identify a diviner. A name remains possible. Neither the verb 前往 (*qiánwǎng*, to go) nor any particular person's identity is established.

**New words** — No previously untranslated use received a confirmed modern Chinese translation. Repetition of a written form, a missing catalogue entry and a missing interpretation require different checks.

## A test that looked cleaner than it was

The study used two visual networks and two models of the surrounding inscription. Each available label had sixteen references, divided into two sets of eight. A source family groups records believed to depict the same artifact. A family can supply more than one label, but its records always stay on the same side.

Each test used eight query families and counted a vote only when the same label led in both sets for the same query. We ran 176 such tests across 80 labels. The queries span 1,408 different families. Labels and reference examples recur across tests.

1. Offer the correct label along with 78 other choices.
2. Repeat with the answer removed and an alternative restored. The number of choices stays at 79.
3. Require agreement on the same label from six or more of the eight queries.
4. Compare the full group of eight queries with each group of eight references.

For the last step we measure differences in drawing, rubbing and context features. We compare the separation with all 6,435 equal divisions of sixteen examples, treating reversed halves as one division. A mismatch vetoes a suggestion. Surviving this check does not prove equivalence.

| Decision on the first allocation | With the answer | With the answer removed |
|---|---:|---:|
| At least six votes | 96 | 25 |
| Both group comparisons agree | 89 | 0 |
| Three different informative phrases | 60 | 0 |
| At least one agreeing source with strong grammar as well | 39 | 0 |
| Three such sources and separate support from both image types on six examples | 4 | 0 |

The original allocation rejected all 25 wrong majorities. We then changed only the allocation of each label's sixteen references. The same 52 families contributing to multiple labels stayed together. The allocation procedure does not make every valid partition equally likely. The results are a sensitivity check on this archive.

| Wrong matches surviving the two full-group checks in one allocation | Number of allocations |
|---|---:|
| 0 | 57 |
| 1 | 94 |
| 2 | 84 |
| 3 | 21 |

**199 of 256 allocations had at least one wrong match.** The 325 wrong decisions came from just six recurring panel and label combinations. They included 270 reassignments of 月 (*yuè*, moon or month) to 夕 (*xī*, evening), 22 in the opposite direction and 33 of 人 (*rén*, person) to 匕 (*bǐ*, catalogue form). Recurrence across the same test cases cannot stand in for independent evidence.

Requiring three informative phrases and one supporting context still left errors in 189 allocations. The strictest condition let no wrong groups through in this test. With the right answer present it retained only one to nine of 176 groups per allocation. None passed it in all 256. The group check uses examples already involved in candidate selection. The study cannot yield a calibrated probability of decipherment.

A separate implementation recalculated votes and all 66,278 recorded group contrasts using the same learned features. The calculations matched. Repeating the arithmetic checks implementation consistency. New observations are needed to test generalization.

## A date and a ritual on the same bone

On H177 the catalogue uses 御 (*yù*) twice in one line. The opening is conventionally read 甲午 (*jiǎwǔ*), day 31 in the sixty-day cycle. The later form includes extra components and can refer to 禦祭 (*yùjì*), a protective rite. An earlier reader paraphrase already made the distinction.

In a separate test, the paired image classifier recovered 353 of 364 known branch labels with 62 alternatives. Requiring a compatible calendar branch increased that to 362. This second score includes information about the date structure. With the 37 disputed openings held out, the free image choice favored 午 (*wǔ*) on all 37. Thirty cleared the stricter image check and 26 also had consecutive order labels. The dates had already appeared in earlier paraphrases.

The [Hong Kong Observatory cycle](https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm) supports the date arithmetic. [Zhu Qixiang, page 18](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/12_01.pdf#page=18) records the opening of H177. CUHK provides separate comparisons for [the day branch](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%8D%88) and [the ritual graph](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%8D%88&sub=1). These comparisons followed the model test.

## Retraining with suspect roles removed

One training plan assigned a ritual meaning to 22 likely dates among 172 examples of 御 (*yù*). In a second plan, 83 of 100 examples treated as movement under 行 (*xíng*) followed 卜 (*bǔ*). Some of those slots may be names. We excluded doubtful date lines and potential diviner positions, masked the latter in surrounding training examples and kept the original evaluation positions.

On 347 known examples, selecting among all roles was harder than selecting between two preset options. Over three matched runs the filtered models got 339 to 341 right with two choices and 269 to 276 with all roles. The earlier models did slightly better on the broader task in each run. In another test of 1,375 labelled positions the score rose from 415 to 422. Forty-six gained a correct label and 39 lost one.

A group interpreted as a rite gained a sixth source vote out of eight, yet the same test accepted 小 (*xiǎo*, small) as a number on a control. These roles are approximate. No automatic promotion is justified.

## Implications for the archive

The study selected 224 unmapped occurrences in 28 groups, covering 222 passages, 213 plates and 208 families. Every group had eight distinct families, but some families contributed to multiple groups. Only two groups had eight longer examples. Published proposals already existed for both. None of the 28 groups cleared both full-group checks in the original allocation or the 256 repeats.

The reader keeps the catalogue, the proposed reading and the modern paraphrase separate. A proposal for a diviner on nine lines moved out of the main interpretation. The candidate name was absent from the comparison vocabulary, so the omission is a limit on what we can test.

[Notebook 23](../notebooks/23-repeated-references.ipynb) reproduces the count checks with Python's standard library. Aggregate results contain no source images, transcriptions of passages, crop coordinates, model weights or sign-level training data.
