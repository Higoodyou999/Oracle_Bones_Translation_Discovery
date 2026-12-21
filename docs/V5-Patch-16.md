# V5 Patch 16 · A food offering and an ancestor’s name

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-16.json)

**The best reading for H22698 has changed.** A working translation is “On Bǐngshēn day, Lǚ asked whether the king could take part in a food offering for the ancestor Bào Bǐng without harm.” The ritual word may be 𩛥 (*zài*). Two dated sequences and a second transcription give this reading more support than the previous guess of 祭 (*jì*). The image search alone is inconclusive.

A second lead concerns 戔甲 (*Jiān Jiǎ*), a name that can be written in one compact space. Five earlier readings as 羌甲 (*Qiāng Jiǎ*) merit rechecking. Both names and the food rite have been studied before. This update identifies likely gaps in the archive’s mappings. **No new word has been verified.**

## 1. The pattern in the dates

The search began with the catalogue’s own transcriptions. It required a legible 癸 (*guǐ*) date at the beginning, an indication of a ten-day period, a legible 甲 (*jiǎ*) date one day later in the sixty-day cycle and a readable recipient. We compared the same written name on the same object at intervals of ten days modulo sixty. Dates can repeat, so the spacing does not prove the precise elapsed time.

The search found 39 eligible observations on 22 object groups. On four bones the same recipient could be followed between dates. The table orders entries by the calendar. The H35885 catalogue lists its three entries in the opposite order.

| Recipient | First entry | Middle entry | Last entry |
| --- | --- | --- | --- |
| H35530 · 大甲 (*Dà Jiǎ*) | 甲午 (*Jiǎwǔ*) · 祭 | 甲辰 (*Jiǎchén*) · X | 甲寅 (*Jiǎyín*) · 協 |
| H35885 · 祖甲 (*Zǔ Jiǎ*) | 甲辰 (*Jiǎchén*) · 祭 | 甲寅 (*Jiǎyín*) · X | 甲子 (*Jiǎzǐ*) · 協 |

Here X denotes an untranslated catalogue form. The model tested all six orders of three labels. The only one consistent with all seven transitions was **祭 (*jì*) → X → 協 (*xié*)**. Four transitions went from jì to X and three from X to xié. Holding out each object in turn reproduced the seven transitions. This was an exploratory test after noticing the pattern. Several transitions share the same bone.

### What could change this interpretation?

- H35576 adds one supporting transition and one repetition of X when incomplete dates are inferred from the opening. Both are excluded by the explicit-date rule.
- H35648 has a recipient disagreement in the comparison text. Excluding that record leaves six consistent transitions on three bones.
- The H22698 inscription is a short royal divination. Its own words do not give the entire sequence. H35451 matches its Bǐngshēn date, recipient and catalogue sign. Across the archive only **two of six** pairs matching the date and recipient also had the same sign in that position.
- H4104 has a different spelling in the comparison transcription and an incomplete ending. It retains its prior reading.

### What the outside evidence adds

