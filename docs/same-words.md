# Identical wording, different signs

[Notebook 36](../notebooks/36-same-words.ipynb) · [Aggregate counts](../results/V6-same-words.json) · [Checks](../tools/same_words.py) · [Patch notes](../CHANGELOG.md)

Three inscriptions have the same words around a hidden sign. H16852 has **旬** (*xún*, ten days). H32772 has **畫** (*huà*, the recorded graph). The gap on H32865 tempts the model to repeat 旬. On H32772 it did exactly that and was wrong.

| Plate | Role | Rank of 旬 by drawing | Rank by rubbing | Decision |
| --- | --- | ---: | ---: | --- |
| H16852 | Training example of 旬 | — | — | Supplies the recurring formula |
| H32772 | Known check with 畫 | 63 | 82 | Reject 旬 |
| H32865 | Unmapped sign | 73 | 25 | Leave blank |

The strict image checks catch both weak matches. The word that fits a sentence can still be the wrong sign. A recorded graph can also have several possible senses. We keep those two problems separate.

## Keeping the words around the gap

One box can carry a whole label, such as 父丁 (*Fù Dīng*, Father Ding). The earlier text input replaced every such label with a gap. We retained each label in full, still hid the entire target and kept one position per physical box. This restored a readable neighbor on H32645. Together H32645 and H32673 suggest 歲 (*suì*) by wording. The images do not secure that reading.

The text models used 23,326 training positions from 4,049 linked groups. Separate calibration and test groups contained 3,655 and 12,188 positions. Three networks per input scheme predicted the exact archived label. The group assignments keep related source views together.

| Text check | Positions | Earlier input | Full labels | Gained | Lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| All | 12,188 | 4,634 | 4,673 | 529 | 490 |
| Multi-character label within eight boxes on either side | 1,419 | 584 | 623 | 117 | 78 |
| Both neighbors become readable | 213 | 68 | 90 | 32 | 10 |
| Nearby label, unseen normalized formula and no repeated answer in the line | 1,252 | 514 | 548 | 105 | 71 |
| Rare labels | 841 | 63 | 64 | 11 | 10 |

For the 1,419 affected positions, the estimated gain was 2.75 percentage points. A paired bootstrap over linked groups gave a 95% interval of 0.62 to 4.85 points. The interval across all positions includes zero. The rare-label comparison alone changed by one correct answer. These results support retaining the text, with limited evidence for a broad improvement.

## Comparing the same candidates

The joint test used the 12,087 positions with usable images. It kept 76 rows without a correct reference in the denominator. Its bank contained 6,846 paired examples from 3,249 source groups, covering 805 of 806 training labels. We allowed at most one reference per label per linked group and at most 25 per label. Only 327 labels had six reference groups.

The image encoders and text models stayed fixed. Three scorers learned from the calibration subset of 1,651 positions in 243 groups, with 1,637 correct choices available for optimization. Each scorer received image similarities for both views, agreement on the same reference, image proportions, reference counts and text scores. A separate 1,972 positions in 300 groups set the acceptance cutoff. Test sources stayed outside fitting and calibration. H32772 motivated this comparison. This is a reused project benchmark. Removing that example leaves 11,042 correct out of 12,086.

| Exact first choices | Positions | Text | Drawing | Rubbing | Paired images | Combined | Correct among accepted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All | 12,087 | 4,644 | 10,224 | 7,589 | 10,136 | **11,042** | 3,998 / 4,009 |
| A training line has identical visible wording and a different answer | 475 | 134 | 393 | 320 | 395 | **434** | 193 / 193 |
| All exact training matches disagree with the answer | 233 | 18 | 186 | 153 | 187 | **203** | 80 / 80 |
| One to fifteen text examples | 837 | 64 | 532 | 338 | 511 | **560** | 29 / 29 |
| Family absent from image encoder training | 6,344 | 2,634 | 5,263 | 3,599 | 5,165 | **5,764** | 1,990 / 1,996 |

Rows overlap. An unfamiliar family can still have reference examples. Drawing alone beat the pooled images in the overall test. The joint model recovered 818 more than the drawing and 906 more than the paired baseline. It fixed 1,044 paired errors and introduced 138. A paired 4,000-draw bootstrap over linked groups puts the improvement over paired images between 6.93 and 8.05 percentage points at 95%, conditional on these models.

