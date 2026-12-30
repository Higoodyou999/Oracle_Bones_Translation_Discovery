# V7.5 · A verb before the king and a turn between columns

[Notebook 67](../notebooks/67-print-order.ipynb) · [Anonymous measurements](../results/V7.5.json) · [Reproduction and tests](../tools/print_order.py) · [Patch history](../CHANGELOG.md)

**30 December 2026 UTC.** Two short inquiries preserve a disputed graph before 王 (*wáng*, king). Its position suggests an action affecting the king. We found a related passage in an early printed impression. The printed piece belongs to a known join, and the two automatic orders both miss a turn in it. We have left the graph untranslated.

## The grammatical evidence

| Source | Selected reading | Contribution |
| --- | --- | --- |
| H6734 | 帝 □ 王 · *Dì □ wáng* | A charge about a royal action toward a Fang polity. Di precedes the disputed sign. The separate negative charge is damaged. |
| H1464 | 大甲 □ 王 · *Dà Jiǎ □ wáng* | An ancestor stands in the corresponding position. The base of the central form differs slightly in the drawing. |
| H6735 with H14187 | 貞 帝 弗 其 □ 王 · *zhēn dì fú qí □ wáng* | A proposed sequence on the lower piece of a known join. A negative test of the action. One physical comparison, zero additional votes. |
| H30388 | 上帝若王 · *Shàngdì ruò wáng* | A favorable verb fits the frame. The known graph has raised arms around a different center. |
| H813 | 父甲害王 · *Fù Jiǎ hài wáng* | An ancestral subject can also precede a verb of harm. Positive and negative forms on this plate count together. |

An exhaustive check of the local main passages for 帝, one position and 王 found **four windows**. One is the question under review. H30592 has a gap. H14748 continues with 亥, which makes 王亥 (*Wáng Hài*) a name. H30388 supplies the only clearly comparable ordinary verb in these four. The earlier grammar test placed 若 (*ruò*, favor) first with H30388 present and 276th without it. H7256 also mentions favor toward the king, but an intervening gap prevents an exact match.

A different line of evidence suggests 福 (*fú*, bless). The central form resembles a vessel. A related outline appears in 酒 (*jiǔ*, wine). The shapes at the sides and the foot still need an explanation. Earlier Old Chinese comparisons found a final compatible with 畐 (*fú*). No independent test has identified a phonetic 畐 in the target graph. Treat sound as unscored here. 害 (*hài*, harm) remains a grammatical alternative with weak visual support. Modern pinyin is given for the reader.

### Two searches and the same old impression

