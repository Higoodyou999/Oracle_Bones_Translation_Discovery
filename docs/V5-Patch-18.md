# V5 Patch 18 · More complete paths on whole rubbings

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-18.json)

**The new model recovered 405 correct links and lost 81.** It also introduced 18 more links across passage boundaries. We kept the earlier order as the default. In the local reader, choose **Ranked translations → Compare rubbings** to switch between the original image, earlier order, trial, catalogue and two orders side by side.

On H30203 the trial recovered the complete seven-sign path of the second passage. It got four labels right. For example, it read 日 (*rì*, day) as 其 (*qí*). On the much denser HD288 it increased correct links from 54 to 95 and crossings from two to three. These examples explain why the reader displays separate checks for boxes, labels, order and the interpretation.

## How the test was run

We trained a pair of centre detectors from the same initialization on an NVIDIA GPU. One learned an extra task from the corresponding drawings during training. We combined their rubbing predictions across views, scored proposals locally and evaluated a fusion with the older detections. **Prediction used the rubbing alone.** The drawing in the interface is a comparison aid.

For reading order, the models see estimated characters and their spatial relationships. We tested passage count, start and end positions, repeated patterns on the same page and local formula probabilities. The text statistics used 7,419 fitting texts. Grouped training predictions supplied examples for later decisions. We selected the detector combination, order policy, comparison methods and screening rules before evaluating held cases. There were 992 calibration images. No configuration met all the promotion conditions. The chosen trial went from 4,766 to 5,104 correct links in calibration, with 160 to 167 splits and 76 crossings in both systems.

We then tested all 994 held archive images from 990 related groups. Earlier project releases have already examined this benchmark. The changes below apply to these images. We used 20,000 paired resamples of groups for the middle 95% intervals. This measures sampling variability on the archive and leaves uncertainty about new collections.

## What the detector found

| Measure | Earlier | Trial | Change |
|---|---:|---:|---:|
| Matched sign boxes out of 9,370 | 7,756 | 8,021 | +265 |
| Overlap at least 0.75 | 4,194 | 4,397 | +203 |
| Faint signs out of 2,394 | 1,952 | 1,989 | +37 |
| Small signs out of 1,375 | 905 | 987 | +82 |
| Proposals with no unique match | 1,438 | 1,091 | −347 |
| Pages with all boxes and no extras | 285 | 342 | +57 |
| Precision | 84.36% | 88.03% | +3.67 points |
| Recall | 82.77% | 85.60% | +2.83 points |
| Detection F1 | 83.56% | 86.80% | +3.24 points |

Each reference can match a single proposed box. We use intersection over union of at least 0.50 with greedy one-to-one assignment. The trial recovered 387 signs and lost 122. The faint subset uses the training contrast cutoff and recovered 75 while losing 38. A small sign measures less than 16 pixels on its short side after scaling the longer image dimension to 768. The change in detection F1 had an interval of +2.73 to +3.75 percentage points. The faint count interval was +19 to +56.

Of the unmatched proposals, 290 had less than 0.10 overlap with any reference, 794 had partial overlap and seven competed for an already matched box. Previously these counts were 322, 1,103 and 13. A box can cover damage, an unmarked character or a misplaced part of a sign. There is no label identifying every crack.

### Did training with drawings help?

On their own, the detector trained with drawings found 8,008 signs and the one trained only on rubbings found 7,944. The former produced 137 more unmatched boxes. The difference in F1 was −0.25 percentage points, with an interval from −0.58 to +0.08. Both recovered fewer faint signs than the earlier detector when run alone. The combined pipeline recovered more. We cannot credit this gain solely to drawings.

## Reading order and passage boundaries

| Measure | Earlier | Trial | Change |
|---|---:|---:|---:|
| Correct directed links out of 7,045 | 4,753 | 5,077 | +324 |
| Proposed directed links | 6,444 | 6,628 | +184 |
| Link F1 | 70.47% | 74.26% | +3.79 points |
| Correct links touching a faint sign | 1,643 | 1,728 | +85 |
| Exact paths out of 1,569 | 601 | 655 | +54 |
| Correct links on 412 multi-passage images, out of 4,428 | 2,859 | 3,086 | +227 |
| Unnecessary splits | 224 | 235 | +11 |
| Links across different passages | 92 | 110 | +18 |
| Multi-passage images with a crossing | 70 | 82 | +12 |

Seven images contributed to detection alone. The 987 images with measurable links contain 1,569 reference sequences. The trial recovered 92 complete paths and lost 38. It gained 116 correct links involving a faint sign and lost 31. The interval for link F1 was +2.78 to +4.91 percentage points. The intervals for extra splits and crossings were −12 to +35 and +6 to +30 respectively.

Among reference neighbours placed in predicted paths, the split rate changed from 224/5,227 (4.29%) to 235/5,550 (4.23%). The crossing rate on multi-passage images rose from 92/3,201 (2.87%) to 110/3,421 (3.22%) of links between matched positions with known membership. We counted both regressions in the decision to keep the trial optional. Replacing one order decision with a language model added four correct links and prevented five crossings in a separate comparison. Its link F1 interval included zero. The evidence does not isolate a reliable language effect.

## Did we also recognize the signs?

We ran a separate diagnostic after the order test with the same frozen 500-label recognizer on each set of boxes. A miss counts against the recognizer when that reference label was in scope. Of 9,370 annotated positions, 9,000 had transcriptions and 8,764 were covered by the vocabulary. First choices were right on 6,109 and 6,324 respectively. Among the 2,255 covered faint signs the count rose from 1,607 to 1,638.

Only 1,161 passages contained exclusively covered labels. A complete path and all correct labels coincided on **291 earlier passages and 308 in the trial**. The new visual ranking puts those 308 first, then the other complete paths and the remaining partial ones. Each result links to the image and the proposed reading. This test cannot identify the word behind an undeciphered sign.

## Check on a second collection

We screened 411 AYNU detection images. We excluded one format-check page and 95 pages with known identifiers or joins, leaving 315 images from 267 groups. No AYNU images were used to fit or tune these detectors. Undetected aliases between editions remain possible. There is no comparable earlier path output here.

One supplied rectangle had zero height. The input check halted before scoring. We left the original untouched, excluded the unusable rectangle, and also repeated the test without that whole page. The fixed two-detector procedure found 1,812 of 2,258 valid references with 559 unmatched boxes, F1 78.29%. Dropping that page gave 78.31% on 314 images. The simpler direct combination performed better here at 80.15%, with 1,777 matches and 399 unmatched proposals. We kept the planned comparison and did not retune on the second collection.

## What changed in the archive

All 17,150 translation scores, grades on 196 reviewed positions, the existing interpretations and 19 paused place groups are preserved. A new comparison view covers 994 rubbings with 1,569 ranked paths and sign-level checks. Each ranking export includes separate trial fields. The two active unknowns remain open. No new character reading was established.

The public record contains aggregate counts. Research images, transcriptions, fitted weights and per-position results stay in the local archive.

[← V5 Patch 17](V5-Patch-17.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 19 →](V5-Patch-19.md)
