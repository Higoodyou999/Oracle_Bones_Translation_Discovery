[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 17](../notebooks/17-rubbing-components.ipynb) · [Measurements](../results/V5-Patch-74.json)

# Reading a detached stroke on two bones

**V5.11.6** · A short curved stroke appears beside a forked figure on H32508 and H32113. Both rubbings support the separate stroke. Both inscriptions place it in **佑 □ 歲 于** (*yòu … suì yú*). The corresponding modern character remains open.

The two cases expose a particular trap. The sentence model tends to choose one of the neighbors. A short list of pictures tends to return 八 (*bā*, eight) when the right answer is missing. These mistakes can repeat across bones.

| Plate | Location in the reader | First choice from the whole rubbing | First choice from surrounding words | Nearest of nine reference labels |
| --- | --- | --- | --- | --- |
| H32508 | Passage 3, sign 5 | 父 (*fù*) | 佑 (*yòu*) | 八 (*bā*), 0.765 |
| H32113 | Passage 8, sign 6 | 八 (*bā*) | 歲 (*suì*) | 八 (*bā*), 0.679 |

The last column measures resemblance on a model scale. Its minimum score for a comparison was 0.970. The catalogue stores sentences 9 and 8 in that order on H32113, so the eighth item in the reader is catalogue sentence 9. The offering on H32113 concerns Father Ding. H32508 is incomplete at the end of the passage. Mandarin pinyin is a modern reading aid.

## The same formula across bones

The archive assigns 133 positions in the retest to this graphic group. Of these, 47 occur in longer passages on 33 source families. The exact sequence narrows the comparison further.

| Evidence required | Positions | Independent source families |
| --- | ---: | ---: |
| Same three neighbors in catalogue order | 13 | 8 |
| Longer texts with multiple passages | 11 | 6 |
| Corresponding detection on the rubbing | 10 | 5 |
| Drawing location and overlap checks | 3 | 2 |
| Additional support for the separate part | 2 | 2 |

The two strongest examples were selected during the study. They illustrate the result and cannot serve as a fresh replication. Other impressions, tracings and repeated lines on a bone stay in its source family.

With the target hidden, the language model returned 歲 (*suì*) seven times, 佑 (*yòu*) five times and 伐 (*fá*) once. A repeated word is possible. Here twelve answers reproduce an adjacent word. Treating those answers as independent votes would exaggerate the case. An [earlier check on H32397](V5-Patch-63.md) found the same risk in a related formula. [Earlier readings involving 升 and 勺](V5-Patch-50.md) remain competing proposals.

## Finding the missing part

The first step kept the whole-rubbing detector and the set of eligible signs fixed. Training used 47,008 known positions on 6,594 plates from 6,441 source families. Of these, 45,281 carried one of the 489 target words. The model learned from real detector windows, intentionally shortened boxes and the location of strokes on the corresponding training drawings. It also saw background regions. The automatic comparison uses the rubbing alone.

| Known material | Plates | Eligible signs | Initial reader | Updated reader | Gained | Lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| H, primary | 871 | 8,543 | 4,429 | 4,583 | 262 | 108 |
| HD | 127 | 6,508 | 3,176 | 3,224 | 238 | 190 |
| H, additional | 1,221 | 11,060 | 5,652 | 5,828 | 308 | 132 |
| **Total** | **2,219** | **26,111** | **13,257** | **13,635** | **808** | **430** |

The detector found matching boxes for 15,730 eligible signs. The other 10,381 count as errors. First-choice accuracy increased from **50.77% to 52.22%**. Resampling 1,943 contributing source families together gave a 95% interval of **+1.17 to +1.72 percentage points** over 5,000 draws. Five more test families contributed no eligible sign. The intermediate wider reader already scored 13,627. The last adjustment added eight net correct answers.

All three panels remained outside fitting. The HD plates and several diagnostic comparisons had appeared in earlier research. The measurements describe performance on this archive. Earlier results informed the follow-up experiments.

**Unfamiliar shapes remain a weakness.** For 178 examples whose graphic form was absent from the fit set, 93 had matching boxes. Correct first choices fell from 33 to 26. With a supplied drawing the joint reader got 35. None of these figures estimates the chance of deciphering a new sign.

## A drawing can point to an edge

A box counted as clipped if it contained less than 88% of the dark pixels inside the recorded drawing extent. An exact 88% boundary case was excluded. The test counts ink on the drawing as a geometric reference. It cannot establish which lines survive on the original bone.

- Of **1,155** real clipped signs, the initial reader got **798** correct and the automatic update got **828**.
- Supplying the drawing to guide a fresh crop reached **866**. Relative to the initial reader this recovered 112 and lost 44. Of 417 boxes reaching 95% ink coverage, 376 also avoided covering a fifth or more of another sign.
- In nine previously selected errors the reader had mistaken 牡 (*mǔ*, male livestock) or 牝 (*pìn*, female livestock) for 牛 (*niú*, cattle). Automatic recognition still missed all nine. The guided crop recovered six. Three of those also passed the stricter location checks. The nine examples cover six source families.

