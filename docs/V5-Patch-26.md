# Who is expected to arrive?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-26.json)

**V5 Patch 26** · Shang grammar and passage translation

In **HD371.2**, a diviner considers whether a visitor will arrive in time. In **HD276**, a ritual might bring an ancestress into someone’s presence. The two questions have different stakes. The same verb, **各** (*gè*, to arrive), fits both.

The local catalogue had a gap at each of the three positions. All four image models put 各 first for all three when they had access to an external set of labelled signs. The scores fell short of the automatic acceptance threshold. A separate gallery drawn from the rest of our archive lacked 各 altogether.

[Adam C. Schwartz’s edition of HD371.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=331) and [both questions on HD276](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=279) supplies the readings. [The Chinese University of Hong Kong](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%90%84) also documents the early sense of arrival. **These are published readings.** We keep the original catalogue labels and show the interpretation alongside them.

## What is being offered?

On [HD416](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=354), the words following **登** (*dēng*, to present an offering) name millet. A partly preserved passage on [HD363.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=326) has a comparable expression. On [HD39.2–3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=128), an ancestor follows the verb directly. Grain is implicit in that interpretation. A boar appears as an accompanying offering.

The visual models sometimes preferred **奠** (*diàn*, to set out an offering). Both shapes can suggest a raised vessel. The published reading resolves three further catalogue gaps. The reader also links the two previously reviewed examples on HD416.

## Does the same construction always call for a number?

In **九示** (*jiǔ shì*), nine ritual powers are addressed together. **五示** (*wǔ shì*) has five. In **大示** (*dà shì*), “great” occupies the same place. The missing word in **□示** could therefore serve more than one role.

On H32033 and H32086, the context model proposed a number. We tried to disprove that idea in two ways.

- **Hide the construction.** A separate classifier trained without this frame found only one of 26 known numerals in 98 tests before 示. It made one false call at the diagnostic cutoff and no calls at the stricter cutoff. Its performance here is too weak to decide the question.
- **Use the image.** In 297 of 303 known numeral examples, a numeral appeared among the first five visual matches. This checks the category, even if the value is wrong. Across the two target bones and a third occurrence on H18214, the nearest familiar numeral ranked between 22 and 474 in twelve comparisons. An unfamiliar numeral remains possible.

A [1987 study by Tsai Che-mao](https://www11.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=2) groups these examples with H33329. In a [later discussion](https://wxs.swu.edu.cn/info/1024/1380.htm), Tsai distinguishes a turtle-shaped graph from a proposed sound loan for **舅** (*jiù*), a kinship title associated with Yī Yǐn. These two publications give one scholar’s interpretation. The archive keeps the word open.

### Can a part of a sign name the whole?

A rain-like upper element recurs in the drawings for **H30065, H30073 and H30444**. Only one rubbing passed the same check on its own. In a control with two known signs stacked vertically, the model found the upper rain sign in all 23 positive pairs and made eleven false calls among 7,998 other pairs. Recognizing a component within an unfamiliar sign is a harder task. For previously unseen joined forms the system detected the join and recovered both labels in only 116 of 495 trials.

A printed example of [H30444 on page 4 of Tsai’s study](https://www.xianqin.org/paper/czm20130423_shi_yinxu_buci_xiong_ji.pdf#page=4) appears to read **雩** (*yú*, a rite seeking rain). The study discusses a neighboring graph. Two related records carry a different code in the [Tianyitang concordance](https://eoracle.asia/). We retain the published parallel without extending its reading to the other two bones.

## What did repeated contexts add?

We hid known words and compared three passages on different objects with each single passage. The 221 trials cover 126 spellings. Some spellings occur in more than one trial. Uncertainty estimates group those trials together. The reference category is the usual sense assigned to each word. Individual uses can differ.

| Task | Average single passage | Three passages | Unrelated contexts | Gain over a single passage, 95% interval |
| --- | ---: | ---: | ---: | ---: |
| Broad role, 8 categories | 39.2% | 116/221 (52.5%) | 52/221 | +8.0 to +18.6 percentage points |
| Narrower role, 22 families | 24.7% | 81/221 (36.7%) | 32/221 | +7.2 to +16.7 percentage points |

For the narrower task, using only the local wording of three passages scored 82/221. The extra information from other lines on each bone did not improve that result. A correct role still leaves several possible words.

### Known signs with a visual reference

For each target the models compared a supplied crop to labelled examples on other objects. The table counts first choices only where an example of the correct label existed. The last column includes all decisions that passed the confidence cutoff, even where the reference was missing.

| Set | Paired images | Images with context | Correct among confident calls |
| --- | ---: | ---: | ---: |
| First test | 4,350/5,234 | 4,463/5,234 | 881/886 |
| Reserve | 4,024/4,841 | 4,159/4,841 | 804/809 |
| Held Huayuanzhuang collection | 1,043/1,356 | 1,081/1,356 | 98/98 |

When the correct label was deliberately removed, the first two sets each produced 59 confident errors. Both exceeded our 1% limit. The third set had fewer than the required 100 correct confident calls. **No set qualified for automatically filling gaps.**

The arrival examples inspired a later orientation check. On 3,272 supported Huayuanzhuang examples, permitting a half-turn recovered three answers and lost three. This was a retrospective test, so the reader presents the rotated view for comparison only.

## Which passage gets the last sign?

With the sign positions and two possible endings supplied, the model chose between neighboring passages on 530 screened object groups.

| Choice | First test | Reserve | Combined |
| --- | ---: | ---: | ---: |
| Nearest endpoint | 646/695 | 458/479 | 1,104/1,174 |
| Layout | 679/695 | 474/479 | 1,153/1,174 |
| Grammar | 622/695 | 419/479 | 1,041/1,174 |
| Equal weighting | 685/695 | 475/479 | 1,160/1,174 |
| Learned weighting | 685/695 | 475/479 | 1,160/1,174 |

The learned model gained six correct placements on the first set and one on the reserve set without losing a correct layout decision. The reserve uncertainty interval includes zero. The more conservative correction rule would fix 1,151 deliberately displaced endings. Applied to intact lines, it would incorrectly move seven. Whole-rubbing detection and full reading order still require separate tests.

- **H33329.** The catalogue attaches 示 (*shì*) to a crop prayer. The [concordance](https://eoracle.asia/) entry 52703 and Tsai’s printed example attach it to the adjacent rite for Yī. The learned model followed the catalogue. This example prompted the test and was excluded from its scores.
- **H25350.** The model and concordance entry 36833 agree on where a month belongs. The catalogue and that transcription disagree on whether it is the twelfth or the tenth month. We scored the move as an error against the original placement.
- **H30028.** A second passage supplies a weather word missing after “heavy.” We mark the reading **〔雨〕** (*yǔ*, rain) as a restoration.
- **H32397.** Two passages mention the same date and recipient. Their final words distinguish three penned animals from three cattle.

The reader has ten ranked case studies covering 33 signs in 32 passages. Thirty English interpretations changed. The original 17,150 archive ranks remain available. We have no new decipherment to report.
