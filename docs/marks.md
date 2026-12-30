# One sign or two

[Project Oracle](../README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 63](../notebooks/63-marks.ipynb) · [Counts](../results/V7.1.json) · [Earlier study](bronze.md)

A small box sits below a crossed shape on H32673. An ancient writer could have used the box as part of the sign, as a second word, or as the end of an adjacent vertical line. The alternatives produce different sentences. Our first test was to check how often we can tell them apart when we know the answer.

**Two findings matter for reading.** A rubbing can obscure a useful distinction in a clear drawing. And the right half of a sign can resemble a familiar character even when earlier scholars analyze it differently. Both problems appeared in the same experiment. The two case studies below explain why we kept the original gaps.

![Both components recovered in 181 drawings, 118 paired views and 64 rubbings out of 701](../results/V7.1-views.svg)

## Evidence at a glance

| Passage | A cautious modern rendering | Decision |
| --- | --- | --- |
| H32673 · ritual | 為父丁行祭 (*wèi Fù Dīng xíng jì*, perform a rite for Father Ding) | An interpretation of the setting. The precise action and number of words remain unresolved. |
| H32742 · libation | 祼禮與一牢 (*guànlǐ yǔ yī láo*, libation and a sacrificial unit) | The intervening graph remains a gap. |
| H35757 · ten-day inquiry | 王在接下來十日內能否平安 (*Wáng zài jiēxiàlái shí rì nèi néngfǒu píng’ān*, whether the king would be safe over the coming ten days) | A paraphrase of the question. Published parallels exclude it from the discovery ranks. |

Pinyin gives modern Mandarin pronunciations. The square □ marks a source position whose exact value is open. In all three rows, the modern interpretation covers a phrase. We have **no confirmed new sign-to-word translation** in this release.

## The small box on H32673

Two questions address 父丁 (*Fù Dīng*, Father Ding). On H32668 the action before 于父丁 (*yú Fù Dīng*, for Father Ding) is 歲 (*suì*, a sacrificial rite in this context). H32674 has 尞 (*liáo*, burn an offering) before the same recipient. Both verbs are plausible from grammar. The corresponding graph on H32673 differs from an attested 歲 on H32645.

We forced the image model to return two written elements. The first pair was 尞丁 (*liáo dīng*) on five of nine objects. Only H30311, H30940 and H32645 passed the exploratory image filter. H30311 has a conflicting single-sign judgment. The other tests are equally important.

| Plate | Drawing, if split | Rubbing, if split | Language models adding 丁 (*dīng*) after a proposed 尞 (*liáo*) |
| --- | --- | --- | --- |
| H32673 | 尞丁 (*liáo dīng*) | 尞日 (*liáo rì*) | 0 of 3 |
| H32742 | 尞丁 (*liáo dīng*) | 尞己 (*liáo jǐ*) | 1 of 3 |
| H32645 | 尞丁 (*liáo dīng*) | 尞丁 (*liáo dīng*) | 0 of 3 |
| H30692 | No retained agreement | No retained agreement | 0 of 3 |

Only these four contexts had both immediate neighbors and enough additional legible signs. The language votes come from three random initializations of one method. They are correlated. Too few independently held examples of the proposed pair survived to validate a restoration. On H32673 a separate 父丁 already names the ancestor. On H30937 and H30981 the catalogue places a lower 丁 outside the line. Importing that sign would assume the disputed boundary.

### A comparison on metal

