# V5.11.2 · Testing a wider vocabulary

[Project](../README.md) · [Patch Notes](../CHANGELOG.md) · [Notebook 13](../notebooks/13-wider-vocabulary.ipynb) · [Results](../results/V5-Patch-70.json)

The arrow-shaped sign provides a useful test. Adding **矢** (*shǐ*, arrow) gave the model an explicit noun to compare with **射** (*shè*, shoot) and **至** (*zhì*, arrive). The noun ranked 32nd of 360 choices and the verb ranked second. Across eight source families the verb had three strong visual votes and no strong grammar vote. **The reading remains open.**

## The larger answer list

The original inventory had 219 possible outputs. We added 141 single-character labels supported by 869 image pairs from 737 training families. Each extra example came from a passage with at least six positions and three different usable neighbors. Each label required four or more training families and three distinct normalized contexts. The Dictionary keeps 868 examples after selecting one pair per answer and family.

Three random starts each trained an image model and a masked grammar model on the RTX 5070 Ti. Each run used 15,048 paired images and 20,327 language targets over 18 epochs. The image model classified each view with shared weights. The text model hid repeated instances of the answer and used local order, nearby words and other passages. The wider model uses fixed weights of 40% each for rubbing and drawing, and 20% for grammar. Each family votes once after averaging repeated phrases.

| Test | First | First three | Interpretation |
| --- | ---: | ---: | --- |
| Earlier learned weights on the original unfamiliar forms | 44 / 60 | 53 / 60 | Main comparison |
| Wider model on those same forms | 41 / 60 | 52 / 60 | More choices and a new fit |
| Familiar forms on other families | 40 / 41 | 41 / 41 | A different source can share a spelling |
| Forms with a newly available answer | 52 / 67 | 58 / 67 | Only four unfamiliar spellings |
| Ordinary word subset of those 67 | 12 / 19 | 15 / 19 | Excludes many calendar labels and formula signs |
| At least eight families among those 67 | 11 / 15 | 13 / 15 | Several families can repeat one formula |

These panels overlap. The archive withholds complete families from fitting, but researchers have studied the original comparison panels repeatedly. A separate 64 forms still had no correct choice. A correct first choice for a known label cannot establish a new translation.

We also kept the new network fixed and temporarily removed the extra answers. It then recovered 42 of the original 60. Reintroducing 矢 (*shǐ*) cost the answer 寅 (*yín*, the third earthly branch). Comparing 41 directly with 44 mixes changes in model training, available answers and channel weights. The controlled list change accounts for just one difference within the wider model.

## Evidence on the same bones

The table counts families putting each candidate in the top three. The final column also requires the rubbing and drawing separately to rank it in their top five. The same family must meet every condition. A top score on an unrelated bone cannot complete the match.

| Comparison | Rank of 360 | Families | Shape | Grammar | All |
| --- | ---: | ---: | ---: | ---: | ---: |
| Royal passage · 舞 (*wǔ*, dance) | 3 | 12 | 4 | 0 | 0 |
| Royal passage · 亦 (*yì*, also) | 2 | 12 | 5 | 0 | 0 |
| Royal passage · 夢 (*mèng*, dream) | 83 | 12 | 0 | 2 | 0 |
| Forecast · 禍 (*huò*, misfortune) | 28 | 9 | 0 | 8 | 0 |
| Arrow-shaped form · 射 (*shè*, shoot) | 2 | 8 | 3 | 0 | 0 |
| Arrow-shaped form · 矢 (*shǐ*, arrow) | 32 | 8 | 0 | 0 | 0 |
| Earlier animal comparison · 牝 (*pìn*, female animal) | 3 | 10 | 3 | 7 | 3 |

The review threshold requires eight joint confirmations and two thirds of all available families. It also checks the score margin, variation in sentence patterns, longer passages and survival after removing each family and the most frequent frame. Five familiar forms passed, all correct. No unfamiliar form on the original panel passed. The rule has limited sensitivity. None of 21 open subtypes passed, and no verification level changed. The earlier animal case remains a diagnostic. The enclosed form has only two eligible families.

## Position matching and abstentions

A rescan of 30,736 [catalogue entries](https://koukotsu.sakura.ne.jp/top.html) added 343 records and expanded 264. The supplement stored 1,178 new sequences once and kept 87 other references to previously stored sequences. Among the new records, 180 have two different lines with at least eight usable positions under a shared side marker. A marked line can be only part of a sentence.

We matched opaque font slots without reading their Unicode values as words. We excluded the held component and any exact copies of its lines from the mapping. The test requires a match on each side of a hidden position, three or more agreeing anchors including content, and no observed conflict. A newly ambiguous length withdrew one training pair and five ambiguous comparison sets. These are the results after the expanded family and duplicate checks.

| Panel | Correct / attempted | Possible positions | Errors |
| --- | ---: | ---: | ---: |
| Partial captions by length alone | 499 / 547 | 1,108 | 48 |
| Same captions with both sides checked | 208 / 209 | 1,108 | 1 |
| Complete captions with both sides checked | 174 / 176 | 714 | 2 |
| Other known positions | 352 / 357 | 2,955 | 5 |
| Newly matched plates | 7 / 7 | 121 | 0 |

The first two rows cover the same positions. Searching alternative alignments recovered ten correct positions on HD446, HD454 and HD480. The stricter method still confused 牝 (*pìn*) with 于 (*yú*) on HD459 and 于 with 丁 (*dīng*) on HD490. Both mistakes had at least eight outside examples for the mapping.

We could locate 67 of 207 unassigned positions. Twelve involved source symbols that recurred in at least eight other groups. None had the required independent known matches. Four apparent alignments for the sign after 王 (*wáng*, king) belonged to another written form in the same catalogue family. The more specific form identifier keeps them separate.

## Reading order and photographs

The end-of-passage study used 114,805 training windows from 3,530 families. Forty-two proposals across 35 held families yielded 33 usable locations and 32 additional correct links. Twenty-nine gains came from longer passages. Two extended the context of unassigned signs on H32427 and H35370. Drawing alone yielded the same 32 gains at the same proposal count. Earlier detectors had seen some plates.

An interior check reduced unusable additions from 37 to 25 on a separate 2,245-plate panel. Net link gains also fell from 133 to 105. Two crossings on H1001 and a further crossing and exposed split on H25074 explain why automatic order stays unchanged.

Twelve museum originals stay local. Eleven are available for inspection, including five comparisons covering 18 numbered groups. H32329 has a visual match without a verified accession cross-reference. Similar inscriptions on H10405 and H10406 remain separate. No museum image supplied a new training answer or vote.

[Sources and rights](sources.md) · [Reproduce the comparisons](../notebooks/13-wider-vocabulary.ipynb) · [Previous study](V5-Patch-69.md)
