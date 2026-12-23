[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-60.json)

# V5.10.1 · Longer passages and hidden words

**On the primary test of ordinary words, longer context recovered 398 of 458 signs. Short context recovered 399.** Across all signs in the 372 held-out passages from multi-passage objects, the longer window gained 14 correct answers and lost six. The net gain was 0.29 percentage points. Resampling whole bone families gave a 95% interval from −0.04 to +0.64 points.

## Training and evaluation

We kept related views of a bone together and separated training, tuning, evaluation and unresolved examples. We masked the target and its repetitions. Training used 268 passages from 119 multi-passage objects, 47 single passages, 1,571 background passages and 164 supplementary OCR spans. The full model used 15,993 masked targets and 33,649 images, including 121 alternate views, across 529 labels.

| Known sign test | Positions | Images alone | Images and short context | Images and longer context |
| --- | --- | --- | --- | --- |
| All held-out positions | 6,835 | 6,237 | 6,346 | 6,357 |
| Multi-passage objects | 2,721 | 2,468 | 2,501 | 2,509 |
| Ordinary words on those objects | 458 | 393 | 399 | 398 |
| Unseen written forms of known words | 42 | 17 | 18 | 20 |

The columns count correct first choices. Rows overlap. Each test hides a known sign, so the scores measure character recovery and cannot establish the quality of a whole translation.

## Withholding whole words

In a separate test we withheld 17 words, all training families containing them and the supplementary OCR material. The model could consult labelled examples at retrieval time. Fourteen withheld words appeared in 202 test positions across 131 families. Shape retrieval recovered 145. Adding context recovered 163, with 27 gains and nine losses.

The strict rule accepted nine of those 202 answers, all correct. On the full known test it accepted 223 of 6,835, all correct. Removing the correct reference label exposed one false acceptance in that full test.

## Reading order and external rubbings

Geometry alone recovered 5,007 of 6,274 next-sign links. Separately, we attempted to locate 3,087 known positions on 60 external rubbings. The alignment checks retained 679 positions on 59 rubbings. Where a label identified a unique location, 215 of 223 placements were correct.

On the retained positions, adding context raised first-choice matches from 394 to 445. Even the strongest three-way agreement test matched only 17 of 36 archive labels. In all 19 disagreements the models chose 貞 (*zhēn*) where the source recorded 鼎 (*dǐng*). We kept the labels separate.

## Search and rankings

Of 860 unresolved positions, 318 qualified for review. For an exact reading we required legible paired views, five independent families and two repeated contexts outside date formulas. None passed. The subsequent catalogue check found 13 published readings, two possible matches and three related forms. The 300 positions with no verified reading still require investigation. A gap in the catalogue alone cannot establish that a sign is undeciphered.

The reader ranks 17,150 passages. We deducted six points each from H5479, H12222, H14083 and H14570 because detached notes make their passage boundaries uncertain. The underlying transcriptions and reading order stayed intact. A separate ranking of the 372 test passages records the fraction of hidden signs recovered.
