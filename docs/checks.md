# V7.2 · A missing answer can look like a match

[Research index](README.md) · [Notebook 64](../notebooks/64-checks.ipynb) · [Outcome counts](../results/V7.2.json) · [Verification code](../tools/checks.py) · [Patch notes](../CHANGELOG.md)

**30 December 2026 UTC · No new decipherment.** A royal formula led every text comparison to 祭 (*jì*, offer a sacrifice). One line of evidence against that identification is on the same bone. H35530 uses a different form for 祭 in a neighboring clause, and the closest previously published alternative was absent from both lists. That is a useful example of a test which can answer a narrower question than the one a reader cares about.

This study asks how much the surroundings of a sign contribute when nobody supplies the right answer. We first hid known words, compared the same decisions under different conditions, and only then evaluated disputed positions. The [earlier study](marks.md) examined where one sign ends and the next begins.

## Reading record

| Plate | Observation | Current assessment |
| --- | --- | --- |
| H22698 | The sequence 王賓匸丙□ (*wáng bīn Bào Bǐng □*) describes a royal rite involving the ancestor Bào Bǐng. An earlier interpretation gives 𩛥 (*zài*, present food). | The surrounding words identify a role. They leave the particular rite open. This case belongs with published comparisons. |
| H35530 | A note on the 甲辰 (*jiǎchén*) day distinguishes an action for 大甲 (*Dà Jiǎ*) from 祭 (*jì*) for 小甲 (*Xiǎo Jiǎ*). | The contrast on one object weakens a simple equation with 祭. Two different signs can still express closely related acts. |
| H17314 | The catalogue gives 在辰 (*zài chén*). An early impression and commentary support 甲辰卜 (*jiǎchén bǔ*, divined on Jiǎchén). | The local interpretation now uses 甲. Its original label and the original benchmark error remain inspectable. |
| H21577 | 丙子子卜 (*bǐngzǐ zǐ bǔ*) contains two consecutive signs conventionally read 子. | The first completes the date. The second may identify the divining participant. Their shapes differ. |
| H35901 | Both views preserve 甲卯 (*jiǎmǎo*), an irregular day pair. | A forced calendar correction gives 乙卯 (*yǐmǎo*) from the drawing and 甲辰 (*jiǎchén*) from the rubbing. Both guesses are withheld. |

The reader has 57 dated review notes on 54 plates. It preserves the recorded signs beside Traditional Chinese, modern Mandarin pinyin and an English interpretation. The review filter ranks 34 date exceptions, seven passages about rites, seven open word passages and nine cases from the missing-answer challenges. The 17,150 underlying passage ranks are unchanged. Only the review order uses the evidence tier, then the fraction and number of readable positions. The numeric IDs refer to catalogue plates. They cannot by themselves establish an excavated tomb or independent object.

## Repeated evidence across bones

![A single context and eight contexts compared on the same 48 hidden spellings](../results/V7.2-context.svg)

The first choice improved from **14 to 32 of 48** when the same model could combine eight uses. Twenty successes were new and two former successes disappeared. With a fixed first example and nested subsets, the two-sided exact sign test for the 22 changed decisions gives *p* = 0.00012. The comparison is descriptive. Some signs share roles and reference sets. Removing repeated patterns after masking reduced 32 to 30. We also rotated the starting point as a sensitivity check. Over the eight overlapping starts, the single-use result was 122 of 384.

| First-choice spelling, eight uses | Four choices in a supplied group | All 24 held out | All 48 including familiar rivals |
| --- | ---: | ---: | ---: |
| Align the surrounding signs directly | 36 | 30 | 27 |
| Learn the pattern of a single passage | 36 | 32 | 25 |
| Allow a second question from the same plate | 36 | 28 | 21 |

Each cell has **48** possible correct answers. A different menu is a different task. The primary four-choice comparison is a tie. On 24 choices, the single-passage model gained seven and lost five against alignment (*p* = 0.77441). Adding another question gained one and lost five against the single-passage model (*p* = 0.21875). The planned condition for adding neighboring passages to the automatic procedure was not met. The result supports looking for genuinely different uses on different bones. It says little about whether a particular adjacent charge is a parallel.

### Study design

