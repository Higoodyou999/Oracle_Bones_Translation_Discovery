# V5 Patch 22 · A ten-day safety question and a test of competing sign readings

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-22.json)

**The recurring sign most likely refers to trouble or misfortune in a ten-day question.** We can offer an English interpretation in 73 passages. The modern spelling and sound remain open. The wording is already studied in the literature, so this is progress in restoring the local archive. It does not establish a new decipherment.

In the local reader, open **Ranked translations → The repeated sign**. The first example, H35589, suggests “Fifth month. On Guǐhài, the king divined whether the next ten days would pass without trouble. He judged the omen favorable.” The following Jiǎzǐ entry mentions Dà Jiǎ in a ritual sequence. The king’s judgment does not show what actually happened.

## How the interpretation was tested

One composite sign recurs 112 times across 55 catalogue records, grouped into 50 related sets. We excluded every group from the new language and whole-sign training. Two passages with possible place readings remain on hold. There are 110 eligible examples on 49 groups. Of these, 76 have the immediate opening 旬亡□ (*xún wú* □), where the square stands for this specific archive form. Other gaps in the same position can have different answers.

We trained three GPU language models with nine positions on each side. The input contained regular catalogue labels, blank markers and sentence boundaries. There were no images, object numbers, modern proposals, translations or online readings in these inputs. The training pool contained 54,317 regular positions, development had 9,211 and the held test had 16,706. The output vocabulary had 713 labels. The models include a feed-forward network, a convolutional network and a transformer. We calibrated each on the development groups. The recurring formula was known before this test. The comparison tests how far a proposed interpretation generalizes across objects.

| Test | Result | Interpretation |
|---|---:|---|
| All held positions | 6,746 / 16,706 | Exact top label, including labels outside the vocabulary in the denominator |
| Immediately after 亡 (*wú*) | 178 / 239 | A two-sign lookup got 162 |
| High-support subset after *wú* | 158 / 160 | Matches the proposed group of spellings |
| Exact label within that subset | 147 / 160 | Meaning and exact spelling are separate decisions |
| Known ten-day examples | 54 / 54 | The simple rule also got all 54 |
| Exceptional catalogue spellings | 0 / 9 | All nine were predicted as 禍 (*huò*) |

The proposed group contains spellings associated with misfortune, fault or trouble. We used the archive labels corresponding to 禍 (*huò*), 尤 (*yóu*), 艱 (*jiān*), 害 (*hài*) and 咎 (*jiù*). These words have other uses. Matching one is a test against the catalogue, with no independently annotated sense in each sentence. We required the three models to agree on the group and the mean score summed across it to reach 0.80. The score describes model preference. The historical interpretation needs separate evidence.

The strongest warning comes from four separate objects with nine signs catalogued as 肩 (*jiān*) after the same opening. Eight of them also passed the group rule. If these are counted with the ordinary ten-day controls, only 49 of 57 accepted cases carry one of the expected labels. The forms and catalogue practices may differ. We leave all nine spellings intact.

## The neighboring signs

All 76 ten-day examples preferred the familiar catalogue label for *huò* in the language test. Seventy-three met the group rule. Hiding 旬 (*xún*, ten days) reduced that count to 26. Hiding both preceding positions reduced it to zero. One further example after 亡 passes the numerical rule but lacks the full ten-day formula. We did not expand the interpretation to every appearance of this graph.

On H35673 the same shape occurs in a question about the king and **this month**. The model preferred the word for trouble with a group score of 0.76. Monthly charges also include questions about rain. The reader keeps this case below the cutoff. It presents 77 interpretations across 39 catalogue records from 36 related groups, including this monthly comparison and the three weaker ten-day examples. The remaining 33 eligible cases stay out of the ranking.

The order of the words matters. In 王卜貞 (*wáng bǔ zhēn*) the king performs the divination. In 王旬亡□ (*wáng xún wú* □) the charge concerns the king’s safety. The phrase 王占曰 (*wáng zhān yuē*) introduces his interpretation of the cracks. A later ritual entry can place the divination on a calendar. In all 52 reviewed passages with a complete opening date and a following complete Jiǎ date, the two names are consecutive in the sixty-day cycle. This is a consistency check. It cannot determine the elapsed time.

| Case | Evidence and decision |
|---|---|
| H35530 | The images and joint model favor 巳 (*sì*) where a printed note gives 未 (*wèi*). The day after 癸巳 (*guǐsì*) is 甲午 (*jiǎwǔ*), the following date in the text. Keep the archive reading. |
| H35644 | Two nearby judgments suggest 吉 (*jí*, favorable) in place of 古 (*gǔ*). Given just these two labels, grammar shifts the joint answer to *jí*. Across all 167 labels the joint answer is 卜 (*bǔ*). The damaged position stays under review. |
| H35748 | Reading the next sign as 在 (*zài*, in) before the first month instead of 甲 (*jiǎ*) raises the preceding group score from 0.64 to 0.91. Hiding the sign raises it to 0.86. |
| H35749 | The same comparison before the third month changes the score from 0.68 to 0.93. Hiding the sign gives 0.94. The day name that follows has its own *jiǎ*. |

In both month cases the drawing and grammar favor *zài*, while the rubbing favors *jiǎ*. The original readings and below-cutoff status remain visible. These are comparisons prompted by evidence in the archive. Changed model inputs do not constitute new observations.

