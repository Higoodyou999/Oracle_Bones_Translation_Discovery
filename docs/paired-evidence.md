# Eight similar signs and a missing meaning

[Notebook 72](../notebooks/72-paired-evidence.ipynb) · [Counts](../results/paired-evidence.json) · [Verification](../tools/paired_evidence.py) · [Patch notes](../CHANGELOG.md)

**H32673 remains untranslated at the disputed position.** Wording alone put 歲 (*suì*) second among 747 labels. The paired images put it 387th. The adjusted joint score put it 423rd. The same retrieval method improved recognition on two groups of known examples. On this particular bone it left us with conflicting evidence.

## New words

| Status | Evidence |
| --- | --- |
| Confirmed | No new modern Chinese translation passed. |
| Under review | On H32673, 佑 ▣ 于父丁 (*yòu … yú Fù Dīng*) concerns an offering for Father Ding. The shape has crossed strokes above an enclosure. The role and the modern equivalent remain open. |
| Earlier readings | Scholarship has used 木丁 (*mù dīng*) and 杏 (*xìng*) to represent the form and has compared it with a 歲 rite. Treating 杏 as the fruit would add an unsupported meaning. |
| Corrections | The earlier review flagged 119 positions, including date conflicts. We excluded their full lines before the new retrieval fits. Source transcriptions remain unchanged. On H32508, a catalogue omission creates a contrast that the rubbing and drawing do not support. |

A candidate needs at least eight independently reviewed objects, three materially different uses, a defensible ordinary meaning and an explanation of the strokes. The interpretation must survive removal of the strongest witness, plausible rivals and a check of previous scholarship. The count excludes names and places, poor impressions, labels missing from a local catalogue and previous readings.

## Recognition of a different written form

The scorer discounts the resemblance of a reference to other words. A general shape that attracts many unrelated examples loses some of its advantage. We selected an average over the 25 closest other labels on 249 development cases. We then removed each question's exact subtype from its reference list. Some labels have no second subtype.

| Test | Answer still available | First before | First after | Recovered | Lost | Top five before → after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Repeated test | 179 / 280 | 57 | 72 | 19 | 4 | 95 → 111 |
| Additional object groups | 87 / 132 | 30 | 35 | 10 | 5 | 57 → 60 |

The additional comparison contains 370 occurrences from 214 groups. We kept its objects separate from the fits, development, repeated test and coded open questions. The same word can occur in both evaluation sets. Removing the entire correct label produced one false review in the repeated test and none in the additional one. Our stricter combined rule cleared nothing in either exact-subtype test.

### A first choice that depends on one reference

Each row below uses a fresh fit after excluding the indicated whole objects. Other training settings stay fixed. The paired-figure exclusion covers H4390, H4401 and H20736. The last already lay outside the eligible fit.

| References | Labels | First | Rank of 歲 (*suì*) | Rank of 焚 (*fén*) |
| --- | ---: | --- | ---: | ---: |
| Filtered | 747 | 焚 | 423 | 1 |
| Omit disputed paired figures | 746 | 焚 | 531 | 1 |
| Omit H10685 | 747 | 橐 | 431 | 28 |
| Omit both | 746 | 橐 | 544 | 27 |

H10685 contributes the strongest comparison for 焚 (*fén*, burn). Its lower element is open. The H32673 example has an enclosure. 橐 (*tuó*, sack) has little support in this sentence. Across 602 unresolved forms, 314 kept the same top suggestion through all four runs. None passed all four reviews.

## Recognizing a repeat without naming it

The experiment treats a rubbing, a drawing and reflected views of the same occurrence as one question. A candidate on the same object is ineligible. The gallery has 1,735 known positions from 1,074 groups, with the labels hidden from the matcher. Of these, 66 have no mate. The evaluation families and object groups were held out of the fitting and calibration pools for this task.

- The paired images retrieved 1,326 correct first matches among 1,669 eligible positions. Adding masked wording recovered 53 and lost eight, giving 1,371. A separately trained pair classifier recovered only 1,135. We retained the simpler mixture selected on development.
- When the matching subtype was also unavailable, the mixture retrieved 331 of 763. The strict check accepted four directed choices in this harder test.
- The standard screen accepted 84 correct directed choices and no wrong ones. Among these, 58 were reciprocal, giving 29 distinct pairs. Removing every correct match inside the frozen neighborhood produced no false reviews. A missing match outside the shortlist still counts as a miss.
- Keeping multi-character neighbors such as 父丁 in their original boxes preserved useful wording. It changed no first-choice successes among the 165 eligible examples with those neighbors. The separate full-graph calculation produced the same 144 correct answers.

### Requiring eight objects

