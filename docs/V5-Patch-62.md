[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 05](../notebooks/05-comparing-characters.ipynb) · [Measurements](../results/V5-Patch-62.json)

# V5.10.3 · Comparing unfamiliar characters across bones

**The enclosure on H471 still has no secure modern reading.** The [earlier study](V5-Patch-61.md) found that a livestock sign and an enclosed shape could look similar from the outside. This study tests that comparison against independent objects and separates the roles of the surrounding text and the strokes inside the sign.

## Reference search

We withheld 16 characters from both the paired-image encoders and the language encoders by excluding every family containing those characters. The encoders learned from other labels. During lookup, the system compared the query with 33,501 labeled positions covering 521 characters. The additional-family test also removed its own families from this library.

1. Mask the target and repetitions in its passage and nearby passages. Remove the grammatical category of each hidden token. The language model uses 1,337 training passages.
2. Calculate similarity separately for rubbing and drawing. Average the weaker of the two with their mean. This reduces the effect of an excellent drawing paired with a poor rubbing.
3. Weight this visual score by 0.76 and the similarity of masked contexts by 0.24. Take the strongest match per bone family and average the best three families per character.
4. Exclude the same catalogue subtype in the unfamiliar-form test. A correct answer must have at least three eligible reference families. Count cases without that support separately.

| Held-out examples | Eligible / total | Correct by image | Correct with context | Gained / lost |
| --- | ---: | ---: | ---: | ---: |
| Main test | 621 / 878 | 372 | 444 | 91 / 19 |
| Additional families | 191 / 269 | 97 | 140 | 43 / 0 |
| Main test after removing repeated phrases | 620 / 878 | 365 | 446 | 98 / 17 |

On the main test, 479 families contributed eligible positions. The gain of 11.6 percentage points had a 95% interval of 8.5 to 14.8 points from 5,000 resamples of these families. Only 40 of 621 met the stricter score, margin and image criteria. All 40 matched. That small group gives limited evidence for rare characters. When we looked up 933 unmapped positions, the only combined match above the cut was the already indexed 禱 (*dǎo*, pray) on H14874. Two extra labeled controls stayed outside that count.

**Dependence on the vocabulary.** After viewing the results, we excluded 辛 (*xīn*), 酉 (*yǒu*) and 禍 (*huò*). The main comparison then fell from 139 to 135 correct out of 264. On the 30 eligible examples of 祼 (*guàn*, pour a libation), grammar reduced correct matches from 17 to 12. The additional-family comparison rose from 37 to 43 of 74 after the same exclusions. The [worked analysis](../notebooks/05-comparing-characters.ipynb) reconstructs the counts from the published results.

## H471 and a competing reference sign

We left out reference families containing the same normalized masked phrase or the same visible neighbors on both sides. On H471, the catalogue graph 𫹉 (U+2BE49) scored 0.4133 and 牢 (*láo*, livestock offering) scored 0.4089. The lead of 0.0044 fell short of 0.08. The score was below the 0.8051 development threshold. The three references for 𫹉 all followed 其 (*qí*).

| Target | Rank of 牢 | Rank of 𫹉 | Rank of 𫹉 with 其 hidden on both sides |
| --- | ---: | ---: | ---: |
| H471 | 2 | 1 | 3 |
| H15822 | 2 | 32 | 41 |
| H15823 | 1 | 27 | 27 |

Hiding 其 put 牢 first on all three plates. An extra control found 82 of 88 examples of 𫹉 when the matching subtype was available. After excluding it, **none of the 88 could be scored**. We have no measured accuracy for finding a different spelling of this graph. The three examples under review cannot resolve this limitation.

Two local references put 𫹉 before 三牢 (*sān láo*). Only the fragment on H15823 has that sequence after the target. Of the 452 inscription-line examples of 𫹉, none immediately preceded the sign seen next on H471 or H15822. H15821 and H15822 contribute only one vote. [Wang Ziyang, p. 665](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=31) identifies these as duplicates while discussing a separate figure in the same line.

The exploratory association 酒 (*jiǔ*, wine) was recorded before consulting published explanations of 𫹉. The [CUHK entry on 酉](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E9%85%89) explains the vessel shape. The [U+2BE49 index](https://zi.tools/zi/%F0%AB%B9%89) records a ritual interpretation. [Wu Junde, 2014, pp. 27–60](https://literacy.utaipei.edu.tw/var/file/65/1065/img/1007/256705145.pdf#page=31) disputes reading the side-stroke graph directly as 酒. These sources do not identify the enclosed sign on H471.

## Central and outer strokes

A separate supervised test used 28 familiar labels and 2,842 paired positions across 2,073 training families. Three new models per region compared the full sign, a central window and the remaining exterior. The five window variations contribute to a single decision at each position. A region can cut through an actual stroke.

| Region | First choice correct | Accepted among these examples | False accepts on 850 examples outside the 28 labels |
| --- | ---: | ---: | ---: |
| Whole | 1,691 / 1,796 | 788 | 4 |
| Center | 1,624 / 1,796 | 579 | 7 |
| Exterior | 1,384 / 1,796 | 280 | 9 |

Both views had to agree and the winning margin had to reach the 99th percentile of the margins from a separate development set of 850 out-of-vocabulary examples. The model accepted only correct labels among the 1,796 known examples. It still made errors outside its training vocabulary.

For H471 the whole sign and the exterior favored 牢. The center favored 祼. On H15822 and H15823 the views also disagreed on the central strokes. None passed. This comparison measures the nearest whole label after cropping. The earlier simple-component test measured a different task.

## Reader changes

The ranked shortlist pools 529 labels across several families. The expandable section compares one selected plate against the 521-label library. Its 69 comparisons contain 207 reference slots drawn from 129 sign positions across 128 plates. Each trio has three independent families. The reader keeps the original rubbing and drawing available for visual inspection.

The 17,150 passage scores remain unchanged. Selecting a rank now highlights the exact passage. The dictionary combines simplified and Traditional forms of 禍 under the Traditional headword and keeps 559 examples. H35673 distinguishes the catalogue spelling 今月 (*jīn yuè*) from the earlier contextual reading 今夕 (*jīn xī*, tonight). It belongs outside the five ten-day examples.
