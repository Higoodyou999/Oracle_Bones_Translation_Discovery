[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-41.json)

# Two ways to write recovery on HD241 and HD467

**V5.6.9** · The image search recovered a word missing from the local transcription. Its interpretation is already in the literature.

A lord considers two futures for a sick jade worker called Qiāng. The first is death. In the second, the local archive leaves one sign unnamed. A search on the rubbing alone led to a question about somebody else’s shoulder.

| Reading | Modern pinyin | Sense here |
| --- | --- | --- |
| 其死唯今 | qí sǐ wéi jīn | If he dies, it will be today. |
| 其〔瘥〕亦唯今 | qí chài yì wéi jīn | If he recovers, that too will be today. |
| 子肩未其瘥 | zǐ jiān wèi qí chài | The lord’s shoulder might still fail to heal. |

Brackets show where the model supplied **瘥**. The fuller draft normalizes the bird-shaped sign 隹 (*zhuī*) as 唯 (*wéi*), a particle that singles out today. The condition repeats 其 (*qí*) and the time. The second half adds 亦 (*yì*, also). The lord is making a prediction. The text gives no outcome.

## Which Chinese character fits?

1. **瘥** (*chài*) is the proposed reading. It was the label on the other object. The [Ministry of Education entry](https://dict.variants.moe.edu.tw/dictView.jsp?ID=64230) distinguishes recovery from a different reading, *cuó*, for illness.
2. **瘳** (*chōu*) is the reading in Adam C. Schwartz’s edition of [HD241.11](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=253) and [HD467.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=378). It also means [to recover](https://dict.variants.moe.edu.tw/dictView.jsp?ID=64282&la=0). A modern paraphrase is 痊癒 (*quán yù*).
3. **繆** is a comparison for the shape. Its upper loops and lower strokes could represent a thread and two hands. The earlier image bank placed 繆 first among named forms for each view. An unnamed group beat it on the drawing alone. [Schwartz’s note 19](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=91) prints *miu* and also discusses 扭 and 紐 (*niǔ*). For the modern sense of binding, the reader uses [*móu*](https://dict.revised.moe.edu.tw/dictView.jsp?ID=1207&la=0&powerMode=0).

The last comparison addresses the pictured action. A scribe could borrow the sign to write a different word. [Zhāng Wéijié, p. 36, note 3](https://wszg.xmu.edu.cn/pdf/%E5%8E%A6%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%A6%E6%8A%A5%EF%BC%88%E7%AC%AC%E4%B8%89%E8%BE%91%EF%BC%89.pdf#page=43) cites Yáo Xuān’s interpretation involving twisting, 搓 (*cuō*), and the readings 差 or 瘥. See also [Chén Niánfú on 紐](https://fdgwz.org.cn/Web/Show/866). These accounts overlap. The modern pronunciations are aids for reading Chinese today.

## Search in both directions

The models compared images before the passage check against the edition. The two catalogue codes differ. The search excluded the same object family and identical image crops. A second independent transcription of the drawing cannot be assumed.

| Input | Other object sought | Rank |
| --- | --- | ---: |
| HD241 rubbing | HD467 drawing | 1 of 87,377 |
| HD467 rubbing | HD241 drawing | 2,845 of 87,406 |
| Filtered HD467 rubbing | HD241 drawing | 2,211 of 87,406 |
| Filtered HD241 rubbing | HD467 rubbing | 6,620 of 87,377 |

The forward result held for all five ways of preparing the rubbing. These trials shared models and images. With the drawings, or with both views together, the two signs were each other’s closest eligible images. The reverse match with both views led its closest named rival by only 0.0053 in similarity. The automatic acceptance rule withheld both.

With 瘥 absent from the smaller gallery, the model offered 殻 (*ké* as a modern label). Of 344 catalogue occurrences, 255 precede 貞 (*zhēn*, test) and none follow 其. The gap on HD241 follows 其. This is a useful check on a plausible shape match.

## What the tests showed

| Known task | Result | Limit |
| --- | --- | --- |
| Sign recognition with two views | 5,440 → 5,510 correct of 6,778 with spatial comparisons | A different averaging rule reached 5,623 but had lost on development data. |
| Search in a larger gallery | 1,106 first choices of 1,356 | Only three of ten rare examples. With one reference per spelling, the overall score fell to 518. |
| Rubbing against rubbing | 618 → 652 of 1,356 | Pixel weighting helped 123 and hurt 89. |
| Rubbing against drawings | 692 → 677 of 1,356 | In a second set of 802, weighting improved 467 to 475. |
| Grammatical role | 7,930 of 10,406 familiar spellings | Just 609 of 2,468 unfamiliar spellings and 19 of 119 unfamiliar outcomes. |

The masked grammar model preferred weather on both objects. It placed an outcome sixth on HD241 and fourth on HD467. The illness sign is outside its ten-position window. A reader can compare both conditions and the earlier mention of illness. That observation is a grammatical argument, separate from model performance.

## Where to stop reading

Three models learned from 3,305 pages with 42,534 annotated signs. The test supplied sign boxes without passage membership. The multi-passage subset contained 818 held-out records and 2,231 passages.

| Input | Exact passages | Correct adjacent links | Extra splits | Links between passages |
| --- | ---: | ---: | ---: | ---: |
| Geometry | 1,064 | 9,606 | 752 | 736 |
| Rubbing predictions | 1,302 | 9,963 | 646 | 570 |
| Rubbing and drawing predictions | 1,383 | 10,142 | 497 | 516 |

These counts compare methods on this test only. On a separate check with both target signs withheld, the model isolated the right five boxes of the recovery clause but broke the longer passage. It attached the shoulder to an archery question. The edition separates them. The reader translates only the first five signs in the long local row on HD467. Nothing in this evidence establishes a link between shooting and the shoulder.

## In the reader

Switch among the catalogue, the candidate, the edition and a modern paraphrase. Eight ranked comparisons cover 39 positions in 16 passage drafts. Twenty new dictionary entries bring the total to 504. All 17,150 passage ranks and source labels are preserved. The result recovers one missing reading. No sign is promoted to a new decipherment.
