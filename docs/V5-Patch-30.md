# Tonight or this month?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-30.json)

**V5 Patch 30** · Reading time expressions on oracle bones

On **H12538**, a crescent appears twice in eight signs. Our catalogue gives both the same reading, 夕 (*xī*, evening). Look at the word before each mark.

| Where it appears | Reading | What it contributes |
| --- | --- | --- |
| In the question about rain | 今夕 · *jīn xī* | Tonight |
| At the end, after three | 三月 · *sān yuè* | The third month of the calendar |

> **三月。今晚是否無雨？**<br>
> *Sān yuè. Jīnwǎn shìfǒu wú yǔ?*<br>
> Third month. Will tonight pass without rain?

This is a working paraphrase. We put the date first in English and modern Chinese. [Tianyitang, entry 39546](https://eoracle.asia/), reads the two marks as evening and month in that order. The date gives no year, and the question gives no answer.

## Why the words on either side matter

The early forms of [月 (*yuè*) and 夕 (*xī*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%9C%88&sub=1) overlap. A dot inside the crescent is an unreliable guide. [Chen Mengjia’s discussion of 今 (*jīn*)](https://www.ritsumei.ac.jp/file.jsp?research%2Fshirakawa%2Ffile%2F8-11.pdf=#page=10) offers a way to distinguish an evening from a numbered month.

- **H12202** asks whether it will stay dry. The newer recognizer changed 夕 to 月, earning a point against the local catalogue. Yet [entry 30188](https://eoracle.asia/) favors 今夕, “tonight.” A different bone, [H10389 in Luo Wei’s comparison 4](https://www.ctwx.tsinghua.edu.cn/__local/E/12/7D/724CF26AAA4D2910068EC4329D7_60C4A2EC_D8607.pdf?e=.pdf#page=2), contrasts daytime and evening rain.
- **H12507** inserts a small 二 (*èr*, two) between 今 and the crescent. The question becomes **今二月** (*jīn èr yuè*), “this second month.” [Entry 18205](https://eoracle.asia/) supports the month reading. The number changes the time span of the question.
- **H3937 and H3938** name different days of a fifth month. Both ask whether the evening will pass safely. [Academia Sinica’s Jia 0959](https://museum.sinica.edu.tw/collection/7/item/1214/) offers a parallel with repeated evening inquiries. We retain the general sense of trouble and leave the choice between 禍 (*huò*) and 憂 (*yōu*) open across records.

Of 11 bones with both time expressions, the comparison transcription supports both readings on nine. It omits one of the positions on **H20802** and **H29933**. The reader marks those two readings as tentative. Different transcriptions of one bone count as a single physical witness.

## Testing the clues separately

We hid the preceding word and the modern reading of the crescent. Could a model recover whether the preceding word was 今 or a number? We trained on 529 positions from 471 objects and kept whole objects together. The test covered 194 positions on 172 other objects. The image model saw the crescent itself. The text model saw the surrounding words with both clues removed.

| Input | All 194 | 91 away from line endings | 43 of those with new word patterns | 20 separate cases with 今 and a number |
| --- | ---: | ---: | ---: | ---: |
| Guess by line ending | 180 | 77 | 31 | 1 |
| Crescent image | 127 | 65 | 28 | 6 |
| Surrounding words | 191 | 88 | 40 | 11 |
| Both | 191 | 88 | 40 | 10 |

The 91 positions away from the end were the main test. The combined model recovered 76 of 77 instances of 今 and 12 of 14 numbers. Giving each group equal weight yields **92.2%**. On the 11 paired bones, it recovered both cues on all 11. Context alone got ten pairs, the image alone four. The task measures a neighboring word. It cannot establish a historical reading by itself.

**What if we can see the preceding sign?** A second model used a supplied image box to read the exact word or number. On separate controls, the rubbing alone gave 721 of 835 correct. Adding the drawing raised this to 803 and reduced false time cues from 38 to 24 among 962 other signs. On the 20 difficult examples above, the paired model read 19 numbers correctly, including all 15 it accepted with high confidence. It missed 五 (*wǔ*, five) on H2662. We knew these cases were difficult when designing this follow-up.

## What follows seven pigs?

On **H22356**, the two transcriptions disagree about where 四 (*sì*, four) belongs.

| Reading order | What follows 七豕 (*qī shǐ*, seven pigs) |
| --- | --- |
| Local record | □ 月 四 · the open sign immediately precedes the month sign |
| [Entry 63304](https://eoracle.asia/) | □ 四月 · a possible fourth-month date follows the open sign |

The second order weakens the case for treating the open sign as a number. The entry codes it **B004**. [Ishikawa, section 8](https://www.ritsumei.ac.jp/acd/cg/lt/rb/679/679PDF/ishikawa.pdf#page=10), discusses a join with H22030 and the position of counts. Our local image contains H22356. The join matters before we can assign a grammatical role.

The paired images most resembled **令** (*lìng*, to command). Their similarity score was 0.507 against a required 0.680. The lead over the next choice was 0.097 against a required 0.176. The rubbing alone narrowly favored **邑** (*yì*). **We left the sign open.**

The comparison used 132 sign types withheld from training, each with four reference objects. It picked 3,790 of 4,584 known examples correctly, including 52 of 55 examples of 令. Of 1,292 readings above both thresholds, 1,275 were correct. After we removed the true answer, the model still accepted 119 readings in 4,584 trials, exceeding the 2% ceiling. This failure matters when the right word may be absent from the reference set.

## Reading whole rubbings

Changing only the recognizer kept every predicted box and link fixed. A separate trial also changed the layout. The baselines differ between sets. The 555 objects were held out of whole-page model development, although some appeared in earlier character studies.

| Set and measure | Baseline | New labels only | Layout trial with new labels |
| --- | ---: | ---: | ---: |
| **964 screened** · correct labels of 8,408 | 6,096 | 6,307 | 6,338 |
| Exact sequences of 1,509 | 303 | 350 | 348 |
| Correct links | 4,892 | 4,892 | 4,975 |
| Extra splits / cross-passage links | 228 / 96 | 228 / 96 | 242 / 89 |
| **555 held out** · correct labels of 4,881 | 2,595 | 2,829 | 2,835 |
| Exact sequences of 959 | 31 | 39 | 39 |
| Correct links | 2,869 | 2,869 | 2,885 |
| Extra splits / cross-passage links | 303 / 88 | 303 / 88 | 308 / 88 |

Compared with the earlier label trial in **V5 Patch 27**, the newer one recovered 19 exact sequences and lost seven on the 964 rubbings. On the 555, it recovered nine and lost one against the first whole-page model. **Exact** here means every scored sign in the right order. The scoring can skip gaps.

We also counted only lines where every position was present, uniquely ordered and in the 500-sign vocabulary. On the screened set, 463 of 1,624 multi-sign lines qualified and correct readings rose from 157 to 179. On the held-out set, 148 of 1,032 qualified and correct readings rose from 16 to 22. Of 32 eligible HD lines, 20 still lacked a box, six had an order error and six had a wrong label.

On 40 dense pages of the 555, a second detection pass recovered 57 signs and lost 14. Extra boxes fell by 51. The five additional splits bought no further exact sequences. Another experiment delayed the choice between overlapping boxes. On 748 reserve objects, 12 more matches cost 13 extra boxes. **The default reading order stays unchanged.**

## In the reader

The local reader ranks **14 comparisons** covering 37 positions in 28 passages on 24 bones. Twenty reviewed readings differ from the local labels. Each case preserves the source transcription and the earlier draft. The 17,150 archive ranks stay fixed so that a stronger case for one word cannot silently raise the whole passage.

The phrase dictionary adds 16 expressions and revisits ten entries. For example, **今夕奏舞** (*jīn xī zòu wǔ*, perform a dance tonight) is a working reading of H12820. The archive spells the second sign 月. The dictionary links to this passage while keeping the count of exact matches at zero. The relationship between the dance and the mention of rain remains uncertain.

See the [measurements](../results/V5-Patch-30.json) and the [source guide](sources.md) for the remaining tests and references.
