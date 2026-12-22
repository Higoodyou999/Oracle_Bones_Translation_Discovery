[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-39.json)

# The dark horse and a disputed verb on HD191

**V5.6.7** · A possible reading, two image matches and a test that changed the ranking

Six questions on one shell end with the same uncatalogued form. What changes is whether the horse is used in daylight, whether it is named at all and whether the speaker predicts the event or rules it out.

| Passage | Proposed reading | Modern Mandarin | Working English |
| --- | --- | --- | --- |
| HD191.2 | 其日用騩不〔躓〕 | qí rì yòng guī bù zhì | If used by day, will the dark horse keep its footing? |
| HD191.3 | 弜日用不〔躓〕 | jiàng rì yòng bù zhì | If they refrain from using it by day, will it avoid stumbling? |
| HD191.4 | 騩其〔躓〕 | guī qí zhì | The dark horse might stumble. |
| HD191.5 | 騩不〔躓〕 | guī bù zhì | The dark horse will keep its footing. |
| HD191.6 | 其〔躓〕 | qí zhì | It might stumble. |
| HD191.7 | 不〔躓〕 | bù zhì | It will avoid stumbling. |

The brackets mark [Adam C. Schwartz’s proposed reading, notes 311–312](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=218). The grammar and comparison of strokes help us test the idea. **The model did not recover 躓 on its own.** This character was absent from its candidate lists. All six examples come from a single shell. There is no report that a horse fell.

