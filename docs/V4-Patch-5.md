# V4 Patch 5 · A missing label can hide a known sign

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V4-Patch-5.json) · [Archive IDs](releases.md)

Four positions on HD170.1 had no local sign label. Using the drawings, rubbings and nearby words, the model proposed 癸 (*guǐ*) at the start and 入 (*rù*) at the end. After scoring, we checked [Schwartz, HYZ 170.1, PDF p. 202](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=202). Both match the edition. The two middle words come from the edition alone.

| Position in line | Reading | Evidence |
|---|---|---|
| 1 | 癸 *guǐ* · tenth heavenly stem | Masked model and edition |
| 3 | 宜 *yí* · prepare a food offering | Edition only |
| 4 | 鹿 *lù* · deer | Edition only |
| 6 | 入 *rù* · Rù, a place here | Masked model and edition |

A working paraphrase is **On Guǐchǒu day at Rù, prepare a deer offering.** The final sign follows 在 (*zài*, at), which is consistent with a place name. Pinyin indicates modern Mandarin. The edition already existed and the project had studied this object, so the comparison supplies a reading for a catalogue gap. It does not establish a new decipherment.

## When the model should abstain

The local RTX 5070 Ti trained three paired-image convolutional classifiers and recurrent context models on 18,992 known positions across 247 sign classes. The archive reading for each training class also occurs in the HUST-OBC deciphered vocabulary. This cross-check concerns the class name. It does not independently authenticate each local occurrence. The model sees the two images and up to six positions on each side with the target hidden. No target IDs, filenames, dictionary glosses or proposed translations enter its features.

Objects stay together. All 1,642 reader review objects and additional source-check objects were excluded from fitting and calibration. Exact duplicate training drawings were removed from the control splits. The recognition threshold was set on 2,305 calibration examples before testing. Entire withheld character types differ between calibration and test.

| Masked controls | Result |
|---|---:|
| In-vocabulary positions on test bones | 2,647 |
| Correct first choices before abstention | 2,297 |
| Positions from withheld character types | 418 |
| Suggestions retained across both groups | 1,240 of 3,065 |
| Correct retained suggestions | 1,230 of 1,240 |
| False matches on withheld types | 6 of 418 |

This is 99.2% precision at 40.5% coverage on a constructed test. The real review queue contains rare forms, damage and segmentation problems. Its accuracy is unknown.

## Can a picture establish decipherment status?

[HUST-OBC](https://www.nature.com/articles/s41597-024-03807-x) explicitly separates signs with and without a reading in its sources. The [OBIMD catalogue](https://huggingface.co/datasets/KLOBIP/OBIMD) also contains missing labels and nonstandard transcription codes. A catalogue gap alone supplies no scholarly status.

A second GPU classifier learned the HUST-OBC distinction from 3,326 examples, used 449 for model selection and faced 923 held-out images. The two source series both supplied examples of each status. Each series contributed at most one sample per category. The split grouped named readings and source-specific unresolved IDs and excluded duplicate normalized pixels. An unresolved ID in a different series may still be the same underlying sign.

| Source label | Predicted without reading | Predicted with reading |
|---|---:|---:|
| Without a reading | 287 | 171 |
| With a reading | 172 | 293 |

Balanced accuracy reached **62.8%**. The model flagged 54 of 69 local gaps with published animal-study readings as having a reading. That transfer probe contains only positive cases. The reader therefore requires source evidence before giving any sign a scholarly status. A match with a known word remains a review suggestion.

## What changed in the reader

| Review status | Positions |
|---|---:|
| Published reading on file | 72 |
| Conflicting published interpretations | 1 |
| Possible familiar sign, needs line evidence | 66 |
| Check location or grouping first | 27 |
| Related shape only | 10 |
| No verified reading on file | 2,273 |
| Explicitly linked to a source marking it undeciphered | 0 |
| **Total** | **2,449** |

The 72 positions comprise 68 prior line readings in the review queue and four HD170 additions. One earlier animal comparison falls outside the queue. Zero explicit links means there is no verified correspondence to an undeciphered entry in this review set. The wider source collection contains many signs without readings.

The expanded animal comparison trained on 69 line-labelled positions from 38 objects with each test object excluded in turn. It matched all 19 pig and 50 sheep-family labels on this restricted panel. Familiar shapes and repeated offering formulas make this a narrow test. It predicts pig for HD267.10 and sheep-family forms for HD267.4–6. The family test does not identify sex. [Wang Tao](https://eprints.soas.ac.uk/4265/1/ShangRitualAnimals_Wang.pdf#page=8) and [Schwartz](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=274) still disagree on the animal.

## Unfamiliar rubbings

The optional contrast pass and surface-mark filter preserve the original image. Short reversal trials lost more known pairs than they recovered in development, so that rule was disabled. The filter flags possible surface marks separately from the main paths. A location without a matching annotation is not necessarily damage.

| Split | Previous default, V4 Patch 3 | V4 Patch 5 trial |
|---|---:|---:|
| 265 development plates | 745 / 1,259 | 749 / 1,259 |
| 40 held-out plates | 96 / 194 | 96 / 194 |

The trial recovered four adjacent pairs and lost none on development plates. It set aside three unmatched marks without removing a matched sign. No held-out plate changed. These 40 plates were excluded from training and selection for this patch, but have been evaluated previously. The metric covers only unambiguous neighboring signs. The previous default remains active.

Both ranking tables include the new evidence. HD170.1 has a revised paraphrase. Rankings and verification levels retain their previous values because publication status earns no model points. The experimental order pass concerns outside scans, separate from the archive scoring set.

[Full patch guide](patch-guide.md) · [All results](../results/README.md)
