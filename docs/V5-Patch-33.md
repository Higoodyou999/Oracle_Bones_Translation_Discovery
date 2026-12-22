[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-33.json)

# What is the closest written character?

**V5.6.1** · Eleven comparisons across 36 objects

The most useful result is a pair of questions on **H575**. Both propose an action for 黃奭 (*Huáng Shì*) on the coming 戊戌 (*Wùxū*) day. The second adds 勿 (*wù*, do not). This tells us where the action goes. [Entry 075 in the Yin Ruins concordance, figure 61](https://www.unicode.org/irg/docs/n2107r2-UK_2015_sub_evidence.pdf#page=23) shows the same pairing under a rare written form, **𰒮** (U+304AE). Its pronunciation and the details of the rite remain open.

## Three different kinds of match

| Evidence | Proposed reading | How far it goes |
| --- | --- | --- |
| H575 and H1448 | 𰒮, a graph with 戍 and 束 side by side | The published parallel supports a written form at H575. Reusing it before 大甲 (*Dà Jiǎ*) on H1448 is a new comparison to check. |
| H33114 | 亞畢 (*Yà Bì*) | The title 亞 (*yà*) and a specialized classifier point to a designation. [Zhang Yuwei, example 141](https://ccsndb.ncl.edu.tw/nclccs/pdf/01_040_003_01_05.pdf#page=15) prints the same reading. Other people may have held the same title. |
| H970 and HD180 | 黃 (*huáng*) | The first question concerns 黃尹 (*Huáng Yǐn*). On [HD180.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=208) it describes a jade disc, 黃璧 (*huáng bì*). The following word changes the translation. |

On H575 the component model favored 戌 (*xū*) with 東 (*dōng*). The printed form has 戍 (*shù*) beside 束 (*shù*). The model had no independent 束 class. Its two guesses helped locate a comparison. They did not produce the printed character. H1450 has a simpler 束 before the same recipient as H1448. A shared recipient is insufficient to equate two rites.

## Four comparisons to keep open

* **H15816.** Could the mark indicate a wine rite, 莤 (*sù*), or something related to an offering of food, 餗 (*sù*)? The drawing comparison favored 𩱫. The [illustrated analysis of H15816 and H15818, pp. 87–89](https://scholars.hkbu.edu.hk/ws/portalfiles/portal/55053724/OA-0565.pdf#page=97) discusses the wine reading and its difficulties. A modern homophone offers little evidence about Shang speech.
* **H12665.** The graph 𪾏 has a vessel over a dish. [卣雨 (*yǒu yǔ*) and 延雨 (*yán yǔ*)](https://case.ntu.edu.tw/blog/?p=42796) describe rain in terms of duration. A comparison chosen after checking an index, H15460, moved 𪾏 from rank 41 to first for the group. No individual example cleared the rule. With the negative construction withheld, the duration model missed all seven known parallels. Keep the word open.
* **H10730.** The drawing search suggests 䍡 (*lù* in the later dictionary). The [net and deer interpretation of H10756, p. 20](https://www.ecsponline.com/yz/BC0B73447DF094F0A944A8EB9D7088235000.pdf#page=30) motivates 網鹿 (*wǎng lù*, net deer). A catch could fit other examples. Twelve reference images all come from one editorial source.
* **H30073.** Under 雨 (*yǔ*, rain) the mark resembles 㞢 more than it resembles the dancer on H30041. The whole-sign model favors 雩 (*yú*). Compare [the different forms of 雩](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E9%9B%A9). Even the much later spelling [䨖 (*jì*)](https://dict.variants.moe.edu.tw/dictView.jsp?ID=49575) has similar parts. There is no secure basis to translate H30073 as a clearing sky.

## Did the words help?

We trained on paired drawings and rubbings. We masked the sign in its sentence and learned which contexts resemble one another. The direct comparison uses 974 possible written labels. In the main test the target spellings were withheld from fitting. Other objects supply labeled reference images. We kept linked sources together. Each row counts positions, with the locations and neighboring text supplied.

| Test | Images alone | Images and context | Top five with context | Fixed | Lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main test, 160 spellings | 346 / 518 | 360 / 518 | 449 / 518 | 19 | 5 |
| Unfamiliar wording, part of the main test | 311 / 459 | 324 / 459 | 400 / 459 | 18 | 5 |
| Separate comparison panel | 209 / 270 | 217 / 270 | 253 / 270 | 10 | 2 |

Context alone placed the correct label first only four times in the main test. After randomly reassigning contexts of similar lengths, none of 2,000 trials reached 360 correct. Resampling the 492 linked object groups 10,000 times gave a 95% interval from +0.96 to +4.63 percentage points for the gain. These numbers measure recovery of known written labels. They cannot establish the historical reading of an unknown sign.

The part model placed both signs first in either order in 146 of 321 known pairs. It separated 21 of 667 single signs incorrectly. The specialist recovered 畢 on 76 of 82 known examples and assigned it to eight of 859 difficult outside examples. The broader reference drawings can share editorial sources with the archive, so agreement with them is corroboration of shape only.

## What appears in the reader

The new comparison page has 41 positions in 39 passages. The reader displays a proposed written form at 20 positions and keeps □ at 21. Every position includes a comparison, a translation in Traditional Chinese, Mandarin pinyin and a working English interpretation. Fourteen new literal phrases bring the dictionary to 378. Candidate substitutions never contribute to literal occurrence counts.

None of the 41 positions passed the general model’s automatic threshold. A documented reading or a specific comparison motivates each draft. Documented forms stay separate from the search for undeciphered signs. The archive preserves all 17,150 ranks, image order, earlier wording and original labels. **No new word is claimed as deciphered.**