## Image and joint tests

Two GPU image models trained on 47,045 labeled positions and their paired views. Training also included artificial combinations of two signs. We learned three nonnegative weights on 7,948 development examples to combine language, drawing and rubbing scores. The comparison uses **supplied boxes, reference neighbors and 167 known labels**. The targets are hidden. This is a different task from recognizing a whole rubbing or discovering a word.

| Known-label input | Correct out of 14,462 |
|---|---:|
| Context alone, restricted to these labels | 6,541 |
| Rubbing | 11,368 |
| Drawing | 13,468 |
| Both images, equal weights | 13,466 |
| Both images and grammar, fitted weights | 13,947 |

The joint model gained 547 correct labels and lost 66 against the paired images. The net gain was 481, with a middle 95% interval of +431 to +534 from 20,000 paired resamples of 1,962 related groups. The comparison changes both the image weights and the language input. It cannot isolate the contribution of grammar alone.

We then added 2,178 held examples whose labels were outside the image vocabulary. A stricter rule required agreement between image and joint choices and a score above the 99th percentile of absent-label development cases. The rule accepted 4,877 of the 14,462 in-vocabulary examples, with 4,875 correct. It also incorrectly accepted 34 out-of-vocabulary examples. None of the 110 target signs, the two open positions or the additional comparison marks received an accepted label.

Both expected components were recovered in 1,957 of 2,576 artificial combinations and 14 of 67 real examples with paired images. The real examples failed the predeclared threshold of one half. We therefore draw no conclusion about the sign’s parts. In a separate retrieval test across 92,394 paired positions, the nearest drawing belonged to the same archive code in 106 of 112 cases, with another group required. Recognition of a recurring form cannot establish the sound or meaning.

## Reading neighbors from images

We ran an additional diagnostic on the same test groups. An image-only model with its own weights trained on development recovered 13,522 labels. Supplying catalogue neighbors raised this to 13,947. When the joint model read valid in-vocabulary neighbors from the paired images, it recovered 13,901. These comparisons still supply sign locations, eligibility and reading order.

**The first rubbing-only transfer lost 43 labels overall.** With those same eligible neighbors, weights learned for paired images gave 11,325 correct against 11,368 from the raw rubbing classifier. We then removed the eligibility information for neighboring signs. We included all 16,978 usable rubbing positions in the selected test passages as possible inputs, including uncertain and out-of-vocabulary neighbors. This made the unadjusted transfer worse, with 11,099 correct.

We trained a separate rubbing decoder on 7,948 development targets. It combines the image score with grammar scores obtained at three minimum confidence levels for neighboring labels. The model sees its own readings for the surrounding positions. The target itself is always hidden from the language model. The drawing is only shown for inspection in this comparison.

| Rubbing test | Image only | With predicted neighbors | Recovered | Lost |
|---|---:|---:|---:|---:|
| All 14,462 eligible targets | 11,368 | 12,643 | 1,502 | 227 |
| 3,651 below the contrast cutoff | 2,991 | 3,253 | 325 | 63 |

The change on all targets was +1,275, with a middle 95% interval of +1,172 to +1,383 from 20,000 paired resamples by object group. Low contrast uses a cutoff estimated on normalized development crops. The whole-page detector uses a different definition. Another 846 labels changed from one wrong answer to another. The reader exposes all 2,575 changes under **Rubbing labels**, with separate filters for losses and lower contrast.

The dedicated model was motivated by the earlier transfer failure. Its weights were fitted on development alone, but the same benchmark was reused. This remains an exploratory result on known signs with supplied boxes and order. The whole-page default and verification decisions remain unchanged.

## Sources and limits

The tests used the [OBIMD catalogue](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128845/) and local images. We consulted the following comparisons after saving the primary predictions. Earlier archive work had already considered this formula and some of these papers.

- [Deng Fei, example 13](https://wxs.swu.edu.cn/info/1024/1413.htm) writes 憂 (*yōu*, worry) in comparable royal questions. This is one possible normalization.
- [Huei-Shian Peng, page 59](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7) discusses H35748 and H35749 as questions about danger to the king during the next ten days.
- [Geng Chao, page 6, note 1](https://www.sinoss.net/uploadfile/2013/0325/20130325023047989.pdf#page=6) prints three H35530 examples. Text extraction gives a modern character where the printed page shows a composite form. We used the printed image for comparison. The first date disagrees with the local reading.
- The [study of divination dates](https://jdn.ucas.ac.cn/public/uploads/files/685ba9d3286d6.pdf#page=6) describes questions on Guǐ days. The [CUHK discussion of the crescent](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%A4%95) helps explain the distinction between evening and month.

The reader adds 1,363 position notes and six dictionary entries, bringing the dictionary to 305. Pinyin accompanies the modern readings. The repeated sign itself has no assigned sound. All 17,150 archive ranks, 1,569 visual ranks and 196 review grades are preserved. HD280 and H33348 remain open. No new character has been verified. The public repository contains the aggregate results and this account. Images, model weights and position-level files remain local.

[← V5 Patch 21](V5-Patch-21.md) · [All V5 patches](patch-guide.md#v5) · [Patch Notes →](../CHANGELOG.md)
