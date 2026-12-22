# A feast or a group of people?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-31.json)

**V5 Patch 31** · Following one disputed sign across inscriptions

On **HD391** the same mark appears in four short passages. When we read the entire rubbing, the detector found three of them. The first reader gave those three different labels. We tried a different question. Given examples from other bones, where else on this page would the same shape appear?

The three marks came **first, second and third out of 85 boxes**. Searching beside those boxes brought the fourth into view.

| HD391 | Original search | Wider search | Working interpretation |
| --- | --- | --- | --- |
| Line 1 | 1st | 1st | Prepare for □. The proposal was adopted. |
| Line 2 | 3rd | 4th | Continue preparing for □. |
| Line 3 | Missed | 5th | Prepare for □. The proposal was set aside. |
| Line 4 | 2nd | 2nd | Continue preparing for □. The proposal was adopted. |

The rankings measure where a familiar shape appeared. **The identity of the word remains open.** We use □ to mark that uncertainty here. A recorded decision tells us which proposal was chosen. What happened afterward is a separate question.

## Two readings that send us to different bones

[Adam C. Schwartz, HD391.1–6](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=339) interprets the preceding sign as cleaning or preparing a space. The disputed mark could then name the occasion, a banquet. [Sun Yabing, examples 10–18](https://www.aisixiang.com/data/190945.html) takes the preceding sign to concern lodging. On that reading, the mark could name the people being accommodated.

| Comparison | Why it matters |
| --- | --- |
| [HD475.5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=384) | The mark follows 亦 (*yì*, also). A second activity makes sense here. The two neighboring shapes are easy to confuse. |
| [HD454.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=373) and [HD34.14](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=121) | The mark sits between a group of servitors and an audience. It could complete the group’s name or introduce another action. |
| HD391.5–6 | A separate pair explicitly mentions 舞 (*wǔ*, dance). These lines give a secure example of the action. They leave the earlier mark unexplained. |

Two royal records, H5250 and H30528, end a question about the king with **不冓雨** (*bù gòu yǔ*, avoid encountering rain). Sun proposes a rite against rain. [Zhang Guo’an](https://tsla.ecnu.edu.cn/CN/article/downloadArticleFile.do?attachType=PDF&id=366#page=9) discusses a feast. The desire for dry weather fits more than one activity. The household and royal uses may differ.

## What the tests can tell us

We found **53 positions on 43 records**, grouped into 40 source units. One more mark on HD454 has no neighboring words. We kept that one outside the passage comparison. Two short passages have no grammar score.

* In a choice between the studied shape and 亦 (*yì*), a focused comparison separated 53 examples of the first and 42 of the second. These categories come from the catalogue. The test cannot identify a word from scratch.
* In a search for this shape on whole rubbings, a correct match came first on 19 of 23 records and within the first five on 22.
* The primary grammar model identified the broad role in **232 of 372 groups** across 133 known words. That falls short of our 70% target. We accepted no new spelling.

On 5,872 searches for known shapes, 4,751 ranked first compared with 4,503 for image similarity alone. Missed detections counted against both methods. Wider windows recovered 66 of 666 misses in the first five. They displaced 628 correct first choices and gained 56. The expanded view therefore stays optional.

## A close call on HD181

Two published readings favor 新 (*xīn*, new) before a break. The catalogue gives 黍 (*shǔ*, millet). We withheld both spellings from training and checked other inscriptions first.

The model got **38 of 39** two-way comparisons right outside calibration. On HD181 itself, “new” won just 124 of 256 comparisons using equal numbers of references. These are resamples of the same images. With 155 alternatives, the paired images narrowly favored millet. The drawing and rubbing separately favored 禾 (*hé*, grain).

Removing the correct spelling exposed another weakness. On the main test the model still made 32 assignments in 1,847 trials, above the 1% limit. The household comparison had seven eligible examples of new and none of millet. We leave this reading open and keep the following break empty. See [HD181.15](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=210) and [Sun’s example 18 and note 40](https://www.aisixiang.com/data/190945.html).

## How word recognition affects reading order

A complete line requires every eligible sign in its correct place. We tested new labels first and then allowed the model to reverse selected lines.

| Rubbings | Eligible lines | First pass | Revised words | Revised words and order |
| --- | ---: | ---: | ---: | ---: |
| 964 main test | 463 | 179 | 186 | 186 |
| 748 reserve | 461 | 152 | 163 | 163 |
| 555 held out of whole-page development | 148 | 22 | 28 | 29 |
| 2 additional separate sources | 3 | 0 | 0 | 0 |

On [HD39.8–9](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=129), reversing two pairs put a choice of cattle and a slaughter proposal in the right order. The same rule spoiled a sequence on H10677. That damaged sequence falls outside the complete-line count. The automatic order remains unchanged.

The local reader lets you inspect all 2,299 rubbings, including 30 additional records with shared sources. It adds eight phrases, links nine existing dictionary entries to reviewed examples and ranks 14 comparisons across 24 passages. The original 17,150 passage ranks remain available for stable citation.

See the [full measurements](../results/V5-Patch-31.json) and [source notes](sources.md).
