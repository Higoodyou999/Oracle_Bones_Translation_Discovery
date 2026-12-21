# Can a confident match hide an unfamiliar name?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-29.json)

**V5 Patch 29** · Numbers, names and commands

A mark on **H2483** looked like the diviner’s name 古 (*Gǔ*). The model picked it, and [Tianyitang, entry 09572](https://eoracle.asia/), prints it. Then we compared the other bones.

## What the diviner’s formula tells us

The mark belongs to a group of **35 positions on 34 records**. Twenty-two positions on 21 objects preserve the complete opening.

| Formula | Pinyin | Working interpretation |
| --- | --- | --- |
| 卜□貞 | bǔ □ zhēn | Cracks made. The person named here tests the charge. |
| 旬亡禍 | xún wú huò | Will this ten-day period be free of misfortune? |

Both questions on **H16769** use the ten-day formula. The sixth-month passage has 古 (*Gǔ*). In the twelfth-month passage, another mark occupies the same position. The upper parts of the two drawings differ. The lower part looks similar.

The [index](https://eoracle.asia/) distinguishes the two in entry 27568. It uses **D006** in the twelfth-month passage and **D007** in a similar question on H16695, entry 27521. Of the 34 records, 19 had a matching D006 occurrence, four had D007 and one gave Gǔ. The other ten lacked a matching transcription in this check. Those codes are editorial identifiers.

[Li Fa, sections 1 and 2](https://wxs.swu.edu.cn/info/1024/1410.htm), discusses disagreements about these graphic types. He argues that they could be variants of one sign and proposes that one person may be involved. The article leaves the precise modern reading open. Its fourth conclusion treats a different context on H10163 as a possible personal name in a ritual report. We kept all 13 positions outside the complete formula separate.

**Our reading is “a diviner’s name” in the complete formula.** The spelling, pronunciation and identity remain open. Gǔ stays visible as a proposal for H2483. The other occurrences do not inherit it.

### Why we backed away from the match

We gave the model 12 known names from the same opening. The pictures alone identified **46 of 48** known examples. The context model alone identified **4 of 48**. The grammar locates the name, but many people could fill that position. Calibration chose the image score alone.

Forced to pick from the twelve, the model chose Gǔ in **21 of the 22** complete openings. A follow-up let it abstain. We set a cutoff using 19 calibration examples with their correct names removed. On 48 held examples, 37 calls passed, all correct. Removing the right name led to zero calls. Even so, **11 of 22** unfamiliar marks still cleared that cutoff for Gǔ.

We then asked whether each drawing and rubbing resembled the other occurrences in its own group more closely than the best named example. We excluded the entire object containing the query and averaged over pairs of comparison objects. The cutoff was the largest advantage observed on ten calibration examples from three names.

| What the model could compare | Group closer | Above cutoff |
| --- | ---: | ---: |
| Known names, correct name available | 23 / 42 | 7 / 42 |
| Same names, correct name removed | 39 / 42 | 39 / 42 |
| Known Gǔ subset, correct name available | 6 / 9 | 0 / 9 |
| Unresolved group, complete opening | 22 / 22 | **22 / 22** |

This is a **follow-up diagnostic**. The groups came from the catalogue and some examples share comparison partners. Six known examples lacked enough peers. The seven false warnings show why we use this result to request review. A consistent graphic variant can also look separate.

## Thirty or forty?

On **H313**, two joined numerals accompany a proposed sacrifice. One label reads 卌 (*xì*, forty) and the other 卅 (*sà*, thirty). The model first proposed thirty where the catalogue gave forty. That run had no example of forty to choose from.

| Record | Evidence from the review | Interpretation in the reader |
| --- | --- | --- |
| H313 | Three uprights twice. [Index entry 27815](https://eoracle.asia/) gives thirty twice. | A proposed rite for Táng including thirty Qiang people and thirty cattle. |
| H32685 | Three uprights. [Li Rui’s additional examples](https://ejournals.lib.hkbu.edu.hk/index.php/sinohumanitas/article/download/2157/2123/2523#page=11) give thirty. | A proposed prayer to Father Dīng with thirty cattle. |
| H32694 | Li Rui and [Liu Yuan](https://img.dpm.org.cn/Uploads/File/2020/12/04/u5fc9d2fc14338.pdf#page=6) both give thirty. | Present a vessel and offer thirty cattle to Father Dīng. The vessel reading varies. |
| H15793 | Three apparent uprights. Entry 31016 marks the count uncertain. | Possibly thirty. |

The [forms for tens](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%8D%81&sub=1) and the [four joined tens in forty](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%8D%8C) suggested a simple check. We counted ink runs across seven horizontal bands of each drawing at three thresholds and took the median. We designed this check after looking at examples.

Of seven labels for forty, four showed three uprights and three showed four. The counter agreed with **89 of 93** other labels for twenty and thirty, excluding H313. On H22227 it counted a fragment edge as a fourth upright.

One of the only two references for forty in the follow-up model was **H32685 itself**. We kept that label fixed for the test. Given both choices, the model picked thirty at the first H313 position and forty at the second. It did not reliably settle the counts.

The [discussion of ritual victims](https://ejournals.lib.hkbu.edu.hk/index.php/sinohumanitas/article/download/2192/2157/2591#page=15) provides background for the Qiang designation. On H32049 and H32050 the index gives pigs after the second thirty. These closely related texts support the repeated structure. They cannot establish which animal occurs on H313 or whether a proposed rite took place.

## A name at the beginning, an action at the end

**師般以人于北奠次** · *Shī Bān yǐ rén yú Běi Diàn cì*

Should Shī Bān lead people to take up station at Běi Diàn?

[Example 92 in a study of 于](https://journal.kci.go.kr/ksclc/archive/articlePdf?artiId=ART002932525#page=27) reads H32277 as a series of alternatives. The first question has eight signs. The next retains four and the last just three. The designation [Shī Bān occurs in other texts](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/01B92F1426C53CF1535B3DF557180296/S0362502800002984a.pdf#page=2). We leave the unresolved destination aside.

The model chose **師** (*shī*) in both long openings and **次** (*cì*, take up station) at both long endings. **It got all four shortened endings wrong.** Even with both options available it treated each short ending as the beginning of a name. Only one unrelated labelled 次 was available for the known two-choice test. We count H32277 and H32278 as potentially related throughout this review. [Patch 28](V5-Patch-28.md#what-changes-when-passages-repeat) explains the overlap.

Another charge on H32278 illustrates why the reader identifies the source of each suggestion. The model proposed 王 (*wáng*, king) where the archive gives 立 (*lì*, stand). [Zhou Zhongbing, group 15 and note 2](https://www.xianqin.org/xr_html/articles/jgzhh/483.html), reads the following mark as 禦 (*yù*), a protective rite. His evidence includes an earlier drawing and a different inscription. We did not import the other inscription’s recipient.

## Tests on known signs

These comparisons use paired crops and the supplied order of neighboring words. All training used the local archive and the RTX 5070 Ti. External readings served as checks after the initial predictions. The follow-up questions drew on the earlier errors and source review. No scholarly answers were added to the training labels.

### Choosing from 488 spellings

For each candidate we used the model trained without that spelling as a target. Six additional scoring networks learned how much weight to give each source of evidence. We reused the earlier probes for fitting and calibration, then tested on two fresh sets for this task. They contain 1,090 and 1,053 screened objects. The table counts positions where a reference exists.

| Correct first choices | Test · 7,308 | Reserve · 7,455 | Only 2–3 references · 320 |
| --- | ---: | ---: | ---: |
| Rubbing | 2,654 | 2,765 | 85 |
| Drawing | 5,307 | 5,407 | 181 |
| Paired images | 5,029 | 5,069 | 172 |
| Fixed combination | 5,711 | 5,769 | 166 |
| Learned image score | 5,452 | 5,498 | 193 |
| Shuffled context | 5,101 | 5,227 | 180 |
| Learned with matching words | **5,887** | **5,940** | **206** |

The learned combination recovered 742 first choices and lost 395 relative to the fixed combination. Resampling by object gave 95% intervals of **+1.80 to +3.02** and **+1.66 to +2.95** percentage points. Capping every spelling at two examples gave 10,244 correct first choices versus 8,355 for paired images. Dropping both sides of every pair sharing at least three distinct three-sign sequences left a gain of 260 over the fixed combination across 9,776 positions.

| Decision checks | Test | Reserve |
| --- | ---: | ---: |
| Correct among individual calls | 2,307 / 2,321 | 2,353 / 2,373 |
| False when no reference existed | 2 / 267 | 5 / 306 |
| False after removing the right answer | 101 / 7,308 | 145 / 7,455 |
| Correct among group calls | 29 / 29 | 30 / 30 |

The individual rule passed the 50-call minimum, 90% precision floor and 3% limits on both absence checks. Just 16 of the 320 sparse cases cleared it, 15 correctly. The group tests fell short of 50 calls per panel. Among 137 review groups, no shared label passed. The only individual call in 455 positions was the disputed H2483 reading.

### Choosing between two readings

Two new networks trained for 46 epochs on 9,596 examples from 2,799 objects. We excluded all 48 competing spellings and 12 diviner names as training targets. At inference we masked all listed alternatives in the passage. We excluded objects with extensive shared wording before fitting. These are deliberately difficult choices selected after earlier experiments.

| Correct choices across 24 pairs | Test · 1,569 | Reserve · 1,595 |
| --- | ---: | ---: |
| Drawing alone | 1,431 | 1,461 |
| Both images | 1,389 | 1,414 |
| Learned context alone | 1,048 | 1,024 |
| Shuffled context with images | 1,362 | 1,378 |
| Matching context with images | **1,451** | **1,468** |

The combined method gained 116 answers over paired images and 27 over drawings. The object-based 95% intervals for the gain over paired images were +2.50 to +5.38 and +2.04 to +4.76 percentage points. A two-choice test always returns one answer. It cannot establish that either offered reading is valid for a new sign.

## Whole-rubbing order

| Panel and method | Correct links | Extra splits | Crossings | Complete passages with every word correct |
| --- | ---: | ---: | ---: | ---: |
| 964 objects · reader | 4,892 | 228 | 96 | 303 |
| Earlier trial | 4,960 | 245 | 92 | 342 |
| New visual control | 4,965 | 240 | 93 | 342 |
| New context model | 4,962 | 242 | 92 | 342 |
| 748 reserve objects · separate baseline | 3,380 | 177 | 104 | 194 |
| Reserve with context | 3,396 | 155 | 102 | 198 |

The reserve recovered 21 links and lost five. Its link F1 interval includes zero. On the first panel the context model introduced 14 more splits than the reader and did not beat the visual control. Both comparisons use the earlier partition with the [known overlap caveat](V5-Patch-28.md#what-changes-when-passages-repeat). The default order stays unchanged.

## In the local reader

**Ranked translations** now opens the count comparison, the unresolved name, the three alternative questions and 11 ranked cases. These cover 32 sign notes and 26 revised passages in Traditional Chinese, pinyin and English. The 17,150 archive ranks and original labels are preserved. No new sign is declared deciphered.

[Measurements](../results/V5-Patch-29.json) · [Sources](sources.md) · [Previous study](V5-Patch-28.md) · [Patch Notes](../CHANGELOG.md)