### Withholding an answer

All three scorers must agree. The candidate must rank in the top five for drawing and rubbing separately. Each of six other source groups must pass the weaker-view similarity floor. Both the combined score and its lead over the runner-up must clear the calibrated threshold. A margin warning on the target or any of the six sources places the case on hold.

During calibration we counted each position once if it gave an accepted error either with the answer present or with its whole family hidden. The ceiling was 0.5% on calibration data. The test had 73 such positions out of 12,087. When the correct family was removed from the candidate list, 71 false answers still passed. Even among the 475 repeated contexts with a competing answer, five passed this challenge incorrectly. This measures a failure mode of candidate selection. It cannot estimate the chances that an undeciphered sign has been translated.

## One damaged reference changes two answers

H23208 supplied a damaged example labeled 暮 (*mù*, dusk). Despite an earlier caution, it was present in the training set and the reference bank. Removing just this reference changed **none of 12,087** known first choices. It changed two of 1,906 unresolved ones, both from the H32742 group. H30940 lost its match to 暮. H32673 switched from 暮 to 禱 (*dǎo*, pray).

| Retrospective run | Reference pictures | Changed first choices on known signs | Exact | Correct among accepted | Wrong passes with answer hidden |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 6,846 | — | 11,042 | 3,998 / 4,009 | 71 |
| Remove the H23208 reference | 6,845 | 0 | 11,042 | 3,998 / 4,009 | 71 |
| Also remove it from image training and refit | 6,845 | 439 | 11,040 | 4,128 / 4,140 | 78 |
| Refit without all flagged training images and references | 6,566 | 554 | 11,002 | 4,422 / 4,439 | 78 |

The broad check removed 314 training images and 280 references. Five image training labels were left with one example. The text models stayed fixed. Requiring one passing answer across all four runs left 3,647 correct and ten wrong. With the correct family hidden, 58 wrong answers were still stable. These runs reuse the same material.

### Nine related images

A separate search hid catalogue labels and asked each mark to retrieve five others. On 522 known controls from 467 source groups, only 388 positions across 11 families had five available neighbors. The learned search found all five for 369, compared with 352 for an average of image similarities. Its strict subset kept 284 with 282 correct. A later margin check withheld 59 of those, all correct. That cost matters when choosing how to handle a damaged edge.

The H32742 drawings retrieved members of the same group in 45 of 45 slots. The rubbings did so in 28. H30333 retrieved none by rubbing and H30940 retrieved five. All these searches use the same nine objects. They only show a recurring shape. Only H32645 and H32673 met both current image and context requirements.

## Review decisions

The restored text and stricter source review moved the two-sided comparison set from 377 to 406 out of 1,914 positions. It added 31 and withheld two. Of 1,906 with usable pixels, 919 kept the same first answer across all four runs. Within the 406, 203 were stable, 34 agreed with the text in every run, and three also agreed with the pooled images every time.

| Plate | Proposed graphic comparison | Remaining problem |
| --- | --- | --- |
| H13132 | 啟 (*qǐ*, open) | Only one other catalogue group, on H35361, where the sign occurs between counts of people. Both contexts need testing. |
| H14049 | 隹 (*zhuī*) | The [earlier comparison](V5-Patch-55.md) proposed the particle 唯 (*wéi*). Repeating the graph match does not establish its use. |
| H32057 | 佑 (*yòu*) | This repeats the preceding graph. A [published transcription on joined material](reading-review.md) has 升歲 (*shēng suì*). |

All three scored below the cutoff. H14874 and H31969 did pass the model checks as 禱, but both failed earlier [source checks](source-coverage.md). Five of their six reference pictures were shared. Together they used seven distinct pictures.

H22698 ranked 祭 (*jì*, offer a sacrifice) first in all four runs. There was no reference for [the earlier proposal 𩛥](V5-Patch-16.md) (*zài*, present food), so this comparison could not distinguish those readings. H4493 has a restored month label and still needs a calendar check.

**No new translation was confirmed.** The public files provide checked aggregates and a reproducible analysis of the counts. We retain source images, per-position training data and fitted weights locally.