The [Freer vessel F1930.54a–b](https://asia-archive.si.edu/object/F1930.54a-b/) provides a useful contrast within a single hand. In the local sign count for J9901, the first of four 寮 (*liáo*, officials or colleagues) occupies position 23. Two hollow marks belong to that sign. A separate filled 丁 begins the day name 丁亥 (*Dīnghài*) at position 24. The vessel also names Father Ding three times. Compare the published explanations of [寮](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%AF%AE) and [尞](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%B0%9E).

The oracle form has one enclosure and lacks the same roof. One Western Zhou vessel offers a contrast between an internal mark and a separate word. It gives no independent Shang example of the disputed ritual. We used the photograph and both impressions as views of that single object.

## A question and a forecast

We found 112 examples of the H35757 sign family on 55 catalogue plates. We reduced these to 27 linked groups for testing. Of these positions, 77 follow 旬亡 (*xún wú*, ten days without) on 38 plates in 12 groups. Repetition strengthens the broad reading of an inquiry about danger. It gives little leverage over the exact word.

H16846 and H16937 preserve an important contrast. An inquiry about the coming ten days precedes 王占曰 (*wáng zhān yuē*, the king interpreted and said). The forecast has a separately written 㞢求 (*yǒu qiú*), possibly indicating trouble. In the archive, 求 (*qiú*) follows 㞢 (*yǒu*) 27 times in 25 groups. Only one incomplete occurrence follows 亡 (*wú*) directly. Substituting the forecast into the question would lose the distinction between the charge and the royal interpretation.

H16846, H16937 and H35757 share **one testing group**. We intentionally keep linked records together to limit leakage. A link in this index does not prove that three catalogue entries physically belong to a single artifact.

### How a tempting match failed

The initial visual scan associated the right side of the target with 求. We repeated the experiment excluding that sign and rival labels from model fitting. The query had to retrieve known references on other linked objects. The following are counts of positions, with multiple views of a position scored together.

| Requirement | Positions | Plates | Linked groups |
| --- | ---: | ---: | ---: |
| The right half ranked 求 first among 343 choices | 38 | 28 | 12 |
| Both images and the pooled result agreed at that cut | 13 | 12 | 4 |
| The same three results agreed there and the pooled result survived reference removal | 11 | 10 | 4 |
| All three results agreed at each of three cuts | 1 | 1 | 1 |
| All cuts and the reference test passed | 0 | 0 | 0 |

The fourth row is a separate check from the third. H35757 survives the small shifts in the cut. Remove H19398 and its rank for 求 falls to second. Omitting the weak rubbing reference H16962 removes 22 of the original 38 wins. The left part and the intended word remain unresolved.

### Two readings already in print

After the initial retrieval, we checked the literature. [Shan Yuchen, page 4](https://www.ctwx.tsinghua.edu.cn/__local/0/21/0F/D15DBAE56EA0B0E715497FD9358_ACD7FFEB_7CFCD.pdf?e=.pdf#page=4) discusses Song Huaqiang’s analysis of a figure on the right as 犬 (*quǎn*, dog), with a reading 戾 (*lì*, harm or calamity here). The paper cites H35399, H35435 and H35706. The first two are present in this local family. There are three occurrences on H35399, so we do not assign the printed figure to a particular one. [Liu Zhao, examples 1 and 2](https://www.fdgwz.org.cn/Web/Show/2093) prints 憂 (*yōu*, trouble or concern) on H36935 and H36875. Neither passage directly transcribes H35757.

We examined both small archive drawings after first checking their known neighbors. Nine of eleven known positions ranked first and ten reached the top five. Both instances of 亡 were errors. At the disputed positions, the H35757 family ranked first in 224 of 225 variations for H36875 and 40 of 225 for H36935. Each set is nine crop settings crossed with 25 reference selections on **one drawing**. These are sensitivity measurements. They supply no additional object count and the weaker drawing fails the preset 70% stability check.

The canine analysis prompted a separate test on unseen whole signs. Among two choices the model distinguished 犬 and 求 correctly 29 times in 32. With 343 possible answers its score fell to 11 of 32. It preferred 求 to 犬 on 95 of 112 right halves. We had one known joined example containing 犬 and none containing 求. The model has no demonstrated ability to recognize these elements within this kind of compound. It cannot adjudicate between the published readings.

### Limits of a sound comparison

Our conservative index of the [Baxter–Sagart reconstructions](https://sites.lsa.umich.edu/ocbaxtersagart/) groups 求 (*qiú*), 咎 (*jiù*, trouble) and 憂 (*yōu*) under one simplified core final. 戾 (*lì*) and 禍 (*huò*) fall under different finals. Shan’s historical argument about those two forms goes beyond this coarse comparison. Pooled finals discard distinctions, and a proposed component could supply meaning alone. We found no independent sound-bearing component. The comparison contributes no vote for a particular translation.

## Tests on known answers

We trained 21 local models on an RTX 5070 Ti, with three seeds for each of seven conditions. Catalogue spellings stand in for known labels. The steps and seeds are in the [measurement file](../results/V7.1.json). Tests of an unfamiliar spelling, a missing neighbor and a complete image answer separate questions. We kept held groups apart within each experiment and completed the corresponding known test before scoring the disputed forms. Follow-ups on earlier results remain exploratory.

**Sign boundaries.** In 29,139 reserved windows from 1,560 linked groups, average recall across three catalogue classes rose from 75.5% to 79.9%. The new model recovered 283 cases and lost 203. Single signs dominate the sample. Among the 5,747 windows with withheld readings, the net change was a loss of one. Of 469 single forms with internal gaps, even the two-model agreement rule split 30. The error rate exceeds the 5% ceiling, so the reader preserves the original boundaries.

**Image search.** The main held set includes 791 known joins, of which 701 contain at least one component withheld as a training label. A reference library of 2,001 signs on different groups covers both answers in 605 of the 701. The model could shift the cut and use either order. It recovered at least one component 445 times and both 118 times. The corresponding fixed-center score was 81. Changing the training alone, with the movable cut enabled in both arms, moved the score from 113 to 118. The 95% interval for this smaller change includes zero.

**Selective predictions.** In 49 cases the image views agreed strongly enough to keep a pair. Only 29 were right. In a separate run with the true labels removed, 29 wrong pairs still passed among 701 cases. Those two counts refer to different runs. Even on the known joined forms, the method recovered 丁 only 16 times in 173 encounters, against 56 of 67 for 辛 (*xīn*). The latter sign does not justify confidence about the former.

**Grammar.** We used 35,044 training frames from 3,499 linked groups. We compared a sentence with a missing sign against a different intact sentence matched on its predecessor and the proposed insertion. The adjacent pair was absent from training. The model chose the correct sentence in 1,477 of 1,905 pairs, dropping to 1,254 with nearby cues hidden. A one-pair-per-group check recovered 156 of 197. Asked to accept or reject a supplied candidate separately, it restored 408 omissions and inserted 28 unnecessary signs in 1,905 intact controls. This test supplies the proposed word. Free prediction is harder.

## Sources and access

The [1914 collection](https://commons.wikimedia.org/wiki/File%3ASSID-13354711_%E6%AE%B7%E5%A2%9F%E6%9B%B8%E5%A5%91%E8%8F%81%E8%8F%AF.pdf) supplies early impressions on scan pages 5 and 13. The [National Museum of China](https://www.chnmuseum.cn/zp/zpml/201812/t20181218_26025.shtml) helps separate the two questions on H6057. A [study of linked pieces](https://journals.ncl.edu.tw/files/current_chinese_studies/01_043_003_01_05.pdf#page=33) supports the conservative comparison of H137 with H7990 and H16890. On H137, the inner stroke changes direction. On H6057, an obstruction disqualifies two display windows. The 23 first-place recoveries across 34 windows are repeated views of 12 positions on two objects.

- The Smithsonian supplied [impression 1](https://commons.wikimedia.org/wiki/File:FS-F1930.54a-b_rubbing1_%28Smithsonian_Institution%29.tif) and [impression 2](https://commons.wikimedia.org/wiki/File:FS-F1930.54a-b_rubbing2_%28Smithsonian_Institution%29.tif) of Freer F1930.54a–b, purchased through the Charles Lang Freer Endowment.
- Gary Todd photographed the [vessel interior](https://commons.wikimedia.org/wiki/File:11th-10th_Cent._BC_Early_Western_Zhou_Bronze_Fangyi_Lid_with_187_Characters,_Luoyang_01c.jpg) and museum displays of [H6057](https://commons.wikimedia.org/wiki/File:Shang_Oracle_Bone_%28Museum_Photo%29_%2831997744448%29.jpg) and [H137](https://commons.wikimedia.org/wiki/File:Shang_Oracle_Bone_%28Museum_Photo%29_%2830929833037%29.jpg). The display photographs are secondary views.
- The five retained CC0 originals occupy 129,747,026 bytes. We discarded 214,098,598 bytes of temporary downloads after recording the sources. Five new images represent three existing comparison objects and add no independent oracle witness.

Original images, crops, checkpoints and the underlying transcriptions remain local. The public materials provide aggregate observations, checks for the decision rules and an executable notebook. The source links above are for inspecting the evidence independently. No model takes the scholarly glosses as labels for these target positions.

## Reproducing the analysis

Run the following from the repository root with Python 3.10 or newer.

```sh
python -B tools/marks.py
python -B tools/check.py
```

Run [Notebook 63](../notebooks/63-marks.ipynb) in order for the worked examples. Each compressed row contains a number of cases, both correct, gains, losses and the number of units with that pattern. The object and spelling panels summarize the same trials. The original intervals came from 3,999 draws of linked groups in the archive. The public resampling uses a separate standard-library generator and the anonymous counts, so the endpoints can differ slightly. The repository tests check byte-for-byte chart regeneration, arithmetic constraints and deliberate false-positive examples. They cannot rerun the private image models.