For each eligible starting point we try to identify seven more objects carrying the same sign. Favoring candidates with shared neighbors improved complete recovery from 783 to 900 of 1,472 eligible starting points. The strict threshold applies to the weakest of 28 pairwise comparisons. It admitted 13 starting points across just **two** codes, 十 (*shí*, ten) and 尞 (*liáo*, a burning rite). None of 900 deliberate outsider insertions passed. The small range of accepted codes limits generalization.

We also revisited 983 uncoded positions on previously studied material. We excluded 212 for picture quality, 24 from protected groups and three from a withdrawn source. The 744 remaining positions span 395 object groups. Of those positions, 378 have two or more readable neighbors. Five distinct reciprocal pairs survived the pair check.

Nine different eight-object panels reached uncoded examples. They overlap. A greedy selection of disjoint panels retained one. All nine related to the ritual sign previously written 升 (*shēng*). Two useful associations are H32421 with H32480 before 歲, and H32241 with H32090 before 伐 (*fá*). An [earlier review](reading-review.md) records printed readings. On H32508 the two columns beginning 癸亥 (*guǐhài*) both show the mark before 歲. A catalogue omission in one column would falsely suggest the writer could omit the sign.

## A model that recovered more positions and failed more passages

![More ritual terms recovered, fewer complete pairs](../results/paired-evidence.svg)

The time and ritual classes approximate the ordinary use of catalogue spellings. They are imperfect labels. The models see a masked window with broad tags for the surviving neighbors. The earlier model used 826 examples on 787 groups, with different target spellings for fitting, calibration and testing. Its selected configuration used the physical boxes. The later study excluded the tested object groups, target spellings and duplicate input windows separately in each comparison. A plain refit and a phrase-weighted refit share that later design.

| Test | Earlier | Plain refit | Phrase-weighted |
| --- | ---: | ---: | ---: |
| Time positions | 10 / 14 | 8 / 14 | 10 / 14 |
| Ritual positions | 151 / 203 | 176 / 203 | 177 / 203 |
| Both positions on a mixed passage | 5 / 20 | 1 / 20 | 2 / 20 |
| Both positions on additional objects | — | 47 / 113 | 44 / 113 |

Only the last two models share training conditions. The 20 mixed cases helped motivate the refit, so we report them as a repeated diagnostic. With the companion word also hidden the weighted model got 4 of 20 pairs right. On 22 additional pairs with two ritual terms, it got both right ten times. The 113 additional pairs and the 217 individual positions can share objects. Their denominators stay separate.

H30488 has 暮歲 (*mù suì*) in its local transcription. The first model reversed the expected roles. The refit assigned both positions the ritual role. Two other passages, H30745 and H30933, actually do place two ritual terms together, 祼歲 (*guàn suì*). Assuming that every pair has one word of each kind would fail there.

Of the nine disputed forms, seven had at least two usable neighbors. The initial model called four positions ritual-like. The new one called all seven ritual-like. We rejected that assignment for automatic translation. Neither model can tell whether an unfamiliar sign represents a different category altogether.

## Sources and reproduction

- The [source audit](source-audit.md) describes the training and reference collections. The [previous check](missing-answer.md) explains why a label can be missing. The public sample contains aggregate outcomes. The local images, transcriptions and fitted networks stay in the archive.
- [Academia Sinica](https://www1.ihp.sinica.edu.tw/jp/Fellows/Hsiao-ting_Li) lists Li Hsiao-ting's 1965 *甲骨文字集釋*. See vol. 6, pp. 1937–38 for the older discussion of the crossed form and the corresponding wording. [Yao Zhihao, section eleven, p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) explains the use of 杏 as a printed stand-in and a comparison with 歲.
- [Wang Entian, section five](https://www.fdgwz.org.cn/Web/Show/2582) suggests reading 升歲 as 烝歲 (*zhēng suì*). [CUHK on 莫](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E8%8E%AB) describes the earlier form associated with dusk. No editorial reading supplied an additional image or an independent vote.
- The score correction draws on [local scaling](https://arxiv.org/abs/1710.04087) and [querybank normalization](https://openaccess.thecvf.com/content/CVPR2022/html/Bogolin_Cross_Modal_Retrieval_With_Querybank_Normalisation_CVPR_2022_paper.html). The object-neighborhood comparison draws on [reciprocal retrieval](https://openaccess.thecvf.com/content_cvpr_2017/papers/Zhong_Re-Ranking_Person_Re-Identification_CVPR_2017_paper.pdf#page=3). The implementations use the project's own scoring rules.

From the repository root, run the commands below with Python 3.10 or newer. [Notebook 72](../notebooks/72-paired-evidence.ipynb) recomputes the paired gains and losses, equal-weight role accuracy, exclusions and evidence counts. Reproducing the GPU fits requires the local archive.

```sh
python tools/paired_evidence.py
python -m unittest discover -s tools -p test_paired_evidence.py
```