The [opening question](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=217) names a 騩 (*guī*), a horse with a slightly black coat. The [Ministry of Education entry](https://dict.variants.moe.edu.tw/dictView.jsp?ID=75921&q=1) gives a later lexicographic parallel. In the traditional analysis, 馬 (*mǎ*) indicates the animal and 鬼 (*guǐ*) helps with the sound. In this context 用 (*yòng*) means putting the animal to use. A final endorsement with 用 is absent from all six questions. Schwartz places 受貞 (*Shòu zhēn*), possibly a test by a diviner named Shou, at the end.

## Which characters fit the drawing?

| Candidate | Why it matters | What is missing |
| --- | --- | --- |
| 躓 (*zhì*, stumble) | Schwartz interprets the lower figure as a foot and compares the remaining strokes to an abbreviated phonetic associated with 質 (*zhì*). | A second independent context that distinguishes stumbling from other movement. |
| 震 (*zhèn*) | First named match of 1,781 in the large paired image search. H18257 is a nearby form in the smaller local search. | One repeated neighbor on H18257 provides little independent support. Its passage is incomplete. |
| [䟴 (*zhèn*)](https://dict.variants.moe.edu.tw/dictView.jsp?ID=104951) | Second in the large search and first when a reference series is removed. The dictionary gives a sense involving movement. | A link between the later character and the Shang sign. |
| [𬅾 (U+2C17E)](https://www.unicode.org/charts/PDF/U2B820.pdf#page=32) | A comparison found after the component search. 辰 (*chén*) sits over 止 (*zhǐ*). The [GZJW source](https://www.unicode.org/reports/tr38/tr38-23.html) is a bronze index. | The sounds of the individual components cannot supply the sound of the whole. |
| [䟔 (*bó*, also *fù*)](https://dict.variants.moe.edu.tw/dictView.jsp?ID=104838) | A later dictionary comparison. With the *bó* reading, falling forward is possible. | It leaves the hand unexplained. It came from follow-up reading after the image test. |
| 禍 (*huò*, harm) | The form on H16915 narrowly leads the smaller local search. | A lower bar found in 662 of 749 drawings of the sign is missing from all six horse drawings. Three rubbings give conflicting results. |

The strongest overall match in the large search, **X-523**, has no reading. It may include copies of the very same material. The score of 0.690 versus 0.564 for 震 is a measure of visual resemblance. It has no direct interpretation as the probability that a word is correct.

## A foot, a hand and a side stroke

We tested the automatic separation of components first on familiar signs. Of 141 controls expected to contain a foot, 114 had a separable lower group. The drawing model put 止 (*zhǐ*) first in 95 of those 114. Among 962 other controls it could isolate 110 pieces and placed 止 first on none of them.

On HD191.2, .3, .5 and .6, the lower parts placed 止 at ranks **1, 1, 1 and 2**. For the rest, 辰 (*chén*) ranked **1, 1, 4 and 5**. None of the four rubbing-only lower pieces returned 止 first. The two other drawings were too connected to give a reliable separate score.

After reading the edition we ran a narrower test on the upper pieces. Three drawings split into two clear parts. On one side the leading match was a hand-like figure, 左 (*zuǒ*) or 又 (*yòu*). On the other it was 卜 (*bǔ*). Of 517 whole control signs labelled 卜, 467 matched. Schwartz observes that the side stroke turns toward the hand, even where the usual direction for a divination sign would differ. Component recognition alone cannot decide the ancient spelling.

## Why the model suggested death

Across 2,754 held-out groups the text models improved from 666 correct with the first occurrence to 782 with shared context. Repeated groups improved from 312 to 439 of 1,067. Only **3 of 12** groups with opposing wording were correct. The models returned 死 (*sǐ*, die) 13 times and were right only three times.

For the six charges together, the leading words were 雨 (*yǔ*, rain), 死 and 用 (*yòng*, use). The model had no way to select the proposed verb 躓. Substituting the common 馬 for the rare 騩 made seven of eight context models predict 死.

Removing [HD126.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=181) and [HD288.5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=289), two other questions about horses and death, pushed 死 down to third. The word for horses in the second passage is an editorial restoration. A different passage, [HD157.7](https://www.academia.edu/43303720/The_Oracle_Bone_Inscriptions_from_Huayuanzhuang_East_Translated_with_an_Introduction_and_Commentary), puts the negative test and the lord’s contrary prediction in a single line. None of these examples establishes death on HD191.

## Known signs and independent tests

- Three image models trained on Heji examples compared Huayuanzhuang signs to 12,486 labelled references covering 925 characters. Combining separate image scores improved the number right in 720 repeated test groups from 582 to 622. With singletons included, 1,258 of 1,589 were correct.
- In the larger image collection, 1,067 of 1,489 groups with a named reference were correct. Allowing unnamed groups to compete reduced this to 963. A further 100 were outside the named vocabulary. Reference books can reuse the same images. These scores describe retrieval.
- Sixteen GPU language fits compared the effect of sharing context, removing the two horse records and simplifying the animal name. Independent objects and connected passage families were kept together in the tests.
- In the date on HD191 the catalogue and image model favor 戌 (*xū*). The edition reads 戊 (*wù*). Of 194 lines containing 卜 in the second box, 179 begin with one day stem. The reader follows the edition and retains the alternative.

## Five signs in two rows

On H4077 the imported sequence 我方亡其祸 interleaves two fragments. Both layout methods group **1, 3, 5** as 我亡禍 (*wǒ wú huò*, we will suffer no harm) and **2, 4** as 方其… (*fāng qí*…). [Tianyitang, entry 11605](https://eoracle.asia/) indexes H4077.2 and H4077.3 separately. The last glyph uses a special font in that index. The spelling 禍 follows the local label. Which passage came first is open.

| Layout method | Recovered synthetic interleavings | Wrong grouping | Missed | False splits of 263 intact lines |
| --- | ---: | ---: | ---: | ---: |
| Distance | 50 / 63 | 1 | 12 | 3 |
| Geometry network | 56 / 63 | 1 | 6 | 13 |

The 326 tests come from 251 reserved objects. The new model recovers more mixed lines and breaks more intact ones. The correction remains a local review. No global reordering was applied.

## Reader changes

Eight ranked cases cover 29 positions in 17 passages. The dictionary gains 16 entries, with proposed spellings counted separately. A component view remains readable even on a device without the rarer fonts. The original transcription and all 17,150 passage ranks remain available.

**What could change the result?** A different bone with the same hand, lower foot and side stroke in a phrase that also occurs with a securely read movement verb. Another photograph or tracing of HD191 would improve visibility but would still count as the same object.
