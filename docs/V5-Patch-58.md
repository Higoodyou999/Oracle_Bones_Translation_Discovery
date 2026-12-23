[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-58.json)

# V5.8.8 · Two nets and a pig

**The best new working translation is “go net pigs”.** A proposed join places two net-shaped signs around 豕 (*shǐ*, pig). The first could name an action. The second might start another phrase. The two are on one proposed object, so they cannot establish the reading independently.

| Passage | Candidate reading | Modern pinyin | Possible English | Assessment |
| --- | --- | --- | --- | --- |
| H10729 and H10727 | 往〔網〕豕〔網〕 | wǎng [wǎng] shǐ [wǎng] | Go net pigs … | Likely movement and quarry. The verb is provisional. |
| H10730, other column | 王往〔網〕 | wáng wǎng [wǎng] | The king goes netting | The object is lost. |
| H10730, forecast | 王占曰有豕 | wáng zhān yuē yǒu shǐ | The king said there would be pigs | Image lead, damaged on the right |
| Same forecast | 王占曰有咎 | wáng zhān yuē yǒu jiù | The king warned of trouble | Formula lead, with 求 (*qiú*) written locally |
| H10757 | 不惟我有䍡 | bù wéi wǒ yǒu lù | Will it not be our side that gets the catch? | Another division makes the net a separate charge. |
| H10784 | 其無擒 | qí wú qín | Will there be no catch? | The local text gives a positive question. |

The brackets mark a possible restoration or interpretation. All pronunciations are modern aids. A name assigned to a drawing in an index need not be the word spoken by a Shang diviner.

## Which Chinese character fits the net?

