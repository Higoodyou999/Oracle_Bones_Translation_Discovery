[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-40.json)

# How a foot beside a road gives 延 on HD264

**V5.6.8** · A recovered spelling, a restored ending and a travel question

The model proposed **延** (*yán*, continue) before the publication was consulted for these positions. The comparison was then checked against [Schwartz’s reading of HD264](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=270) and the [Chinese University of Hong Kong account of the early form](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%BD%B3). Both point in the same direction. This is a recovery of a published reading missing from the archive.

The drawing resembles 𢓊 (U+224CA). For readers whose fonts lack this character, its two parts are 彳 (*chì*, one side of a road) and 止 (*zhǐ*, a foot). The combined spelling is a comparison. It does not give the Shang pronunciation.

| Passage | Working reading | Modern Mandarin | Working English |
| --- | --- | --- | --- |
| HD264.3 | 其〔延〕有疾 | qí yán yǒu jí | Might he remain ill? |
| HD264.2 | 賈壴有疾亡〔延〕 | gǔ Zhù yǒu jí wú yán | The merchant Zhù is ill. Will the illness pass? |
| HD446.5 | 首疾亡延 | shǒu jí wú yán | The headache will not persist. |
| HD103.4 | 雨其延 | yǔ qí yán | The rain may continue. |
| HD150.5 and HD382.1 | 延奏商 | yán zòu Shāng | Continue performing “Shang”. |
| H32727.4 | 王〔延？〕…丁巳涉 | wáng yán? … dīng sì shè | The king … a crossing on Dīngsì. |

The brackets mark two very different situations. On HD264.3 there is a visible graph without a local character mapping. On HD264.2 the editor **restores the final sign**. A drawing may reproduce the restoration. Both questions are on one shell and the second patient is implicit.

## What changes when the examples disappear

Three paired image encoders were fitted on 5,222 drawing and rubbing pairs from 254 labels, with the target motion family excluded. A gallery supplied named comparisons. Three language model designs were trained on separate partitions, then repeated with a pair of related medical examples withheld. Results on held-out catalogue labels were recorded before applying each model to gaps.

| Rank of 延 | HD264.3 | HD264.2 | H32727.4 |
| --- | ---: | ---: | ---: |
| Rubbing alone, three neighbors per label | 1 | 2 | 5 |
| Drawing and rubbing | 1 | 1 | 1 |
| Language, one line | 1 | 4 | 15 |
| Language, one line without HD181 or HD446 | 1 | 71 | 21 |
| Language, related lines together | 1 | 1 | 15 |
| Same test without the medical parallels | 5 | 5 | 21 |
| Rank of 止 in the inner part of the drawing | 1 | 2 | 36 |
| Combined decision | Retain | Retain | Withhold |

The clearest line still points to 延 when the [headache](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=366) and [other medical parallel](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=211) are withheld. The restored ending is far more dependent on them. On HD181 the edition’s 心 (*xīn*, heart) conflicts with the rubbing search’s first choice 角 (*jiǎo*, horn). The reader keeps both visible.

## When a model error is worth reading

Averaging three image references per label found 52 of 65 known 延 in the broader image test. Only one of the other 6,449 positions came back as 延. It was labelled 徏 (*zhì*) on HD150. The score still counts it as an error.

The drawing has one separate inner group. Among 13 examples marked 徏, only H3250 and HD150 share this feature. Compare the wording on [HD150](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=194) and [HD382](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=336). The same day, act and title recur. They could concern the same performance. HD150 and HD487 are already treated as one object group.

On H3250 the object of 學 (*xué*, practise) is written 𤴨. [Wáng Zǐyáng examines a possible performance name](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=29). The comparison with 疫 (*yì*) gives a candidate spelling. An epidemic would be an unsupported translation in this clause.

## Why the travel question remains open

The [Tianyitang concordance](https://eoracle.asia/) has 延 on H32727.4 (entry 50515) and 步 (*bù*, set out) on two neighboring charges. The stronger wording concerns a crossing. A [different graphic tradition for 徙](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%BE%99) (*xǐ*, move) and the [related form 㢟](https://dict.variants.moe.edu.tw/dictView.jsp?ID=84640) (*chān*) illustrate what the shape leaves undecided. Neither reference establishes a reading of this sentence. A second travel charge with the same sign, an independently legible verb and an explicit timing contrast would help.

## What the tests measure

| Held-out task | Baseline | With additional evidence |
| --- | ---: | ---: |
| Character recognition on 3,576 signs | 2,906 image only | 3,188 with context |
| Known 延 in those same tests | 29 of 39 | 34 of 39 |
| Language on 2,029 repeated positions | 613 singly | 841 grouped |
| Complete sequences on 1,737 lines | 1,378 layout only | 1,466 with rubbing predictions and 1,537 with both views |
| Adjacent links among 9,026 | 8,295 layout only | 8,476 with rubbings and 8,590 with both views |

The final recognition test used 106 spelling labels across 856 object families. Named examples are available at retrieval time. Of 2,017 automatic selections, 1,974 matched the label. After deliberately removing the correct option, the system still selected a wrong answer in 125 of 3,576 trials. Language on its own found just 6 of 171 examples of 延 in its larger test.

An additional comparison with the HUST-OBC gallery followed the source check. Of 51 known 延, 20 came back as 延 and 17 as 㢟. An unassigned group outranked the named choices on HD264.3. Gallery copies may share a source with a test image.

The order test starts with boxes and line membership supplied. The two-view method corrected 214 lines and spoiled 55. When position numbers were tied, 40 of 44 matched the order in the imported file. This is a weaker reference. On HD150.5 the seven signs also agree with the edition. No global change to passage order was applied.

## Reader changes

Nine ranked comparisons cover 49 positions in 20 passages. The dictionary gains 21 entries for a total of 484. The reader keeps restored or disputed readings separate from the source transcription. All 17,150 passage ranks are preserved.
