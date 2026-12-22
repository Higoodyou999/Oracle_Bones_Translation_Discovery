[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-53.json)

# A name ten days before Qiang Jia

**V5.8.3** · On H35656, the first character of a name looks like 友 (*yǒu*). On H35657, a comparable mark looks like 戔 (*jiān*). On H35589 a single box seems to contain the whole name. The best contextual reading across the three records is **戔甲** (*Jiān Jiǎ*), a named ancestor.

This recovers Chinese characters that were missing from our transcription. The name is known in scholarship. We have **no confirmed new decipherment**.

## What comes ten days later?

The first 甲 (*jiǎ*) belongs to the date. The last 甲 belongs to the recipient. On H35589 a cross below two upright elements supplies that last character inside the same sign box.

| Record | First rite | Ten days later | What was unclear |
| --- | --- | --- | --- |
| H35656 | 甲寅彡戔甲 (*Jiǎ yín shān Jiān Jiǎ*) | 甲子彡羌甲 (*Jiǎ zǐ shān Qiāng Jiǎ*) | Two boxes for the first name. The entries are indexed in reverse chronological order. |
| H35657 | 甲寅彡日戔甲 (*Jiǎ yín shān rì Jiān Jiǎ*) | 甲子彡日羌甲 (*Jiǎ zǐ shān rì Qiāng Jiǎ*) | A different archive code for the first part and an extra day sign. |
| H35589 | 甲午彡戔甲 (*Jiǎ wǔ shān Jiān Jiǎ*) | 甲辰彡羌甲 (*Jiǎ chén shān Qiāng Jiǎ*) | The date contains a label for 御 (*yù*) where the series calls for 午 (*wǔ*). |

A natural paraphrase of the last example is **甲午日祭戔甲，十日後祭羌甲。** (*Jiǎ wǔ rì jì Jiān Jiǎ, shí rì hòu jì Qiāng Jiǎ.*) On Jiawu a rite is held for Jian Jia. Ten days later a rite is held for Qiang Jia. The pinyin for 彡 reads the visible sign. [Wang Entian](https://www.fdgwz.org.cn/Web/Show/2989) discusses its role in the regular ritual cycle. The words “a rite” leave the details of its performance open.

The local search found five successive entries of the same rite with 羌甲 as the next first recipient. They belong to only **two conservative source groups**. All five earlier names had an open box. The pattern linked them but could not supply the missing spelling on its own. On H35648, Jian Jia appears again as a second recipient when Qiang Jia comes first.

[Ochiai’s printed table A, p. 400](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=61) supports the sequence. Check the scan where the searchable text disagrees. The table leaves a month open on H35656. The local label for that month is three. [Tiānyǐtáng](https://eoracle.asia/) records 42803.6–7 and 42889.1–2 provide separate checks on the transcriptions of H35589 and H35657.

## The overlap that changed a prediction

The first joint run put 戔 first on H35667. One training record, H35636, appeared to cover the same area. We aligned seven other marks, excluding the disputed one. Its predicted centre fell **3.98 pixels** from the labelled centre. The two images can be aligned with a slider in the local reader.

After removing 47 training and validation positions from the related family and repeating the three GPU fits, 戔 slipped from first to fourth. The new first choice was 伐 (*fá*). Count the overlapping area once. Reference drawings with uncertain origins also cannot provide a new witness.

## A name, a date and a turned sign

- **H35668** · The attendance sign 賓 (*bīn*) is 95 pixels above the name. The local archive places it afterward. Reading downward gives 賓戔甲 (*bīn Jiān Jiǎ*), “attend the rite for Jian Jia.” All 100 close vertical comparisons of an adjacent attendance verb and named recipient in other groups ran downward.
- **H35749** · The same line has a date 癸酉 (*guǐyǒu*) and a disputed second 酉. [Peng’s discussion, p. 59](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7) suggests turning the latter. The turned image and context support 祭祖甲 (*jì Zǔ Jiǎ*), “offer sacrifice to Zu Jia.” The published layout also shares a cross. We preserve both labelled positions.
- **H35644** · The table gives 象甲 (*Xiàng Jiǎ*) for the third date. The index gives 戔甲. [Robert Eno’s ancestral list](https://scholarworks.iu.edu/iuswrrest/api/core/bitstreams/878d1381-140f-4697-8888-960705250eb8/content#page=17) uses the spelling 象甲. Compare [Su Jianzhou’s discussion](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/24_03.pdf#page=5) and 陽甲 (*Yáng Jiǎ*). The edge of the image is damaged. The exact reading remains open.
- **H35574** · [The printed table, p. 401](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=62) leaves the recipient blank. Three detectors identify the lower cross. The proposed prefix 戔 ranks only 94th in the broad comparison. Treat this as a possible restoration of a known name.

## What the tests measured

| Task | Result | Limit |
| --- | --- | --- |
| Known signs with a reference label | 613 of 896 by shape, 736 with grammar | 129 gains and six losses. Another 48 controls had no matching label. |
| No trained visual class and a fresh text window | 166 of 255 by shape, 188 with grammar | These are included in the larger test. |
| Detect a lower 甲 in a known name | 62 of 129 initially, 102 after retraining | False calls rose from 20 to 32 on 3,619 other cases. Five of 1,200 extra tall signs were mistaken for names ending in Jia. |
| Identify a prefix in a known 甲 name | 14 of 129 in the broad search, 113 in the name-specific comparison | The tasks have different choice sets. Neither 戔 nor 陽 was in the supervised name list. |
| Get both parts right | 95 of 129 | When the true prefix was suppressed at scoring time, 19 wrong answers still led by more than 0.20. |
| Compare two orientations | 578 of 580 upright, 506 with unrestricted turning, 572 after adding grammar to both orientations | Upright plus grammar scored 579. We offer a half turn for the disputed reading only. |
| Predict the day after a known date | 49 of 49 clear day endings | Only five were outside the target groups. Three additional dates were damaged, and one had the label 御. |
| Check order within a passage | 39,062 of 39,303 eligible pairs followed the downward order | The test used assigned boxes in existing passages. Boundary errors require a separate test. |

The name model got 629 of 780 first elements right across all stem endings. On the 110 full names absent from its training set it got 43 right. A small name list can assign a familiar name to an unfamiliar word. The reader therefore shows competing spellings and leaves uncertain restorations separate from unidentified graphs.

This update reviews **597 positions across 41 passages**, adds 38 phrases and ranks eight cases. The original archive order, labels and earlier interpretations remain available. The new tests revisit the proposals in V5.6.4. The rotation test was prompted by the published analysis.
