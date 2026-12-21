# What follows the word for burning?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-28.json)

**V5 Patch 28** · Reading a mark in its sentence

One charge on **H32296** has an empty label after 焚 (*fén*, burn). A second charge on the same bone supplies a striking comparison.

| In the local catalogue | Proposed reading | Modern pinyin | Working interpretation |
| --- | --- | --- | --- |
| 于甲焚同 | 于甲焚同 | yú jiǎ fén tóng | Should they burn Tóng on a Jiǎ day? |
| 弜焚□ | 弜焚同 | jiàng fén tóng | Should they refrain from burning Tóng? |

The shape model and the model with context both put **同** first before the source check. Neither made a confident call. [Wang Ziyang, examples 48–49](https://fdgwz.org.cn/Web/Show/1588) prints the reading on this very bone and links the rite to a request for rain. He proposes a person as the object of the burning. The person’s identity is uncertain. The negative [puts an action under consideration](https://fdgwz.org.cn/Web/Show/2186). The [modern pronunciation of 弜](https://dict.variants.moe.edu.tw/dictView.jsp?ID=84686&la=0) is a reading aid.

**This recovers a missing label.** The reading was already in print. On related H32295 and H32299, the [Tianyitang index](https://eoracle.asia/) uses 凡 (*fán*), entries 51681 and 51685. We counted H32296 and H32299 as one possible witness. The rain reference on H32295 stays in its own passage.

## One shape, four contexts

| Record | What the reader shows | Limit |
| --- | --- | --- |
| H32296 | A possible object of ritual burning | A person is one interpretation of the object. Its identity remains uncertain. |
| HD455 | A gathering involving You You | An inspection tour is also proposed. |
| HD441 | The left part of what may be a single name | Counting two boxes as two words can change the reading. |
| H5348 | A resemblance to 同 (*tóng*) | The broken sentence leaves the role open. |

On **HD455**, an event may lead to difficulty. In [Schwartz’s edition, 455.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=373), the event is an assembly. [Note 458](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=301) discusses another reading and relates the charge to two others. On [HD375](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=334), the editor supplies the event in brackets. The visible gap in the local labels occurs later, at 艱 (*jiān*, trouble). All four follow-up runs put that word first for the damaged ending. They withheld a confident answer. This check happened **after** consulting the edition.

On **HD441** and **HD205**, two adjacent boxes appear in opposite orders in the catalogue. The component resembling 同 (*tóng*) is on the left both times. [Schwartz, 441.8](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=364) and [205.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=226) treat the pair as a name, 筒 (*tǒng* in modern Mandarin). [349.9](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=321) supplies a third textual parallel. The local sample has images for two of these shells. [All three belong to a related set](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=36). Wang discusses the same forms and leaves the meaning open.

### How much does the choice of examples matter?

The four marks were chosen for resemblance. The table varies the eight reference examples for 同 in 512 draws per mark, keeping the competing labels fixed. These are repeated trials on the same images.

| Record | First choice | Cleared both thresholds |
| --- | ---: | ---: |
| H32296 | 446 | 21 |
| HD455 | 469 | 0 |
| HD441 | 429 | 34 |
| H5348 | 499 | 41 |

The fragment with the weakest sentence produced the most frequent match. Graphic similarity alone cannot supply the missing meaning.

## Tests on known signs

Eight networks trained on the RTX 5070 Ti in four groups, two runs per group. Each group withheld a different set of spellings, including those spellings in the context. The bank contained 2,673 paired examples of 488 labels. Training objects, reference objects, calibration and both test panels were screened for overlap. The two methods used the same paired images. The joint method also compared the surrounding words. No online readings entered training.

These tests start with cropped signs and supplied reading order. They measure retrieval of a known spelling. Whole-rubbing results are reported [separately](V5-Patch-27.md#reading-whole-rubbings).

| First choices when the answer was available | Test · 5,476 | Reserve · 4,254 |
| --- | ---: | ---: |
| Rubbing only | 2,668 | 2,088 |
| Drawing only | 4,441 | 3,471 |
| Paired images | 4,315 | 3,371 |
| Words only | 780 | 569 |
| Images with shuffled context | 4,047 | 3,107 |
| Images and matching context | **4,568** | **3,575** |

Matching context recovered 699 correct first choices and lost 242. The net gain was **457 of 9,730** compared with paired images, and **231** compared with drawings alone. The 95% intervals for the gain over paired images were +3.79 to +5.43 percentage points in the test panel and +3.77 to +5.83 in reserve, resampling by object.

**The sparse words got worse.** For spellings with only two or three reference examples, the image model got 131 of 277 right. The joint model got 116. When each spelling receives equal weight across the full bank, the interval for the gain includes zero in both panels.

### What happens when the answer is missing?

A separate 4,805-position calibration fixed the thresholds. A method needed at least 50 calls, at least 90% correct among calls and at most 3% false answers on each absence check in each panel.

| Joint method | Test | Reserve |
| --- | ---: | ---: |
| Correct among calls | 967 / 978 | 758 / 768 |
| False call when no reference existed | 1 / 194 | **4 / 132** |
| False call after removing the answer | 72 / 5,476 | 60 / 4,254 |

Four of 132 comes to **3.03%**, over the limit. The rule stayed fixed. Neither method qualified for automatic transfer.

We also tested a rule for recurring forms. At least three of four model groups had to agree, including acceptance by the one trained without the proposed spelling. A majority of positions across at least two objects had to support the same answer with no accepted contradiction. The joint rule made 9 and 11 calls on the two known panels, below the minimum. No group cleared the rule across **137 unreviewed groups, 455 positions and 432 objects**. The count describes a review queue. It does not establish how many signs are undeciphered.

## When the catalogue and an edition differ

A separate Huayuanzhuang check used 3,001 known positions on 116 objects. For the 2,696 positions represented in the bank, context improved first choices from 1,997 to 2,112. A stricter vote across models agreed with 199 catalogue labels in 201 calls. The two disagreements are worth inspecting.

| Passage | Local label | Model and edition | Why it matters |
| --- | --- | --- | --- |
| [HD181.7](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=209) | 示 (*shì*) | 于 (*yú*) | Introduces the recipient, Ancestress Gēng. |
| [HD273.4](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=277) | 牢 (*láo*) | 羊 (*yáng*) | Identifies a sheep. Its sex remains open. |

The score stays **199/201**. A later source check does not change the test labels. Three of 375 additional unlabelled or disputed positions drew calls. One was an existing place reading and stays aside. The others concern a [report to the ruler on HD294](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=295) and a request on HD467.

## Reading order on HD467

A 37-box catalogue row runs from a shoulder injury to a distant part of the shell. [Schwartz, entries 1–6](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=378) separates the shoulder question. [Entries 7–11 and note 568](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=379) distinguish a decision note and several requests. The local reader now traces five selected sequences on the image.

| Sequence | Catalogue | Reader | Order trial |
| --- | ---: | ---: | ---: |
| Shoulder, 467.1 | 4 / 4 | 4 / 4 | 4 / 4 |
| Request to Shao, 467.8 | 0 / 5 | 5 / 5 | 5 / 5 |
| Request to Dun, 467.10 | 1 / 5 | 4 / 5 | 4 / 5 |
| Repeated request, 467.11 | 0 / 5 | 4 / 5 | 4 / 5 |
| Decision note, 467.7 | 0 / 2 | 0 / 2 | 2 / 2 |
| **Correct adjacent pairs** | **5 / 21** | **17 / 21** | **19 / 21** |

These are **selected excerpts on one shell**. They cover 26 boxes. Eleven remain outside the check. The two model outputs were frozen in Patch 27. Only immediate, uninterrupted links count. Extra links and word accuracy require their own tests. The original benchmark and default order remain unchanged.

## What changes when passages repeat?

**A follow-up to Patch 27.** H32277 and H32278 repeat three passages in similar positions. They share seven distinct sequences of three legible signs. In the earlier reading-order study H32278 was in training and H32277 in testing. We now treat the two as potentially related. The match alone cannot tell us whether they are separate copies or two views of one object.

Neither record entered the primary retrieval test in this patch. To check the effect more broadly, we also dropped every test object whose text shares at least three distinct sequences of three adjacent signs with another object anywhere in the archive. This conservative check removes many legitimate formula parallels and favors shorter texts.

| Reading-order comparison | Original test | Without the pair | Wider exclusion |
| --- | ---: | ---: | ---: |
| Objects retained | 964 | 963 | 755 |
| Correct links, original reader | 4,892 | 4,879 | 2,777 |
| Correct links, order trial | 4,960 | 4,947 | 2,824 |
| Complete passages, original reader | 303 | 303 | 230 |
| Complete passages, words only | 338 | 338 | 249 |
| Complete passages, order trial | 342 | 342 | 251 |

The gain from revising words alone survives both checks. On the 755 retained objects the order trial still introduces more splits, 134 versus 127. The wider exclusion also leaves 6,507 retrieval probes with a reference in this patch. Matched context improves correct first choices from 5,053 to 5,330. All scores use the frozen models.

## In the local reader

Open **Ranked translations** to compare the four contexts, follow the HD467 paths, or search the ten ranked cases. The update covers 22 positions in 15 passages. The earlier drafts, original labels, imagery and 17,150 archive ranks remain available. No new decipherment is claimed.

[Measurements](../results/V5-Patch-28.json) · [Sources](sources.md) · [Previous study](V5-Patch-27.md) · [Patch Notes](../CHANGELOG.md)