The matching rule tried 15 windows. Two had to agree on position. A second model hid the center of both images and checked their surroundings. Of 15,730 genuine pairs, 3,059 passed and 2,917 remained after the overlap check. The combined rule accepted zero of 15,730 different-word lookalikes, zero of 15,678 neighbors and zero of 15,594 same-word examples from another source. The surroundings model by itself accepted 24 of 6,823 same-plate repeat swaps. The price of this selectivity is substantial loss of coverage.

## Testing a stroke at the right location

A correctly positioned drawing can still contain a doubtful detail. A separate small network learned local ink support from grayscale rubbing patches. It received no word, drawing or coordinate channel. The catalogue supplied the center and scale of each comparison.

We moved a copy of the tested fragment in each direction along its boundary. Each control retained the same amount of ink. A common translation of at most five pixels on a 96-pixel tile was estimated from the rest of the drawing, with the fragment hidden. The test compared all three positions on the same rubbing. The source images were unchanged.

| Test | Comparisons | Average training drawing | Fixed position | After alignment | Wrong rubbing accepted |
| --- | ---: | ---: | ---: | ---: | ---: |
| Part outside a real detector box | 934 | 571 | 661 | 767 | 129 |
| Smaller part across a clear gap | 2,025 | 1,486 | 1,634 | 1,721 | 95 |

The first three score columns count correct choices with no abstention. Only cases with two valid alternatives entered the test. The last column uses a separate check at the decision cutoff. The drawing stays fixed while a visually similar rubbing from another family replaces the original.

For clipped parts, alignment corrected 130 choices and lost 24. The decision rule accepted 129 wrong rubbings out of 934, above the 5% ceiling. **This test contributes no support flags.**

For parts across a clear gap, the selected rule required at least 0.60 for the remaining sign, 0.60 for the best placement and a 0.30 lead. It chose 413 correct locations, chose no displaced controls and deferred 1,612 cases. Yet 95 of 2,025 substituted rubbings also passed. These tests measure different errors. A selected location alone cannot authenticate a reading.

## Reading without a drawing

An additional verifier learned from 44,904 images of known signs across 6,440 fitting families. Twelve candidate and comparison words were excluded from both verifier fits. All 723 test families were separate from the fitting set and the families containing the 1,714 unassigned positions. In each trial, the model had to choose the labelled repeat over a visually similar different word. Drawings helped select hard comparisons. The dedicated rubbing verifier takes a single image medium as input.

| Input | Same plate, 1,024 trials | Different families, 5,552 trials |
| --- | ---: | ---: |
| Paired model with drawing hidden | 553 | 2,888 |
| Dedicated rubbing model | 954 | 4,937 |
| Drawing alone in paired model | 995 | 5,121 |
| Both views | 998 | 5,115 |

Choosing between two alternatives is easier than deciding that neither fits. On the same plate, the dedicated model rejected 33 true repeats at the proposed difference cutoff. The allowed rate was 2%. We kept its scores for comparison only.

## Why eight keeps appearing

The restricted comparison used 12 source families apiece for nine labels excluded during fitting. For each reference, we retained the lower of its drawing and rubbing scores. A candidate received the average of its three highest scores from different families. The right answer was present in 251 known cases. It came first in 220.

For **7,586** other known cases the correct word was absent. With no rejection rule, 八 came first **3,041** times. With a minimum score of 0.970 and a 0.020 lead, 21 of 23 answers were correct. Both errors came from outside the list. Precision fell below the required 95%. The short list lacked adequate references for 介 (*jiè*), 勺 (*sháo*) and 礿 (*yuè*). It cannot settle those alternatives.

## Consequences for the archive

Of 1,714 unassigned positions, 1,091 had matching detections and 469 passed the location and overlap checks. In the separate-part study, 67 positions in 66 passages had evidence at the recorded location. Only three also passed the long-passage and detector-location requirements. Two were the recurring shape discussed above. The third, on H3207, belongs to a different group.

The stricter word check required agreement between the recropped rubbing, the paired images after the search, the paired images at the supplied catalogue box and the masked sentence. Four positions returned the same character by those four methods. After checking position and overlap, two remained, on H35459 and H31979. Each had **one** qualifying source family. The former has a catalogue parallel. The latter may name a person. Neither establishes a new ordinary word.

The local reader now offers recognition ranks for 703 complete known passages. 102 improved, 64 regressed and 537 held steady. The number with every sign correct rose from 76 to 81, while the HD subset fell from six to three. The existing 17,150 translation rankings retain their editorial scores. **No unknown character or translation was automatically replaced.**

[Notebook 17](../notebooks/17-rubbing-components.ipynb) reconstructs these comparisons from [aggregate counts](../results/V5-Patch-74.json), including anonymous frequency bins for the family-level analysis. The full scans, training data and model weights remain in the local archive under the [source restrictions](sources.md).