The calendar hypothesis was recorded before consulting published readings. [Geng Chao, page 6, note 1](https://www.sinoss.net/uploadfile/2013/0325/20130325023047989.pdf#page=6) prints the H35530 sequence with the two forms distinguished. [Huei-Shian Peng, page 59](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7) discusses the calendar on H35748 and H35749 and connects the middle rite with grain. The printed forms were checked visually because text extraction distorted them. [Lim Hyunsoo’s account of the cyclical rites](https://journal.kci.go.kr/kucsi/archive/articleView?artiId=ART002083152) names *zai* separately from *ji* and *xie*.

The [Chinese University of Hong Kong entry for 𩛥](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%F0%A9%9B%A5) discusses variant forms and presenting food to ancestral or divine recipients. The [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=109850&la=0) gives the modern pronunciation *zài*. The draft keeps the food general. It cannot recover the precise ingredients. The wider range of meanings for 賓 (*bīn*) is discussed in [Liu Ying’s study of the royal formula](https://bdcl.nccu.edu.tw/zh_tw/paper/2020/%E6%94%BF%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%B8%E5%A0%B1-%E7%AC%AC%E4%B8%89%E5%8D%81%E4%BA%94%E6%9C%9F-61108415). The translation describes the king’s participation, leaving his precise action open.

We checked numbered records against [the Tianyitang concordance](https://eoracle.asia/), which displays texts attributed to [Academia Sinica’s Pre-Qin lexicon](https://inscription.asdc.sinica.edu.tw/). For 33 numbers containing X, 31 could be compared and 26 contain the distinctive component code. The same code occurs at H22698, H22706, H23038, H35451 and the middle entries on H35530 and H35885. This is a spelling comparison. These sources can share an edition and are not independent witnesses to a new decipherment.

## 2. One compact name, two visible parts

The [CUHK entry for 戔](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=420) identifies 戔甲 (*Jiān Jiǎ*) as an ancestral name associated with 河亶甲 (*Hé Dǎn Jiǎ*). In the archive, H25339, H5342 and H35636 have separate 戔 and 甲 boxes. H35530 has a similar compact form. Its closest separated pair is on H25339. The comparison transcription ends before this slot on H35530. Treat the specific reading as provisional.

We first trained on synthetic combinations of simple signs. We then compared the initial component with 548 actual separated pairs from 483 object groups. For the second component we trained on different name families and withheld the objects being scored. The retrieval step allows known first parts on other objects. No query object enters the comparison bank. This follow-up reused the same controls after the earlier failure.

| Known examples | Synthetic training | Real pair comparison and family holdout |
| --- | ---: | ---: |
| First component of a compact name | 662 / 990 | 760 / 990 |
| Second component | 121 / 990 | 737 / 990 |
| Both parts correct | 117 / 990 | 538 / 990 |
| Single signs kept intact and recognized | 313 / 330 | 216 / 330 |
| Known separate pairs read as Jiān Jiǎ | 1 / 3 | 1 / 3 |

Among 20 candidate positions on 19 records, the first component favored 戔 19 times. Both parts favored 戔甲 14 times. An alternative whole-shape lookup selected that pair 17 times. On H35749 the next box already contains 甲. Adding a second copy would introduce an error.

**H35576, H35589, H35648 twice and H35650** are the five earlier suggestions of Qiāng Jiǎ. All five now favor Jiān Jiǎ. A comparison text has the name on each of those records, and H35589 mentions both names separately. Across this family, 15 of the 18 comparable records contain the full name. An occurrence somewhere on a bone cannot verify every individual position.

The model assigned Jiān Jiǎ to five other known names in 990 trials. None of the 16 compact Qiāng Jiǎ controls received that reading, although only nine of the 16 were fully recognized. The new method is useful for ranking cases for review. Its error rate on single signs rules out automatic transcription.

## 3. Image recognition and the cost of more alternatives

Three encoders trained on 24,949 paired examples from 5,069 object groups covering 379 other labels. Forty sign types were held out of the fit. The search then received 317 examples of those types on separate objects. All 2,936 test positions were on 2,440 different object groups from the references. The evaluation compares known sign images. It does not measure the accuracy of complete translations.

| Input | Correct first choices out of 2,936 |
| --- | ---: |
| Pixel comparison | 791 |
| Rubbing | 2,029 |
| Drawing | 2,639 |
| Both views | 2,628 |

The paired model ranked all five earlier lookalikes correctly. Two fell below its acceptance rule. It accepted 26 of 43 known jì positions and none of the 2,893 other labels in the test. The original five cases have been examined before.

For a separate drawing check, 5,774 examples with distinct catalogue numbers passed the known-join and duplicate filters. These checks cannot catch every unrecorded join or redrawing. Among the 470 examples whose exact label was in the 40 choices, 346 ranked first correctly. The model accepted seven of 15 known jì examples. It also called **43 examples outside its vocabulary** jì. Adding 379 other labels removed these mismatches, but left just three correct jì calls on the outside drawings and 11 on the internal check. The enlarged rejection rule stays experimental.

A separate reverse search used three outside drawings for each of 627 labels. This reuses the external collection in a different role. It ranked 999 of 1,940 eligible control signs first and 1,500 in the top five. The separately catalogued zài on H32663 ranked first on its drawing, second with both views and 21st on the rubbing. That is only one known positive. On H22698 the paired search chose 鼓 (*gǔ*, drum) first, zài 19th and jì 27th. **None of the 40 X positions put zài in the top ten.** The interpretation rests on the schedule and transcription evidence. The image model does not independently confirm it.

## 4. Reading order on whole rubbings

Three rubbing encoders and five directed graph models ran on the RTX 5070 Ti. The graph models used the same detected boxes as the previous reader. Fitting used 7,419 training pages, with 589 development and 992 calibration pages. We set aside 83 related views. Calibration selected one of 463 policies before the 994-page comparison. The archive had been evaluated by earlier versions, so this is a regression check.

| Metric | Reader baseline | Optional trial |
| --- | ---: | ---: |
| Correct links, out of 7,045 | 4,753 | 4,766 |
| Proposed links | 6,444 | 6,437 |
| Link F1 | 70.47% | 70.70% |
| Unnecessary splits | 224 | 223 |
| Links crossing passage boundaries | 92 | 93 |
| Exact passages, out of 1,569 | 601 | 604 |
| Correct links on 412 multi-passage rubbings | 2,859 | 2,858 |

The trial changed 49 pages, gaining 21 correct links and losing eight. Across 20,000 paired resamples by related object group, the 95% range for the F1 change was approximately +0.06 to +0.42 percentage points. The split and crossing changes were too small to distinguish from variation across objects. The default paths are unchanged. Under this matching rule 1,679 reference links cannot be recovered from the current boxes alone.

## 5. Reader and audit trail

There are 18 revised interpretations on 14 records, with Traditional Chinese, modern pinyin, English and the earlier English draft. The dictionary adds seven entries and counts only known catalogue readings. The research ranking updates 14 leads. The 17,150 historical passage ranks and scores, the original readings and verification levels remain intact. All 19 possible place groups stay on hold. The strict Unknown signs list remains separate.

The archive contains the source-data manifests, scripts, model files, error tables and comparisons. Public project notes contain aggregate measurements and references. They omit images, transcriptions from third-party databases and model weights.

[← V5 Patch 15](V5-Patch-15.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 17 →](V5-Patch-17.md)
