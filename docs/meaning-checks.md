# One sign, two meanings

[Research guide](README.md) · [Notebook 24](../notebooks/24-meaning-checks.ipynb) · [Measurements](../results/V6-meaning-checks.json) · [Patch notes](../CHANGELOG.md)

**祀 (*sì*) counts a year on H35368.** The reader previously gave a generic ritual gloss. The same character means to perform a rite in other passages. This distinction already appears in [CUHK’s character dictionary](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%A5%80). Recognizing an established meaning in its proper context is a correction. Our discovery goal is a modern Chinese translation for an attested use that has no established one.

## A count and an offering

The archive has 14 primary uses of 祀 across 13 plates. The reader now separates the proposed interpretation from the inherited transcription.

| Source | Local clue | Reading in modern Chinese |
| --- | --- | --- |
| H35368 | 在六月王廿祀 (*zài liùyuè wáng niàn sì*) | 在位第二十年的六月 (*zàiwèi dì èrshí nián de liùyuè*), the sixth month of the king’s twentieth year. The ruler’s identity stays open. |
| H14551 and H14851 | 祀于河 (*sì yú hé*) | 祭祀河神 (*jìsì héshén*), make an offering to the River. The [published transcriptions](https://wxs.swu.edu.cn/__local/F/08/40/B998A2061253CBB323CDCA4DF28_96B82324_BA3F7.pdf?e=.pdf#page=3) give a recipient. |
| H29714 | A count of twenty on one line and ten on another | Possibly 年 (*nián*, year). A [chronological study](https://www.zywhyj.cn/Uploads/PdfFile/2022-01-20/61e8cc6c59ec6.pdf#page=5) supports a year count, but this fragment lacks the full royal dating sequence. |

The reader revised 18 passage explanations, including 13 involving 祀. It also restored the distinction between 逐鹿 (*zhú lù*, pursue deer) and 獲一鹿 (*huò yī lù*, catch one deer) on HD259. We kept the original images, labels and ranking scores. A local editorial correction earns no points for model accuracy.

## An image can give two plausible answers

On H32661 the model divided 祀 into the shapes 示 (*shì*) and 巳 (*sì*). The full sign was unavailable in its list of 329 answers. A similar division of 逐 (*zhú*, pursue) yielded 止 (*zhǐ*) and 豕 (*shǐ*, pig). On HD259 the accompanying words indicate a deer. The animal inside a character need not be the animal named in the sentence. Compare the [history of 逐](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E9%80%90) and [Schwartz, HYZ 259.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=268).

Some divisions help. On H32113 a title written in one box has a parallel in two. We tested a restricted rule that can split a one-label answer. The rule followed earlier exploratory tests. On a separate panel of 2,072 known examples from 117 withheld groups, it corrected four labels. Another eight changed answers were still wrong. The complete title 父丁 (*Fù Dīng*) was recovered in only two of seven cases from six groups.

In the wider test we kept one example per complete label and source group. The score requires the correct number and set of labels in either order. The 20,774 examples include 9,562 already examined in earlier panels.

| Source annotation | Whole image | Selective split | Examples |
| --- | ---: | ---: | ---: |
| Single label | 17,163 | 17,159 | 20,015 |
| Two labels | 235 | 279 | 665 |
| Three labels | 28 | 28 | 94 |
| All | 17,426 | 17,466 | 20,774 |

**Unanimous errors matter.** For 418 of the 1,143 single labels outside the vocabulary, the rubbing, drawing and their average selected the same incorrect answer. The two images represent one source.

## Surface damage and training

We inspected 99 additional candidate margin errors on 93 passages and flagged them in the reader. Some are genuine pale strokes. A wider sensitivity screen removed 445 fitting boxes and 338 neighboring pairs. Another run removed the same number at random for each label. Both runs trained on 24,553 original boxes and 11,162 adjacent pairs using the RTX 5070 Ti.

Of 20,462 common evaluation positions, the screened run recovered 17,246 complete labels against 17,267 with random exclusions. It gained 20 on two-label examples and lost 41 on single labels. Among 264 held pairs the match count rose from 35 to 48. Resampling the 2,693 source groups 4,000 times gave a descriptive 95% interval for the overall difference of −0.30 to +0.09 percentage points. An overall gain is unproven. These examples were already under study. The comparison cannot substitute for a new corpus.

## A doubtful label enters the grammar model

The 1,935 targets used for the final grammar model included just one 祀. A dictionary assigned the uncertain count on H29714 to rites. To isolate that influence we disabled the target and removed the word and category from neighboring passages. We separately tested the margin warnings. This is a sensitivity analysis of a previously studied model.

| Test of 13 broad roles | Dictionary categories / 1,826 | Uses checked against an edition / 39 | Ritual actions / 15 |
| --- | ---: | ---: | ---: |
| Original information | 608 | 9 | 2 |
| Hide 祀 | 609 | 9 | 2 |
| Hide possible edge errors | 595 | 7 | 2 |
| Hide both | 595 | 7 | 2 |
| Hide both and all neighboring role hints | 588 | 9 | 3 |

Agreement with a dictionary on 38 held spellings from 532 groups is different from reading a particular passage. For the second test we compared 卯 (*mǎo*), 伐 (*fá*) and 來 (*lái*) in 13 linked groups against an edition. Both tests used known signs before open positions. The 15 ritual actions are a subset of the 39 uses. Other earlier studies with different role inventories and targets should be read separately.

Hiding 祀 changed 26 proxy decisions, gaining three and losing two. Ritual predictions that disagreed with the proxy fell from 89 to 84. The joint screen lost 伐 (*fá*) as 進攻 (*jìngōng*, attack) twice. Holding weights fixed isolated a change in neighboring clues on HD237. Refitting led to the change on HD449. These records describe the same campaign and share one source group. Compare [HYZ 237.6](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=248) and [HYZ 449.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=369). Only one of seven internally stable predictions agreed with the edition in the original run.

## New words

No new translation was verified. The 1,914 unassigned positions include missing catalogue entries and damaged material. Of 459 with longer contexts, 343 remained eligible. Among them 57 positions retained a role through all five variations. They represented 25 catalogue codes and 29 combinations of code and role. Twenty-five combinations had only one supporting source group, three had two and one had three. These are upper bounds. A shared catalogue code may include different shapes.

The strongest recurrence was 旬亡□ (*xún wú □*). [CUHK documents the negative use of 亡](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E4%BA%A1). The visible part permits 十天內沒有□ (*shí tiān nèi méiyǒu □*), “there will be no □ in the ten-day period.” Twenty consistent cases on 12 plates reduced to three groups. They all shared a formula. A broad label such as “outcome” cannot select 禍 (*huò*, calamity), 憂 (*yōu*, worry) or an alternative. A separate offering sign had 42 eligible positions in 31 groups and no position passed the full consistency check.

The [notebook](../notebooks/24-meaning-checks.ipynb) reproduces counts and comparisons. The public repository contains aggregate data and citations. Original images, private annotations and model weights stay in the archive.
