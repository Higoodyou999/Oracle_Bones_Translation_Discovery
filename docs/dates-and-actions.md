# Separating dates from actions

[Notebook 53](../notebooks/53-dates-and-actions.ipynb) · [Public counts](../results/V6-dates-and-actions.json) · [Recalculate](../tools/dates_and_actions.py)

A graph between a date and a command may be part of either one. An incorrect boundary can also make the following unknown sign look like a different kind of word. This study tested that ambiguity on known signs and checked how many apparently independent pictures could repeat the same evidence.

## A title next to a date

In the Huayuanzhuang East records, the position immediately after 庚 (*gēng*) on HD34 looks like the end of a day name to the grammar model. The command on HD454 follows a complete date and a divination marker. It makes a useful comparison for reading 子 (*zǐ*, prince) as the start of the next clause on HD34. The archive label remains visible in the local reader. [Schwartz's edition, HD34](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=121) and [HD454](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=373) document the earlier readings.

A single use can resist even that division. The notes to [HD108](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=54) discuss whether 子 can end a day name and also stand for the subject. We keep both analyses open. None of these cases supplies a discovery. The [sixty-day cycle](https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm) constrains dates but cannot tell us by itself where a date ends.

## Test design

We removed the five spellings 來, 至, 子, 卯 and 巳 from training answers and visible inputs. Every target was hidden. The ordinary input contained up to seven positions on each side. In a second input we covered the preceding position in the day-branch task and the next two positions in the time-expression task. We applied each mask to both classes. A first implementation also hid some boundary markers. This report uses the rerun preserving those markers, with 14 affected inputs corrected across the two evaluation sets.

Five variants and three starting seeds gave 15 GPU fits on 11,017 positions in 2,903 linked groups. Fitting labels came from recurring patterns. We chose among the three text models by average balanced accuracy on both versions of 44 development examples. The other two models could see lengths, or lengths with gaps. Test cases came from different source groups and previously selected clear readings. We had inspected examples in these pools earlier. This is an internal comparison in the [OBIMD](https://doi.org/10.1038/s41597-026-06967-0) corpus. The counts do not estimate performance on every inscription or on a truly unknown word.

| Method | Local clue visible, out of 315 | Local clue hidden, out of 315 |
| --- | ---: | ---: |
| Date rule | 303 | 105 |
| Length alone | 255 | 255 |
| Length and gaps | 249 | 246 |
| Surrounding signs | 285 | 279 |
| Signs and position features | 284 | 277 |
| Signs, features and neighboring passages, selected on development | 279 | 268 |

The 136 primary and 179 transfer positions covered 302 linked groups. The selected system missed 45 of 211 time uses and incorrectly assigned a time reading to 2 of 104 others after cue removal. It caught 152 of 172 day branches and only 14 of 39 time modifiers. The simpler text model finished ahead on these two panels combined. Keeping the development choice makes that reversal visible.

## A harder comparison at equal lengths

Before training we paired occurrences of the same spelling with opposite readings, matching the visible length on both sides. Each of the 44 source groups appears once in this subset of the 315 positions. Ten pairs used 子, ten used 卯 (*mǎo*) and two used 來 (*lái*). None qualified for 至 (*zhì*).

The selected system put the calendar case first in 21 of 22 pairs with the clue hidden. **Only 13 pairs had both roles correct.** For one 來 pair, the time scores were 0.096 and 0.051. The model preferred the correct order while calling both examples non-temporal. The length control tied on all 22 pairs. These scores compare roles, with no calibration for the meaning of an unknown graph.

## Evidence from images

- A search across 19,900 image references found 18,924 distinct file digests. A second pass aligned 440 pairs by geometry and surface detail. Treating these as potential dependencies reduced the group count from 16,990 to 16,615. Partial overlaps stay visible. The grouping protects evaluation and does not establish a physical join.
- Of 698 recently screened views, at most 660 groups can add independent evidence after grouping and existing-source checks. The estimate can fall as more links are found. For 96 additional page addresses, the archive already contained 81. We retained the other 15.
- With the original pixels at known positions, an image search ranked 266 of 509 signs correctly. Only 14 met the strict review threshold, all correct. Deliberately mismatched views passed in 0 of 509 tests. The small high-score sample is insufficient to guarantee accuracy on broken edges.
- Of 21,605 blank labels, 3,668 had usable marks on both views under the visibility checks. Screening out dependent examples left 2,034 boxes. Eleven passed the review threshold. Five had an earlier parallel, five remain on hold and H15795 was a broken edge. No archive label changed.

## Decision

The reader separates the 13 editorial examples, 11 blank labels and 22 matched pairs. The external comparisons serve as reading checks after testing. They stay outside training. Future tests need to distinguish subjects, commands and day names without relying on the nearest character. No modern Chinese translation entered the accepted list.