- **網** (*wǎng*) expresses the proposed action. [Chen Jian, p. 18](https://cccp.uchicago.edu/archive/2008_IFBSD/Chen_Jian_2008_IFBSD.pdf#page=18) discusses cases in which a net and its object are written separately or together. H10666 has a net followed by an animal. H10363 has 子其陷麋 (*zǐ qí xiàn mí*), “will the young lord trap a milu?”
- **䍡** (*lù*) is the closest printed drawing label for the two signs at the seam in all twelve crop settings. The [drawing index](https://figshare.com/articles/dataset/HUST-OBS/25040543) supplies twelve examples under one anonymous series. Five pairs are nearly identical by a pixel comparison. Omitting the best group moves H10729 to rank 51 and H10757 to rank 46. The [discussion of H10756–57, pp. 80–81](https://gredos.usal.es/bitstream/handle/10366/139771/DLE_XuJ_Sufijos.pdf?sequence=1#page=90) already considers this graph. Its [later fishing-net sense](https://dict.variants.moe.edu.tw/dictView.jsp?ID=98235) cannot decide the hunt.
- **罞** (*méng*) names [a net for milu](https://dict.variants.moe.edu.tw/dictView.jsp?ID=67123). A [secondary transcription of H10726](https://www.guoxuedashi.com/jgwhj/?bh=10726) puts it on both sides of the pig. The [Ěryǎ](https://ctext.org/er-ya/shi-qi/zh) lists different words for deer and pig nets. That is a reason to test a broader verb here. The later glossary cannot by itself establish a Shang distinction. The retrieval gallery has no 罞 label, so it cannot choose between this word and 䍡.

The image inside the cords resembles part of 麋 (*mí*, milu). On H10729 all seven nearest head comparisons are milu. Of 23 controls with this pattern, 21 are labelled as milu and two as 眉 (*méi*, brow). H3197 is one such error. Its phrase 子眉 (*zǐ Méi*) probably refers to a person. See [the shared component](https://case.ntu.edu.tw/blog/?p=44189) and [the illustration of H10756, p. 20](https://www.ecsponline.com/yz/BC0B73447DF094F0A944A8EB9D7088235000.pdf#page=30).

## Where the break matters

The [OBID-ACR composite](https://doi.org/10.5281/zenodo.17749727) places the pig across H10729 and H10727. The source box labelled 豕 on H10730 is almost empty. Registering the older views onto the composite with 91 and 245 accepted image correspondences places that box on the same pig. Median residuals were 3.08 and 1.72 pixels. Registration locates an existing proposal. It does not independently prove the join.

H10729 has a different, damaged net beside the time sign. The net below the pig belongs to H10727. Both are separate from the one after the king on H10730. The composite marks its first line as short and its forecast order as uncertain. Its sequence for the forecast ends before the disputed last sign. H10726 looks so close to this material that it is excluded as independent evidence.

| Masked input | Highest completion | Modern pinyin | What changed |
| --- | --- | --- | --- |
| 往□豕□ | 逐 | zhú | Pursue appears before a pig. |
| 往□□□ | 于 | yú | With the pig hidden the action is no longer first. |
| 往□豕 | 獲 | huò | Ending immediately at the pig favors capture. |
| 往□豕◆ | 獲 | huò | Testing the second position gives a result verb. |

The model predicts words from the known inventory. These choices test the role of the net. None identifies its precise spelling. The easiest alternative explanation is a boundary between charges.

## A forecast with two endings

The specialist saw neither the six parallel forecasts nor the three pursuit examples in training. On those nine records it recognized four of four pig forms, four of four pursuit signs and five of six examples of 求 (*qiú*). On H10730 it favors a pig in both the rubbing and the drawing. A simpler stroke comparison selects 求 on the drawing and gives no clear result from the rubbing. A separate 1,781-label image comparison of the central crop on the composite put 弦 (*xián*) first. The small test does not rule out a third word.

The [Tiānyǐtáng index](https://eoracle.asia/) gives a tentative pig at 16630. It reads the other six as 祟 (*suì*, a harmful influence) at 12980, 21242, 21281, 21282, 21284 and 21362. [NTU example 29](https://tdr.lib.ntu.edu.tw/bitstream/123456789/3870/1/ntu-105-1.pdf#page=124) restores 咎 (*jiù*, trouble) on H16846. [Zuo, p. 20](https://chinese.thu.edu.tw/upload/newspaper_upload/33/03-%E5%B7%A6%E5%AE%B6%E7%B6%B8.pdf#page=20) distinguishes an adverse royal use from a verb used with prey in a different corpus. No ancestor or spirit is named here.

The first grammar run included four parallel endings in training. A new run excluded every family with 曰有 (*yuē yǒu*, “said there would be”). Its exact spelling score on the six endings was one of six with nearby words, two without neighboring passages and three with only their broad categories. The model groups 求 with harm for its auxiliary task. That category is an assumption and provides no independent evidence about meaning. The forecasts come from six records in five source groups.

## Checks on known signs

| Test | Result | Limitation |
| --- | --- | --- |
| Enclosed figure, grouped folds | 67 / 69 | Earlier masks gave 38. The working shapes were marked after earlier errors. |
| Five kinds of heads and eyes | 181 / 216 | Heads were delimited manually. |
| Real net labels in a wide search | 8 / 17 | Only one of seven local 罝 (*jū*) labels ranked first. |
| Animal and forecast image comparison | 871 / 965 | Eight groups, including a broad remainder group, with related views kept together |
| Pig signs, one rubbing per example | 203 / 219 | Another 22 images were called pig forms incorrectly. |
| 求 signs, one rubbing per example | 88 / 100 | Two were confused with the pig family. |
| Grammar, correct word | 9,773 / 24,424 | Includes 8,911 of 22,374 with a previously unseen masked input. |
| Pursue between go and pig, other hunting verbs hidden | 3 / 3 | None of 50 other continuations of “go” prompted the same word. |
| Same test, hide the pig too | 0 / 3 | The animal drives the strongest interpretation. |
| Catch after “have”, formula excluded | 0 / 9 | No reliable automatic completion for this phrase. |

The RTX 5070 Ti trained the local models. The last general image run used 39,603 pairs before the specialist cross-validation. The final language run used 51,963 positions. An earlier split with a pursuit example was rejected. Catalogue readings informed follow-up challenges after the initial proposals. No published transcription replaced a training label.

The new reader compares 318 positions across 60 passages in 54 records. In 57 positions the proposed Traditional Chinese label differs from the archive. That includes ordinary spelling conventions and restorations. There are nine ranked cases, 26 new phrase entries and 1,046 entries in total. Search keeps the earlier 網鹿 (*wǎng lù*, net deer) proposal accessible alongside the new comparison. The 17,150 archive rows retain their ranking. Global reading order is unchanged.

## What would settle this?

An independent animal other than milu after the same two-hooked net would help test a broad verb. Another copy of the same join adds no evidence. A complete forecast on a different hunting bone with the lower right intact could distinguish a pig from the warning. None of these readings qualifies as a new decipherment.
