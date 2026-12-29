# When a familiar phrase supplies the wrong word

[Research notes](README.md) · [Notebook 49](../notebooks/49-grammar-cues.ipynb) · [Measurements](../results/V6-grammar-cues.json)

The mark on H22438 has a square frame. The grammar model supplied 乘 (*chéng*), which can mean “ride.” All nine trained models agreed. Two observations rule out treating that agreement as a translation.

* Every expanded training example of 乘 followed 望 (*wàng*). Eight positions came from seven source groups. Removing just the visible 望 at prediction time left all eight examples in training and changed the leading answer to 百 (*bǎi*, hundred). That replacement also lacks visual support.
* In military inscriptions, 望乘 (Wàng Chéng) is a personal name. [Li Zongkun’s study of 望乘](https://www1.ihp.sinica.edu.tw/storage/publishBookItem/%E7%AC%AC%E4%B8%80%E8%BC%AF_06%E6%9D%8E%E5%AE%97%E7%84%9C_%E6%91%98%E8%A6%81.pdf#page=1) supplies the historical comparison. On H3994 and H6488 the indexed 乘 lacks the enclosure of H22438. The comparison explains the error without identifying the boxed sign or establishing that a person is mentioned on H22438.

We withdrew “ride.” The example shows how a model can learn the end of a name and return a familiar modern verb. A [previous test](restoring-neighbors.md) had removed every example of the candidate from training, which made that test hard to interpret.

## Related fragments and independent evidence

The earlier experiments in [Notebook 48](../notebooks/48-grammar-check.ipynb) used a less complete inventory of related records. Five additional links reduce the number of groups used for separation from 9,388 to 9,383. They leave every transcription intact. A group is a precaution against shared evidence, never a count of independently excavated bones.

| Records kept together | Basis |
| --- | --- |
| H10377 and H4332 | [Fudan join X00029](https://www.fdgwz.org.cn/Web/Show/11105). A part of 余 (*yú*, I) crosses the join. |
| H3937 and H3938 | Shared catalogue entry 3151 |
| H23861 and H24661 | Possible association, entry 5791. The physical relationship remains uncertain. |
| H29816 and H30583 | Entry 6494 connects development and training material in the earlier setup. |
| H30374 and H31071 | Entry 6624. Two records can supply just one source of support. |

The last four links come from the [Ochiai catalogue](https://koukotsu.sakura.ne.jp/top.html). We used references for deduplication and visual checks. External readings did not become training labels. The inventory gained 352 distinct lines across 41 newly indexed and 207 previously indexed records. We retained 30 new drawing sheets and reused 11. Of 28 added records, 24 had at least two matching lines, with 111 line matches in all. The four failures remain outside the comparison. A line match does not verify a crop.

## The corrected comparison

Fifteen positions left the training pool. The primary test still masks the same one sign in each of 1,259 groups. The development split has 480 other groups. We selected scoring weights and alert thresholds there. Known controls were measured before opening the current case outputs. These are previously studied sources, so this is a corrected experiment on a familiar test panel. Use the rows here for current grammar results. The earlier scores are preserved as history.

| Controlled comparison | Smaller corpus | Expanded | Expanded with tags |
| --- | ---: | ---: | ---: |
| Training positions | 12,943 | 16,167 | 16,167 |
| Training groups | 3,046 | 3,101 | 3,101 |
| Correct first choice out of 1,259 | 318 | 348 | 351 |
| In the first five out of 1,259 | 599 | 605 | 608 |
| Rare signs out of 291 | 51 | 52 | 61 |
| At least seven visible neighbors out of 194 | 59 | 62 | 58 |
| Correct among the 40 selected for review | 38 | 35 | 37 |
| False alerts after removing the answer out of 1,259 | 6 | 6 | 9 |
| All positions on those groups out of 6,210 | 2,499 | 2,609 | 2,479 |

Each run used three neural models with 2,050 training steps per model. Each sees up to seven signs on either side. The model first predicts a replacement. A second score measures whether inserting it helps recover the neighbors. The expanded run can choose from 278 spellings. The 240 primary positions whose answers are missing stay in the denominator.

The added examples corrected 64 earlier misses and lost 34 hits. The paired 95% interval for the gain is +0.87 to +3.89 percentage points. Explicit tags, including day pairs, ancestor titles and negative markers computed from visible text, recovered 29 more and lost 26. That interval is −0.95 to +1.35 points. We used 32,000 paired resamples. Both comparisons include a fresh selection of scoring weights on development data.

The rare subset includes words from five to nineteen groups in the smaller corpus. Adding tags gained eleven and lost two. It also raised the false alert count from three to five on that subset when the answer was removed. Turning tags off after training produced 353 correct primary answers. Neither the multiple subgroup checks nor this intervention justify crediting the full improvement to the tags.

## Clues across several inscriptions

A separate comparison held out 48 entire spellings across four lists of twelve choices. Seven reference contexts per choice were available for comparison after training. One pooled result per word gave 36 of 48 correct, versus 34 with hand-coded context features. The first three included 45 of 48. Individual contexts were harder at 187 of 505 across 360 groups. Ten of eleven answers above the development cutoff were right. With the correct option removed, four of 48 still qualified. A confident comparison can therefore be wrong when the correct word is missing.

On H22698, the ritual choices favored 祭 (*jì*, sacrifice). The time and function words favored 翌 (*yì*, following day). Removing 日 (*rì*, day) from the visible text made little difference. Removing reference contexts containing 王賓 (*wáng bīn*, the royal participation formula) changed the latter result to 隹 (*wéi*). The open grammatical model preferred 協 (*xié*). None of these comparisons can assess the [earlier food-offering proposal 𩛥 (*zài*)](V5-Patch-16.md), which is absent from the choices. Scores from different lists cannot be compared.

## What remains unresolved

Of 1,966 positions studied, 167 passed the earlier screen. Among those, only H22438 and H7344 reached the tagged model’s alert cutoff. H7344 already has a recruitment interpretation in the literature. Neither qualifies as a new translation.

| Address | Check | Outcome |
| --- | --- | --- |
| H32673 | Hide either visible neighbor | 歲 (*suì*) stays first, but the [graphic conflict on H32645](grammar-check.md) remains. |
| H15918 | Change the training set and cues | 獲 (*huò*, capture), 逐 (*zhú*, pursue) and 射 (*shè*, shoot) exchange places. |
| H6734 and H1464 | Hide 王 (*wáng*, king) | 害 (*hài*, harm) loses first place on both. |
| H30190 | Check a known hunting passage | The tagged model guessed 擒 (*qín*, capture) for recorded 悔 (*huǐ*, regret). This is a secondary control on the same test objects. |

A separate test of grammatical roles recovered 20 of 47 withheld spellings. After 勿 or 弜, only 4 of 27 placements were correct, with the markers either visible or hidden. In four overlapping checks the model still suggested additions at 623/2,133, 554/2,075, 530/2,020 and 558/2,042 intact boundaries. We left the transcriptions unchanged.

The screening rule requires evidence from eight independent source groups across three constructions, credible agreement between drawings and rubbings, resistance to rival readings, and a check for prior translations. Names and locations are outside this search. No sign in this study met the rule.