The initial searches placed the same printed sign fourth for H6734 and tenth for H1464. Reordering moved it to fourth and ninth. The page is [Luó Zhènyù’s lower volume, scan 50](https://upload.wikimedia.org/wikipedia/commons/3/32/SSID-13354373_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%BE%8C%E7%B7%A8_%E5%8D%B7%E4%B8%8B.pdf#page=50), the upper-left piece on the second side of leaf 24. The fracture and position of six signs correspond to the lower portion of a joined example. See Chén Yìwén on [H6734, p. 24, item 9](https://chinese.nccu.edu.tw/upload/35/doc/21095/%E8%AA%AA%E6%AE%B7%E5%8D%9C%E8%BE%AD%E3%80%8C%E3%80%8D%E5%AD%97%E5%8F%8A%E5%85%B6%E7%9B%B8%E9%97%9C%E5%95%8F%E9%A1%8C.pdf#page=8) and [join 259, p. 25](https://chinese.nccu.edu.tw/upload/35/doc/21095/%E8%AA%AA%E6%AE%B7%E5%8D%9C%E8%BE%AD%E3%80%8C%E3%80%8D%E5%AD%97%E5%8F%8A%E5%85%B6%E7%9B%B8%E9%97%9C%E5%95%8F%E9%A1%8C.pdf#page=9). Text extraction loses a special glyph in the printed comparison. We did not treat an OCR substitute as a transcription.

Our comparative reconstruction reads down the left column, then down the middle and right. The first model linked four of five consecutive positions. The newer rule linked three, missed both changes of column and returned from the final king sign to the negative marker. Neither proposal changes a catalogue order. The motivating example is retrospective.

This observation prompted a check on thirty known pairs. Twenty pairs had a common position among their first 24 results. The best common hit was correct in **14 of those 20**. Among 1,740 comparisons of unlike labels, 77 also shared a position. A common nearest result is useful for deciding which image to open. It cannot certify identity.

## Reading order on whole rubbings

![V7.5 comparison of directed link precision and recall](../results/V7.5-comparison.svg)

The project uses [OBIMD](https://huggingface.co/datasets/KLOBIP/OBIMD) for paired images and annotations. One selected page represents each linked group. Exact and near-copy checks keep related images together. The known-sign evaluation preceded the open search. “Unseen” refers to each reported fit and its frozen operating rule. These collections have been used elsewhere in the project.

| Test | Objects | Known positions | Role |
| --- | ---: | ---: | --- |
| Fit | 3,298 | 20,994 | Detection and out-of-fold link observations |
| Development | 1,410 | 11,735 | Select operating points |
| First test | 1,494 | 12,663 | Detector test, then a retrospective check on the later ordering rule |
| Additional test | 706 | 6,132 | Decide the later ordering rule |

The first test retained 30 spellings absent from fitting, including their registered variants. On 507 challenge positions the directed detector located 427, compared with 433 for the box control. Overall it located 10,443 of 12,663, down from 10,555. Extra detections fell from 1,474 to 1,277. Detection F1 changed by +0.17 points with a paired interval spanning zero. Correct directed links rose from 4,758 to 5,309 of 8,900. Link F1 gained 4.57 points, with a 95% paired interval of 3.70 to 5.46 points.

The next experiment trained on detector errors from three omitted folds. Each visual formula model predicted soft character roles and boundary cues from its own crops. No reference reading, passage identifier, hand arrangement or modern word was supplied at inference. The training set had 10,935 positive and 152,273 negative directed pairs. The fit ignored 10,378 pairs with uncertain endpoints. The decoder allows at most one predecessor and successor and prevents cycles. Training used an RTX 5070 Ti.

The primary rule used fixed detections and required a higher link F1 without an increase in either crossings or the absolute wrong-link count on the additional test. Each threshold came from development. All arrow counts include wrong and unverified endpoints on the strict side. A cross-passage error is also a wrong link.

| Measure on 706 pages | Earlier | New |
| --- | ---: | ---: |
| Correct out of 4,127 true links | 2,506 | 2,492 |
| Wrong or unverified | 992 | 859 |
| Cross passages | 164 | 120 |
| Missed among 2,993 pairs with both positions found | 487 | 501 |
| Geometric turns found out of 934 | 243 | 297 |
| Link F1 | 65.73% | 66.65% |

The project defines a turn by a horizontal movement larger than 0.58 of the average endpoint width with a downward displacement below 0.42 of their average height. This can include horizontal writing. The new policy passed its rule but lost 159 correct links and gained 145. On 199 pages containing at least two passages with at least three known signs each, it lost 31 correct links overall and avoided 16 crossings. The reader lets users switch between the orders on the historical scans.

The F1 difference against the earlier rule was +0.92 points. The 95% paired page interval was +0.04 to +1.78 points. Against the learned geometry control the difference was +0.64 points, with limits of −0.12 and +1.40. The extra contribution from formula cues remains uncertain. Rotating the visual character estimates by one position lowered F1 to 61.48%. This last diagnostic disrupts the alignment of visual cues with positions.

## Limits of the search

- **Known spellings.** Two queries for each of 30 held spellings searched 1,434 other pages. A correct box had to overlap the right labelled position by at least half. An exact first hit occurred 33 times out of 60 with context, 27 with the same center comparison alone and 5 with a pixel control. Three of the six gains involved a familiar diviner position. After removing four such queries and prohibiting gallery matches sharing an aligned neighbor up to two positions away, both methods scored 19 of 56. One query had no eligible target left.
- **Rare signs.** A separate 433-object comparison had 321 supported cases. New stroke features gave 239 first choices correct against 235 with the previous features. Only one of 43 selected pairs across 1,933 reviewed positions crossed catalogue identifiers. That pair has a published animal interpretation. No group met the project’s eight-object rule.
- **Old prints.** In 1,007 archived book scans, 3,512 proposed regions yielded 46,310 positions after removing 57 overlaps. Of the regions, 2,827 had at least six suggestions and 1,836 had two original chains of at least three signs. These are layout observations. On 61 registered source groups, 477 of 585 known positions were located. The correct position ranked first 303 times using the center alone, 389 with the initial order and 393 with the new order.
- **Repeat protection.** On 177 open probes we found 32 source-to-print correspondences across 31 plates and 29 linked groups. Of 35 comparable positions, 22 met the overlap rule and 19 of those ranked first. The screen blocked 28 first results as possible repeated evidence. Both alignment passes recovered 61 of 61 registered controls with no matches among 122 shifted controls. The later check of 336 additional pairs in both orientations yielded no further verified alignment. Ten weak matches remain excluded. Failure to match an impression cannot establish independent provenance.

## Source use and reproduction

The [Tokyo National Museum, TJ-4666](https://colbase.nich.go.jp/collection_items/tnm/TJ-4666?locale=en) and [individual record](https://colbase.nich.go.jp/collection_items/tnm/TJ-4666-43?locale=en) supplied 409 views. The comparison retained 28 original front views totaling 18,937,272 bytes from 202 provisional groups. Two pieces with sticker 43 remain separate. Local study crops and overlays are project edits under the [ColBase terms](https://colbase.nich.go.jp/pages/term?locale=en). The comparison of early and bronze drawings uses [Wang et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0272974) and their [S1 Dataset](https://doi.org/10.1371/journal.pone.0272974.s003). No image from these sources is included in this release.

Run `python -B tools/print_order.py` in the repository root. The program checks the table, regenerates the figure in memory, tries ten invalid copies and calculates independent paired intervals using the anonymized rows. [Notebook 67](../notebooks/67-print-order.ipynb) explains the counts and the second resampling. The public data omit individual identities, crops, predictions by plate and fitted models. They support recalculation of results. Training requires the private source archive.

The reader now has 53 passage reviews on 49 plates from 47 linked groups. Thirty-seven interpretations have new Traditional Chinese, modern pinyin and English wording. No original transcription was overwritten. This release confirms **no new translation**.
