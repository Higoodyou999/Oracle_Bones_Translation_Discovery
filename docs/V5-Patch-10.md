# V5 Patch 10 · Testing fifteen readings with shape and grammar

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-10.json)

**The clearest recovery is 畢 (Bì) on H31983.** The visual and combined models chose Bì. A subsequent literature check found a published title and name in the same wording. The study also caught a wrong model prediction about a violent gust on H13359. Neither result establishes a newly deciphered sign.

## Two source checks and two working hypotheses

1. **H31983 · 亞畢 (Yà Bì).** The grammar model alone picked 其 (qí). The closest visual example came from H32863. Eight positions in the wider group follow the title 亞 (yà). A cautious paraphrase asks whether it would go well for the official Bì to lead people across water. The crossing place stays open. [An earlier transcription](https://upload.wikimedia.org/wikipedia/commons/e/e4/SSID-12410363_%E8%80%90%E6%9E%97%E5%BB%8E%E7%94%B2%E6%96%87%E8%AA%AA.pdf#page=54) supplies the title and name. [An NTU study](https://www.cl.ntu.edu.tw/uploads/root/%E8%87%BA%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%B8%E5%A0%B1/%E7%AC%AC%E4%B8%83%E5%8D%81%E4%B9%9D%E6%9C%9F/01%E5%BC%B5%E5%AE%87%E8%A1%9B%E5%85%88%E7%94%9F.pdf#page=13) discusses the construction. This agreement is specific to H31983. The local archive had already suggested Bì in other positions.
2. **H13359 · 大驟風 (dà zhòu fēng), a violent gust.** The combined model chose 吉 (jí) here and 受 (shòu) for the group. Both miss the phrase. [National Taiwan University](https://case.ntu.edu.tw/blog/?p=45394) discusses the proposed graph and its interpretation, while [Fudan](https://www.fdgwz.org.cn/Web/Show/291) discusses the intensifier in this example. The revised wording reflects that scholarship. Other occurrences need separate checks.
3. **H9055 · an agent or personal name.** One familiar substitute is 行 (xíng). The following words match H674. In a hunting passage on H10403, the position could refer to the person called to pursue game. The nearest visual example was labelled xíng in 12 of 17 occurrences, but extra strokes and conflicting predictions within H9055 weaken an exact identification. The translation leaves the name open.
4. **H22698 · a rite for an ancestor.** The combined model favors 祭 (jì, sacrifice) here. The group favors 祼 (guàn, a libation). Only eight of 28 selected contexts favor the latter word. Several drawings have different outlines. A more general description of a rite is safer.

## The remaining eleven

| Rank | Focus | Working interpretation | Limitation |
| ---: | --- | --- | --- |
| 5 | H32117 | A recipient of a petition for grain | The imagery does not identify a particular deity. |
| 6 | H6540 | A polity in a campaign | The familiar negative suggested by shape is a poor fit after “attack.” |
| 7 | H3108 | A name after the title zǐ | Similar formulae allow different names. |
| 8 | H3159 | A possible participant in a hunt | Familiar name comparisons disagree. |
| 9 | HD35 | A hunting location or activity | The recorded catch may bias the model. |
| 10 | H6734 | An action affecting the king | The earlier test failed all 12 matching “harm” examples. |
| 11 | H12641 | A qualifier before rain | Negation often occurs already. |
| 12 | H24942 | An item selected for a rite | The visual comparisons do not identify an animal. |
| 13 | H32033 | A modifier before ancestral powers | No specific number is reliable. |
| 14 | H35530 | An ancestor or date | The calendar supplies several competing terms. |
| 15 | H23091 | A possible name in a calendar | The model’s royal name is unstable. |

The rankings reflect the evidence for each focus passage. The review covers **160 positions in 157 passages**. We used the 128 contexts selected in Patch 9 to prevent one repeated formula or bone from dominating a group. We kept the original sign codes and catalogue readings. The strict list of four unresolved forms gained no new entries.

## Hidden controls first

The existing masked grammar ensemble saw up to six positions on either side of each target. Five new neural networks learned features from paired drawings and rubbings on an RTX 5070 Ti. Training used losses for the visual predictions and the combined predictions. The combination gives grammar more influence for a meaning group than for an exact visual identification. The reference-image check compares learned features and low-resolution silhouettes.

We kept the previous group splits, joined fragments and shared plates together. Training excluded candidate objects and matching masked windows. The four hidden-type folds excluded the corresponding target words and form labels. The fifth model tested familiar words on other objects. We sealed the known predictions before querying the 15 leads. Both crops were usable for 5,584 of 5,603 test positions. Missing views received no weight in the paired shape score.

| First-choice test | Grammar | Drawing | Rubbing | Both images | Combined |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exact familiar word on another object, 1,158 positions | 401 | 980 | 779 | 981 | **1,031** |
| Meaning of a hidden sign type, 40 types | 21 | 11 | 10 | 11 | **21** |
| Same 40 types with three contexts each | 15 | 10 | 9 | 9 | **17** |
| Meaning per hidden occurrence, 4,445 positions | 1,429 | 624 | 470 | 593 | **1,376** |

The 401-word grammar result is from this run. The earlier run recorded 402. Exact choices came from a vocabulary of 401 familiar words. The meaning test ranked 20 named groups using known words as proxies. Correct recovery of a familiar word reached **89.0%**. That percentage does not measure our ability to decipher an unknown sign. On hidden types, shape fixed five meaning errors, including both pig terms, and introduced five, including two community names. Its top three covered 30 of 40 types versus 31 for grammar alone.

### Why the reader shows disagreements

When a graph has no matching vocabulary entry, a model forced to choose can still favor a familiar word. A second check required the nearest training image, paired shape and combined word to agree, a weighted similarity of at least 0.75, both views present and a grammar rank in the top five. It retained 569 familiar examples, 550 correct. It also accepted **183 of 4,445 hidden occurrences** for which the true word was deliberately unavailable. Only H31983 and one position on H35748 passed among the 160 candidate occurrences. The latter lacks sufficient independent support.

A separate four-way role classifier got 4,643 of 9,287 known examples right. It recovered only 25 of 93 after zǐ. Its labels cannot resolve a personal name by themselves. The review gives the reasons for overriding or withholding a model choice.

## Two views of reading order

Eight new networks analyzed 34,328 candidate pairs in training, including 1,829 reference links. Each image was evaluated in its own coordinates. We matched visual detections across the two scans and selected a rule on 48 calibration regions. All counts below use projected reference order on 46 comparison regions with 311 reference links. These regions have been used in earlier trials, so results are exploratory.

| Comparison | Correct links | Proposed | Extra correct links over Patch 7 | Extra errors |
| --- | ---: | ---: | ---: | ---: |
| Patch 7 default | 233 | 290 | 0 | 0 |
| Patch 9 | 235 | 293 | 2 | 1 |
| Patch 10, two native scans | 234 | 291 | 1 | 0 |
| Equal weights across three paired models | 235 | 293 | 2 | 1 |

The new comparison retained H4087 and dropped the unsupported addition on H10194. It also missed the correct addition on H8154. The combined trial tied Patch 9. The reader keeps the earlier paths and offers the conservative comparison separately for 40 changed regions across all partitions.

**Thirteen passage drafts changed** in Traditional Chinese, Mandarin pinyin and English. The 17,150 completeness ranks and verification levels stay fixed. Glosses and pinyin describe modern readings. They do not reconstruct Shang pronunciation.

[← V5 Patch 9](V5-Patch-9.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 11 →](V5-Patch-11.md)
