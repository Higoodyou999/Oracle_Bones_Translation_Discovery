# When the answer is missing

[Notebook 40](../notebooks/40-missing-answers.ipynb) · [Measurements](../results/V6-missing-answers.json) · [Checks](../tools/missing_answers.py) · [Patch notes](../CHANGELOG.md)

**Three models can agree on a replacement even when the right word is unavailable.** On 432 masked positions, the three language models chose the same incorrect spelling 104 times after we removed the actual answer. A stricter comparison against rubbings and drawings caught those cases. It also passed over many correct answers.

This matters for H22698. A food offering, 𩛥 (*zài*), is a [previously published possibility](V5-Patch-16.md). The local training set contained no target with that spelling. The first language choice shifted from 祭 (*jì*, make an offering) to 祼 (*guàn*, offer a libation). Neither result tests the missing word.

## Two catalogue problems

Two apparent mistakes in the first image and text comparison turned out to be useful warnings. Both positions carried the local label 御 (*yù*, among other uses a protective rite).

- On **H24292**, 丙午 (*bǐngwǔ*) is a day. The sign ends the date immediately before 卜 (*bǔ*, divine). The [Palace Museum transcription on p. 80](https://img.dpm.org.cn/Uploads/File/2018/06/04/u5b14f2ad921d4.pdf#page=8) supports 午 (*wǔ*).
- On **H32051**, a separate count follows the preceding thirty. The upright sign in 十牢 (*shí láo*) means ten. [Ryu Dong Choon, example 64](https://journal.kci.go.kr/ksclc/archive/articlePdf?artiId=ART003178863#page=23) separates the two quantities.

We set aside 76 instances of two suspect forms on 75 plates. Only two of these positions received new reading notes in this check. The text training set lost 34 suspect targets and another 178 rows from the same lines. Removing a target alone can leave it in the next sign’s clues. We preserved every original reading and supplied no corrections to the models. The image encoders had learned from none of these crops. We removed five examples from their reference set.

## A matched comparison

The earlier test used 445 positions. The new test uses the 432 unaffected ones from 363 linked groups. Of the 13 held aside, one had been a correct strict match. Both errors under the original five-choice rule were in this set, as was the only false strict match when the answer was missing. Their removal cannot be counted as a model improvement.

| Rule on the same 432 positions | Earlier correct | Revised correct | Lost | Gained |
| --- | ---: | ---: | ---: | ---: |
| First text choice | 96 | 107 | 11 | 22 |
| First five text choices include the label | 203 | 204 | 18 | 19 |
| First text choice and both views agree | 74 | 81 | 8 | 15 |
| Image choice within the first five text choices | 148 | 144 | 15 | 11 |

The strict rule retained 66 correct matches from the first run, added 15 and lost eight. It left 351 positions open. The broader review rule also accepted one incorrect word. Resampling linked source groups 12,000 times gave a 95% interval from −0.47 to +3.81 percentage points for the strict change. The difference could be zero. Earlier errors prompted the study, and training draws and vocabulary changed with the exclusions.

## Making a word unavailable

Each example hides one written sign. Up to eight characters on either side supply the text. The correct spelling cannot occur elsewhere on the same line. Fitting, calibration and test sources stay separate, including linked views. These 16 written spellings occur in offering contexts, but the controls have no sense annotation.

1. Train three text models from scratch using position, convolution and attention. The revised set contains 23,108 training positions and 803 answer labels. Use the average output scores to rank answers.
2. Hide the correct output only at ranking time. The networks have still seen it during training.
3. For each spelling, train three fresh models. Omit all targets with that spelling and remove it from every neighboring clue before building the vocabulary. These two ways of withholding the answer changed the substitute in **187 of 432** positions.
4. Compare the masked position against 7,293 image references covering 806 labels. The three visual encoders learned from 10,786 separate training examples with the tested label families excluded. For the missing-answer check also remove the target family from the references. Require the top drawing, rubbing and combined image choices to agree with the first text choice, with at least three supporting reference groups. The image rankings are correlated.

## Different vocabulary

We ran the same check on 959 positions across 709 linked groups with 30 other spellings. These are different positions. The two panels share 137 source groups, so their totals stay separate. We used the same full models and fitted 93 additional text models for 31 omissions. One spelling occurs only in calibration. Previously, these targets served as image controls.

| With the correct spelling available | Correct | Wrong | Left open |
| --- | ---: | ---: | ---: |
| First text choice | 280 | 679 | 0 |
| First text choice and both views agree | 194 | 0 | 765 |
| Image choice within first five text choices | 368 | 1 | 590 |

**H15942 broke the strict rule when the answer was removed.** All three image rankings and the average text score chose 射 (*shè*, shoot) for a position labeled 彘 (*zhì*, pig). The shared crossing stroke is only part of the form. This was the single false acceptance in 959 deliberate omissions. The wider review rule let through seven.

The rare subset is the harder test. On 68 positions for spellings with at most 30 training examples, only four correct choices passed the strict rule. The failure on H15942 also falls in this subset. In calibration, H9882 drew 年 (*nián*, harvest or year) for a position labeled 羌 (*Qiāng*), even when that answer was available. It remains an error against the catalogue.

In a separate check, 77 text answers were missing naturally. One could still be found in the image gallery. Ten of these examples drew unanimous wrong text votes. None passed the full agreement rule.

## Which leads survived review

**H784** was the only remaining five-choice match after the first thirteen holds. The images favored 羊 (*yáng*, sheep or goat), the fifth text choice. A small upright with a foot beside the animal changes the comparison. [Li Fa’s table, row 13](https://wxs.swu.edu.cn/__local/F/08/40/B998A2061253CBB323CDCA4DF28_96B82324_BA3F7.pdf?e=.pdf#page=8) prints this compound, and the [CUHK discussion of 牡, *mǔ*](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%89%A1) explains the male marker. 公羊 (*gōngyáng*, ram) has an existing basis. The reading belongs in the reader with an explanation. We have not assigned it to all nineteen positions sharing that catalogue family.

**H32835** passed the strict spelling comparison for 畢 (*Bì*). A personal name fits this position, and the same short wording recurs. Four associated examples after a title also stay outside the ordinary-word search.

**H32742** ranked 歲 (*suì*, a ritual term here) first in the revised single-line text test and 503rd of 806 in the combined image ranking. The plate still carries a lookalike warning. [Yao Zhihao’s discussion, p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) already compares a related form on H32645 with a ritual use. There is no basis for claiming a new word.

**H9062, H9063 and H9064** repeat one short construction. [Shan Yuchen, p. 23, examples 88–89](https://www.ctwx.tsinghua.edu.cn/__local/5/E9/8C/B422919A698C5E75E803730B6B2_2267EFB8_486A56.pdf?e=.pdf#page=16) explicitly leaves the sign on H9065 unresolved and compares H136. A different lower outline on H136 and a position after 辛 (*xīn*) require a separate check. [H809](https://tdr.lib.ntu.edu.tw/bitstream/123456789/3870/1/ntu-105-1.pdf#page=176) illustrates a forecast that puts an event after a day stem. It does not identify the sign.

Fourteen holds reduce the previous 347 positions to **333 positions on 298 plates in 282 linked groups**. Five provisional families have at least eight sources. Four span three or more adjacent wording patterns among the eight selected examples. None currently qualifies as a newly established modern Chinese translation.

The notebook reconstructs the reported counts. Images, transcriptions, predictions for individual positions and model weights remain local.