- The local [OBIMD collection](https://huggingface.co/datasets/KLOBIP/OBIMD) supplies paired images and text. The 48 test spellings each have six reference examples on other sources and eight query examples. Another eight words give 64 outside queries. All 736 groups are distinct under the archive's conservative overlap check. Groups with unresolved main-passage signs were withheld from training and these comparisons.
- Each text split withholds 24 target spellings, including the relevant aliases. The first split trained on 8,782 positions from 4,055 linked groups. The second used 9,998 from 4,360. The term *unseen* refers to training in the indicated split. The research project had encountered some of these words previously. References remain available at comparison time.
- The text model embeds positions up to nine signs to either side. Two convolutional layers learn nearby sequences, and a projection compares the resulting context vectors. The target is hidden. A second version can consult a passage selected by its visible surroundings, with a learned weight. Both versions use two splits, three seeds and 1,850 updates per fit. Simple alignment weights matching positions by distance and training frequency. We retain the non-neural comparison throughout.
- The strict text stress test removes each supporting example, each query and the closest context. It checks consistency between seeds and uses a minimum score margin of 0.04. All-method agreement kept only four correct answers among the 48 known spellings in the 24-choice test. Removing the true answer still gave three strict false matches for the single-passage model alone.
- All models were fitted locally on an NVIDIA GeForce RTX 5070 Ti. The 21 fits include 12 grammar, three image, three day-pair and three image-weighting runs. Public outcomes include seeds and match counts. The repository cannot retrain private models without their local source data.

## A drawing and a rubbing can disagree

With 10,740 training pairs from 429 other classes, the visual model retrieves six comparison examples for each possible spelling. Three training runs compare each view with the two most similar references. The 48 targets, eight outsiders and separate calibration classes are excluded from visual fitting. A drawing and rubbing are observations of **one** position.

| Test on the same 384 positions | First choices correct | Change from adding the other view |
| --- | ---: | --- |
| Drawing | 346 | Four gains and 17 losses |
| Rubbing | 274 | 64 gains and five losses |
| Both views | 333 | Reference for the changes above |

Resampling all eight examples of a spelling together gives a 95% interval of −5.99 to −1.04 percentage points for the difference between both views and the drawing alone. The corresponding difference against the rubbing is +11.20 to +20.05 points. Pooling the eight images by their known common identity recovered all 48 spellings. In real use the pooling identity itself can be wrong. This result cannot establish a translation.

The separate weighting experiment reserved 2,199 known positions on 869 groups. Of 75 joined spellings with at least one unfamiliar component, 55 could be recovered from the available alternatives. The learned selector recovered both parts in 15 of 75. The fixed 80% drawing weight recovered 17, drawing alone 16, simple averaging nine and rubbing alone eight. The selector stays disabled.

### A test where every available choice is wrong

Both image views and all three runs must agree. The choice has to survive removing each reference in turn and exceed a threshold from 16 separate calibration spellings. We then examined agreement with both single-passage text splits. One of these text splits can have trained on the proposed word. This combination is an exploratory analysis after the primary test.

| Condition | Queries | Image rule accepted | Image plus both text splits accepted |
| --- | ---: | ---: | ---: |
| Reference contains correct spelling | 384 | 161, of which 160 correct | 28, all correct |
| Correct spelling removed | Same 384 | 8 wrong | 0 |
| Eight words outside the list | 64 | 2 wrong | 0 |

The combined rule abstained 356 times when a correct answer was present. Allowing one text split instead yielded 37 correct answers and one error among the 64 outside examples. Adding the calibration words to the visual menu raised false acceptances from eight to 14 after deletion, and from two to four for outside words. Some of the confusions involved 尞 (*liáo*, a burning rite) and 禱 (*dǎo*, pray), or 告 (*gào*, report) and 早 (*zǎo*, early).

### The case that exposed a bad date

The image rule's one accepted error in the answer-present experiment was H17314. At scoring time its label was 在 (*zài*). The model picked 于 (*yú*). The earlier reading 甲 (*jiǎ*) had no place on the menu. The scoring error stays in the record even though that source label is now doubtful.

The independent day experiment trained on 1,284 pairs across 1,085 groups. Every stem and branch was familiar but twelve combinations were held back. On **429 regular dates across 385 other groups**, requiring a legal pair raised the drawing result from 422 to 426, the rubbing from 376 to 389, and the combined result from 418 to 424. On 228 familiar dates from still other groups the paired result rose from 217 to 220. The test assumes correct segmentation and a regular day name before 卜 (*bǔ*). It cannot measure the safety of regularizing a real anomaly.

Of 3,282 candidate windows, 24 had an unusual opening, six included 子 after a complete day and four began inside the passage. The model only attempted the first group. No source tokens were replaced.

## Applying the controls to possible words

The catalogue has **1,914 unmapped positions** under 523 identifiers. These include gaps, doubtful shapes and words that already have published readings. After filtering, 769 usable contexts remained out of 1,133 in the recurring and preselected groups. The filters removed 270 linked examples, 69 matches to existing masked text patterns, 23 repeats and two other collisions. The 207 unusable positions in those groups had been excluded earlier.

Of 114 selected groups, 113 retained a score, 84 had at least three contexts and 22 had eight. The six text comparisons agreed on two of those 22 groups. Only the group containing H22698 survived the strict textual tests. The visual pass could examine 1,913 positions. Forty-five passed the image screen, 19 also had usable recurring text, and none agreed with both relevant text splits. The tests compare positions with positions and groups with groups. Their counts do not add.

**H22698.** On this particular sign 祭 ranked first by shape but failed the score threshold. Across the 23 contexts it ranked 20th of 48 and 30th of 64 by shape. The narrow royal formula supplied 41 known positions with 11 labels on 33 linked groups. After removing related or reserved examples, just five of 21 independent queries had a correct answer on the 48-word menu. H35530, H35885 and H35648 were treated as one overlap group for independence. They cannot be counted as three confirmations.

The [earlier comparison](V5-Patch-16.md) records the food-offering proposal. The [CUHK entry for 𩛥](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%F0%A9%9B%A5) describes uses on bones and bronze, including ritual and other functions. The [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=109850&la=0) gives modern *zài*. An apparent phonetic element in a proposed reading would be circular evidence unless independently identified in the disputed shape. We awarded no new sound support for that comparison. The [bronze and Old Chinese study](bronze.md) records the original controls.

**H4493.** Three distinct local texts survived the screen. Several comparisons favored 伐 (*fá*) while the larger image menu favored 漁 (*yú*) on H4493 and H8032. Neither interpretation cleared the tests. All three text methods also confused a known 尞 with 宜 (*yí*). Earlier impressions of H339 preserve two partial examples on a single object. They do not supply two extra confirmations.

**H32673 and H6734.** Four of six text comparisons favored 歲 (*suì*) in the first group. The image ranking disagreed. The second group has two usable contexts and uncertain participant roles. All three active priorities remain open.

## Checking the source pages

Sixteen new source pages add 5,581,244 bytes. Five additional pages were reused. These provide inspection evidence only and contributed no training images. The local guide records page numbers, pixel bounds, provenance and checksums. Full images, external transcription tables, model weights and private local paths remain outside this repository.

- For H17314 compare the [early rubbing, page 177](https://commons.wikimedia.org/wiki/File:SSID-12923463_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91_%E5%8D%B75-6.pdf?page=177) with [Ye Yusen, leaf 39, entry 3](https://commons.wikimedia.org/wiki/File:SSID-12460991_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%89%8D%E7%B7%A8%E9%9B%86%E9%87%8B_7.pdf?page=75). For H21577 compare [the early print](https://commons.wikimedia.org/wiki/File:SSID-12923464_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91_%E5%8D%B7%E4%B8%83-%E5%85%AB.pdf?page=92) with [the commentary](https://commons.wikimedia.org/wiki/File:SSID-12460992_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%89%8D%E7%B7%A8%E9%9B%86%E9%87%8B_8.pdf?page=66). A commentary and rubbing of one plate are still a single witness.
- The [Hong Kong Observatory table](https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm) supplies the legal stem–branch pairs. Compare the [discussion of irregular dated charges](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=13) for H35901.
- The [Tianyitang index](https://eoracle.asia/) lists a join involving H27392 and H27394 twice. Numbers 56189–56211 are under review. Independent outline and sign checks located six entries. Seventeen remain uncertain. H27460 matches the two pieces at [甲 3629](https://commons.wikimedia.org/wiki/File:CADAL07009784_%E5%B0%8F%E5%B1%AF_%E7%AC%AC%E4%BA%8C%E6%9C%AC_%E6%AE%B7%E8%99%9B%E6%96%87%E5%AD%97%EF%BC%9A%E7%94%B2%E7%B7%A8.djvu?page=320) and H27483 matches [粹 571](https://commons.wikimedia.org/wiki/File:NCL-001182179_%E6%AE%B7%E5%A5%91%E7%B2%B9%E7%AF%87_v.1.pdf?page=120). No bulk shift has been applied.
- The study used the [registered public and private sources](sources.md) under their recorded conditions. Earlier scholarship is identified separately from any prediction made by the project.

## Reproducing the counts

From the repository root, run the following commands with Python 3.10 or newer. The checks recreate all four text comparisons from anonymous paired outcomes, validate the day and image counts, regenerate the chart in memory and reject twelve deliberately incorrect records.

```sh
python -B tools/checks.py
python -B tools/check.py
```

[Notebook 64](../notebooks/64-checks.ipynb) includes the executed sequence. Its data omit identities of individual training and test examples. The public workflow verifies the numerical comparisons. The private workflow additionally verifies object splits, image hashes, timing, full reader links and byte-for-byte reproducibility from frozen outputs.
