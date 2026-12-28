# A missing word before prayer

[Research](README.md) · [Notebook 35](../notebooks/35-prayer-check.ipynb) · [Measurements](../results/V6-prayer-check.json) · [Checks](../tools/prayer_check.py)

**H1439 remains open.** Its closest visual comparison occupies a different part of the divination formula. A second bone supplies a remarkably similar ending, but its written sign looks different. The tests below keep those two lines of evidence separate.

## The passage

| Layer | Reading |
| --- | --- |
| Working transcription of H1439 | 甲申卜亘貞□禱于大甲 |
| Mandarin reading aid | jiǎ shēn bǔ gèn zhēn □ dǎo yú Dà Jiǎ |
| Modern wording of the surviving ending | … 向大甲祈禱 · … xiàng Dà Jiǎ qídǎo |
| English | … pray to Dà Jiǎ |
| Proposed restoration for testing | 其 (*qí*), possibly marking a proposed action |
| Main objection | The same position also accommodates a negative proposal. The pictures do not identify 其. |

Pinyin identifies transcribed forms for modern readers. Historical pronunciation, the precise force of the clause and the identity of the person who would pray remain outside this result.

### The nearest sentence

H32473 has the known sequence 其禱于大甲 (*qí dǎo yú Dà Jiǎ*). The four characters after the gap on H1439 are the same. H14546 has 勿禱于河 (*wù dǎo yú Hé*), a proposal to withhold prayer to the River. Confusing 其 with 勿 could reverse the interpretation.

We hid one character at a time in 15,730 recorded positions from 2,265 linked source groups. A convolutional model and a transformer were trained from scratch in each setting. We left the entire group of each research example outside fitting. Input consisted of neighboring transcription labels with missing text masked. Printed interpretations and catalogue identities were excluded.

| Hidden positions | Count | Phrase lookup | Ordinary training | Reduced repeats | All prayer sources excluded |
| --- | ---: | ---: | ---: | ---: | ---: |
| All | 15,730 | 4,469 | 5,665 | 5,201 | 5,228 |
| Four neighbors unseen together | 9,628 | 2,072 | 3,211 | 3,033 | 3,053 |
| Before 禱 (*dǎo*) | 35 | 10 | 12 | 14 | 8 |
| Between 貞 (*zhēn*) and 禱 | 7 | 4 | 1 | 2 | 1 |

The rows overlap. The lookup starts with four neighboring signs and backs off to two, then to overall frequency. Reduced repeats balances repeated short contexts. The final column drops all training groups containing a recognized 禱. The two reduced-repeat predictors and the ensemble without prayer examples must agree, with a margin of one logit in the reduced-repeat score. None of the seven close examples passed.

On H1439 both the ordinary and reduced-repeat runs suggested 其. The final run suggested 王 (*wáng*, king). On H32473 the reduced-repeat model missed the actual 其 and returned 貞. This is a case where the phrase lookup deserves at least as much attention as the neural prediction.

### The nearest image

H16870 is the first visual neighbor from another source in the unassigned pool. Its mark stands between 卜 (*bǔ*, divine) and 貞, a possible diviner position. Of 14 related marks on 12 plates in 11 source groups, 11 precede 貞 in catalogue order. Nine have reliable order there. H20806 is a useful exception after 王貞 (*wáng zhēn*). Positions in the preface stay out of the ordinary-word rankings.

We drew three examples of this look-alike group alongside alternatives in 31 comparisons. The group was identified by examining H1439 itself, so the results are exploratory.

| Plate | Look-alike first | Above cutoff and first | Limitation |
| --- | ---: | ---: | --- |
| H1439 | 31 / 31 | 26 / 31 | Position differs from most look-alikes |
| H3914 | 5 / 31 | 0 / 31 | Unreliable order, different upper strokes |
| H18204 | 31 / 31 | 19 / 31 | A 21 × 51 box and an adjacent gap |

All three show an upper enclosure in both views. None of the 14 look-alikes did under the same rule. Five showed one in the rubbing alone. We noticed the feature during inspection. A detector of enclosed gaps cannot tell a carved line from a break in a rubbing. The comparator also missed the stable strict threshold on all 25 known 率 (*shuài*) examples even though 23 were stable first choices. Rejection cannot exclude a historical relationship.

## Stress test on known signs

Three convolutional encoders learned from 7,468 positions in 448 label families. Two added a contrastive objective across sources. One also kept local features from four quadrants. On an initial 979 positions from held-out families, drawings ranked the right family first 776 times, rubbings 593 and the average 765. For 113 real adjacent pairs, the upper character was recognized 97 times alone and 13 times with its neighbor in the box.

