# V5 Patch 7 · Matching fragments and testing possible meanings

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-7.json)

**On 46 held-out rubbing regions the new reading-order model found 233 correct links, up from 222.** It recovered 13 links and lost two. The sign model assigned a correct category to 11 of 34 withheld sign types. No additional character passed verification.

## Which reading should we test next?

The best lead is H33348. The same catalogue form appears after 于 (*yú*) in three different contexts, including H30178 and H30681. The grammar model and the combined model both favor a location. An earlier model also favored a place. The sign could indicate **where a burnt offering was made**. A recipient remains possible. The models share training material, so agreement alone cannot establish the reading.

The review order below weighs independent contexts, competing readings and existing evidence. Pinyin describes a modern Chinese gloss. The ancient pronunciation remains unknown.

| Priority | Form | Hypothesis | Main limitation |
|---|---|---|---|
| 1 | H33348 | 祭祀地點 · jì sì dì diǎn · ritual location | The preposition also allows a recipient. |
| 2 | H32277 and H32278 | 駐留地 · zhù liú dì · stopping place | Two bones repeat one short formula. |
| 3 | H33042 and H33043 | 方國 · fāng guó · polity targeted in a campaign | Shape and grammar disagree. The act of attacking may dominate the model. |
| 4 | HD280 | 教習舞蹈 · jiào xí wǔ dǎo · teaching a dance | Only one context. Neither the joint nor the image classifier verifies a paired dance. |

H31994 and H31995 remain separate catalogue checks. The earlier study suggested giving an order. The joint model now favors a ritual, possibly because a report to an ancestor appears nearby. The reader makes the uncertainty explicit. A newly aligned image of H10729 shows the net-like shape, but it adds no independent sentence to support the hunting hypothesis.

## What the images add

The study covers 717 plates from [Luo Zhenyu’s 殷虛書契](https://commons.wikimedia.org/wiki/Category%3A%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91) and 11 CC0 photographs from [Smithsonian Open Access](https://www.si.edu/openaccess). The 2,225 plate regions and 15 photograph regions are proposals. A bone can span several regions. One photograph of the group FSC-O-40 contains five visible pieces. The photograph boundaries were checked separately and no transcriptions were assigned to those photographs.

A GPU search compared silhouettes and local image features against 19,306 distinct archive views. A geometric fit aligned old and new coordinates. The acceptance rule required at least ten spatially distinct landmarks, at least five stricter matches, support across the image, 75% silhouette overlap and a local stroke correlation of at least 0.42. Competing passing matches were withheld. A visual match identifies corresponding imagery. It does not establish the archaeological identity or dating of a fragment independently.

| Outcome | Regions |
|---|---:|
| Aligned to a catalogue rubbing with sign coordinates | 484 |
| Aligned to another archive view | 138 |
| Candidate requiring review | 120 |
| Conflicting matches | 2 |
| No accepted candidate on a rubbing | 1,481 |
| Photograph regions kept for review | 15 |

The 622 accepted alignments occur on 411 plates. The other 306 plates and all 11 photographs remain without an accepted match. Of 4,234 projected sign positions, 3,850 overlapped a detector proposal by at least 0.36 after one-to-one assignment. A detector match alone cannot confirm the character. The 28,821 raw detector proposals include possible damage, strokes and other false positives.

## What was withheld

The NVIDIA GeForce RTX 5070 Ti trained three separate shape-and-context networks from scratch. The models use six neighboring positions on either side, with the center label removed, plus images of the target. The split groups components from published joins and matched regions sharing a plate. All 34 challenge signs and their catalogue forms were excluded from training targets. The context windows also hide those signs. Object groups containing open cases were reserved for inference, and repeated wording was filtered across partitions.

The fit used 20,707 examples, including 713 with an aligned plate view. The plate is an alternate view of the same example. A further 2,343 examples were reserved for calibration. The 1,611 blind test positions span 1,292 object groups. Model and prediction hashes were saved and checked before scoring the 1,526 open positions.

| Sign category test | Correct | Interpretation |
|---|---:|---|
| Per position, 18 possible categories | 312 / 1,611 | Grammar alone scored 306, shape alone 139. Always guessing the most frequent test category would score 292. |
| Top three categories per position | 635 / 1,611 | At least one included the proxy label. |
| Per type after pooling distinct contexts | 11 / 34 | The grammar branch also scored 11. |
| Original 18 action and object types | 4 / 18 | The previous grouped fit scored 5 / 18 under a different split. |
| Additional 16 types | 7 / 16 | These include other grammatical roles. |
| Test positions with an aligned plate | 9 / 48 | Grammar alone scored 11. The small subset shows no advantage for adding an image. |

Labels describe broad uses of known characters. They cannot capture every use in context. The six extra correct positions over the grammar branch are a small difference. This test does not demonstrate a reliable gain for entirely new signs.

## Reading order

Three GPU classifiers learned to score directional links using 25,396 candidate pairs, including 1,650 positive pairs. The study compares the earlier V2 Patch 1 decoder and the new link model on the same detector boxes from the newly registered plates. It uses the archive’s earlier bone folds and excludes cross-partition plates from the fit. The learner used 328 aligned regions for fitting and 48 for calibration. A further 62 regions on shared plates were excluded from the main comparison.

| Held-out measurement | Earlier decoder | New model |
|---|---:|---:|
| Correct consecutive links | 222 | 233 |
| Proposed links | 310 | 290 |
| Precision | 71.6% | 80.3% |
| Recall across 311 projected links | 71.4% | 74.9% |
| Link F1 | 71.5% | 77.5% |

Only 258 of the 311 reference links had both endpoints detected. H12968 recovered three links. H10194 and H8232 lost one each. The reference order comes from projected catalogue positions. These results apply to within-passage adjacency on new scans of known material. The comparison uses a different set from the older 305-rubbing benchmark. The existing upload default remains unchanged.

The reader links 795 ranked passages to the aligned scans. Five drafts were revised with English, Traditional Chinese and Mandarin pinyin. The archive’s 17,150 completeness ranks, source transcriptions and verification levels were retained. The four research priorities have a separate ranking.

[Earlier work](patch-guide.md#v5) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 8 →](V5-Patch-8.md)