A second model learned to compare each query against three references per family. It used image agreement and variation within the reference set. The two strongest reference scores contributed to the family score. We trained on 403 development examples, calibrated on 448 earlier test examples, then evaluated 680 additional marks from 595 source groups. Labels, source groups and exact views were separated between stages. The 46 final families were known from the earlier benchmark. The 680 positions were held out for this comparison.

The strict cutoff for each method allowed at most four false accepts on 448 calibration questions after removing the correct family. The cutoff stayed fixed for all 31 reference draws. A persistent choice required the same family to finish first above the cutoff at least 24 times. The columns below count marks.

| Method | First correct, median draw | Stable correct / stable | Stable error with correct family removed |
| --- | ---: | ---: | ---: |
| Drawing | 564 | 197 / 198 | 21 |
| Rubbing | 428 | 56 / 56 | 16 |
| Average similarity | 555 | 182 / 183 | 21 |
| Learned comparison | 573 | 205 / 205 | 9 |
| Add regions | 574 | 212 / 212 | 12 |
| Add enclosures | 565 | 192 / 192 | 18 |

**The learned comparison withheld 475 of 680 marks.** Its accepted mistakes in individual draws ranged from 0 to 12. With the correct family removed, 38 marks attracted a false match at least once. Twelve queries had only one distinct triple for the correct family. All draws reuse the same queries and reference pool.

The average gain over similarity in first choices was 2.76 percentage points. Resampling query families gave a 95% interval of 1.07 to 4.63 points, conditional on these galleries. On 54 positions where the three references differed in catalogue subtype, the initial learned comparison scored 30 against 31 for averaging. Upper enclosure status differed from the nearest correct reference in 151 of 680 cases. Adding explicit enclosure features recovered 15 first choices and lost 23 against the regional model in the first draw.

### The remaining nine errors

Seven 大 (*dà*) became 亦 (*yì*) and two went the other way. We reused these nine for training and excluded them from evaluation. On 171 other positions from 168 groups, a specialized classifier forced to choose between the two got 158 of 159 大 and 10 of 12 亦. An auxiliary task for high-resolution stroke edges produced the same totals.

With rejection enabled, both views had to agree by at least one logit and every network had to agree on the paired inputs. That kept 142, including one wrong 亦 on H12656. Among 380 selected marks from other labels, four were accepted in error, three 立 (*lì*) and one 夫 (*fū*). This follow-up only measures those two known classes. It cannot be counted as fixing nine earlier failures.

## Printed sources

The [Academia Sinica concordance](https://xiaoxue.iis.sinica.edu.tw/obm/) and [abbreviation key](https://xiaoxue.iis.sinica.edu.tw/obm/Home/Appendix01) locate the original prints. The local comparison shows H227, H22823, H3914, H3913 and H18205. The first two preserve two stacked enclosures. H227 is a partial impression. H1439's older print is too faint to settle the upper stroke. [Róng Gēng, volume 1, page 95, item 653](https://upload.wikimedia.org/wikipedia/commons/9/9b/SSID-13354372_%E6%AE%B7%E5%A5%91%E5%8D%9C%E8%BE%AD_1.pdf#page=95) gives a further image for H14935.

Searchable versions of Luó Zhènyù disagree on a sign in the same entry. The printed pages show a drawn graph, so the three inconsistent machine readings carry no evidentiary weight. Compare [one printing](https://upload.wikimedia.org/wikipedia/commons/3/31/NCL-9900009169_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E8%80%83%E9%87%8B_%E4%B8%89%E5%8D%B7_v.2.pdf#page=42), [the revised edition](https://upload.wikimedia.org/wikipedia/commons/9/9f/SSID-13362500_%E5%A2%9E%E8%A8%82%E6%AE%B7%E5%A2%9F%E6%9B%B8%E5%A5%91%E8%80%83%E9%87%8B_%E4%B8%8B.pdf#page=41) and [another scan](https://upload.wikimedia.org/wikipedia/commons/7/7a/SSID-13354680_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E8%80%83%E9%87%8B_%E5%8D%B7%E4%B8%8B.pdf#page=41). A [published comparison of H1471 and H227](https://www.xianqin.org/zhuihe/jiangyubin20090717_heji_6zu.pdf#page=2) leaves a gap in the relevant position. We counted no additional attestation from that blank.

The public files contain aggregate checks. Original images, private indices and trained weights stay outside this repository. The next useful evidence would be a secure occurrence in a different readable clause that distinguishes a negative instruction from a proposal or a subject.
