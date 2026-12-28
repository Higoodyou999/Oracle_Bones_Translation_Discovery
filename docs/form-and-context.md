# Form and context in unfamiliar signs

[Research guide](README.md) · [Notebook 28](../notebooks/28-form-and-context.ipynb) · [Aggregate results](../results/V6-form-and-context.json)

> **Follow-up on 𠬝.** With more than actions to choose from, support for 伐 fell from seven to three of the same 15 sources. [Revised comparison and published uses](source-agreement.md#an-earlier-action-analogy-revised)

**An image boundary can change the proposed word.** At the edge of H32318, one box contains the outline of 羊 (*yáng*, sheep). Another box contains a small mark that could belong to it. The original and wider views led to different results. This case exposed a weakness that we could measure on known signs before considering a translation.

## One animal, two boxes

We trained on three written forms, 牛 (*niú*, cattle), 牡 (*mǔ*, male) and 牝 (*pìn*, female). Ten small networks learned from scratch, two per fold. We held out related views together and reserved all 37 source groups in the follow-up comparison. No sheep example trained these networks.

| Catalogue form | Correct on the original | Correct from width and height alone | Kept after agreement and score checks | Wrong among kept |
| --- | ---: | ---: | ---: | ---: |
| 牛 | 380/383 | 246/383 | 360 | 0 |
| 牡 | 18/24 | 15/24 | 12 | 0 |
| 牝 | 24/32 | 20/32 | 18 | 1 |
| 羊, transfer check for an unmarked form | 111/114 | 32/114 | 89 | 0 |

We found 16 marked forms with a clear gap in the drawing. Keeping only the larger part in both views reduced exact matches from **14/16 to 1/16**. Fourteen confident errors passed the cutoff. In the other direction, adding an unrelated neighboring sign to 348 plain forms reduced agreement from 345 to 126. That produced 47 confident errors.

On H32318 the original crop favored an unmarked form. Adding the box on the right changed the drawing toward the marker associated with 牡. The rubbing still favored a plain outline. Six of seven adjustments to the wider crop favored a marker, but none passed the score and agreement checks. Each of three other extensions favored an unmarked form at all seven settings. The extensions include incidental parts of nearby signs. **All these tests concern one position on one object.**

公羊 (*gōngyáng*, ram) is a known convention worth comparing. The [CUHK entry for 牡](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%89%A1) discusses side marks. [Schwartz, inscription 243.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=254) distinguishes rams and ewes in two neighboring groups of five. Another form filed with H32318 is read as an ewe in [178.10](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=206). Its image failed the crop check and did not enter the comparison. These parallels motivated the boundary test. They cannot confirm which animal appears on H32318.

## Improving recognition across written forms

We trained three paired image networks on 6,796 positions and two sentence encoders on 8,340 masked positions. The test held out 170 spellings and their connected catalogue families. References, training, evaluation and research groups were separate. The gallery had 2,516 positions covering 873 spellings. The target letter and repeats of its connected family were hidden in the sentence.

| Test | Images | Images with sentence | Change |
| --- | ---: | ---: | ---: |
| All test positions | 233/531 | 247/531 | +14 |
| Different catalogue subtype | 198/413 | 206/413 | +8 |
| One subtype with two to six available sources | 35/118 | 41/118 | +6 |
| Longer passages | 118/246 | 125/246 | +7 |
| Groups outside the earlier retrieval studies | 12/21 | 11/21 | −1 |

Only the middle two rows partition the full test. The other subsets overlap. The full change was 28 gains and 14 losses, or +2.64 percentage points. The 95% interval was +0.39 to +4.95 points from 4,000 paired resamples by spelling. Reversing the query context gave 226 correct. Keeping direct comparisons with neighboring signs but removing the learned text score gave 252. We retained the original model for research so this secondary comparison could not select a winner on the test set.

On 329 positions we could switch only the references for the correct spelling, keeping their count and the other choices fixed. Having the same subtype available improved 89 positions and hurt 28, moving the total from 153 to 214. The new examples have their own image quality and sentence context. The experiment does not isolate the effect of a particular stroke. Deliberately sampling more subtypes during training alone reduced first choices from 206 to 194 in the matched pair of image networks.

### Two kinds of disagreement

The combined model accepted only 20/531 positions. Eighteen matched the catalogue. Only two of four accepted sparse cases agreed. Removing the full family from the references still produced three accepted matches on 531 trials.

* **H181** scored as 𰋶 and retrieved 嘉 (*jiā*). [An earlier reading of H181](https://www.suibun.net/single-post/2019/01/09/009-e4-ba-95-e7-94-b2-e9-aa-a8-e6-96-87-e5-ad-97365) and [CUHK’s discussion of the graph](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%98%89) were already in our notes. 嘉 appeared in fitting even though 𰋶 and its listed alternatives were held out. We kept the official mismatch. Excluding both test occurrences of 𰋶 leaves 18 exact matches among 19 accepted on 529 trials.
* **H23035** scored as 虫 and retrieved 害 (*hài*). Visual resemblance did not justify changing its reading. Removing all groups whose plate appeared in earlier project notes still left this mismatch. In that subset, image and sentence together matched 218/469, compared with 208/469 from the images.

### Correction to the missing-answer study

[Notebook 27](../notebooks/27-missing-labels.ipynb) removed the primary scoring key. Five of its nine repeated alternatives already appeared in the catalogue under the corresponding parent. These were 且 and 祖, 佑 and 又, 巳 and 子, 月 and 夕, and 禱 and 𠦪. We reused the original scores and also removed each parent's directly listed single-character alternatives.

| Hidden references | Same first choice on at least eight sources | Both views agree | Also above cutoff |
| --- | ---: | ---: | ---: |
| Primary key | 19/73 | 9/73 | 0/73 |
| All direct spellings | 13/73 | 4/73 | 0/73 |
| Direct spellings, longer passages | 5/38 | 1/38 | 0/38 |

The remaining repeated comparison in longer passages was 其 (*qí*) with 箕 (*jī*, basket). H12453 places 其 between a negative and 雨 (*yǔ*, rain). The same three signs occur 56 times on 54 plate records, grouped into 51 sources. The [graphic relationship](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%85%B6) and the [grammatical role in rain formulas](https://ejournal.press.ntu.edu.tw/index.php?act=Article%2Fview%2F8248) answer different questions.

## New words

**No new translation met the evidence requirements.** Ten of 1,906 usable unmapped positions passed the image and sentence rule. Six proposed 畢 (*Bì*) in contexts compatible with a person and all used the same reference. Two proposed 禱 (*dǎo*, pray) in a previously studied group. Another proposed 缶 (*fǒu*) in a possible name position. H32318 is the crop case above.

| Plate | Reading under consideration | Rank from images | Rank with sentence |
| --- | --- | ---: | ---: |
| H32742 | 旬 (*xún*, ten-day period) | 28 | 15 |
| H32742 | 暮 (*mù*, dusk) | 65 | 86 |
| H4493 | 宜 (*yí*, proposed rite) | 194 | 62 |
| H4493 | 尞 (*liáo*, compared with 燎, ritual burning) | 652 | 345 |

These ranks use 873 labels. The earlier comparison uses 671, so its ranks are separate.

We also tested 25 possible action labels using masked words and grouped cross-validation. First choices matched 1,128/2,558 positions and just 10/75 on four rare actions. Pooling longer contexts put the right action first for 14 of 15 audit groups. Six cleared the stricter checks. When we trained again without each right answer, 祭 (*jì*, sacrifice) still passed in place of 祼 (*guàn*, ritual libation).

For 𠬝, seven of 15 sources supported the analogy with 伐 (*fá*) across six immediate patterns. For 㚔, four of 15 favored 獲 (*huò*, capture). A list of actions cannot distinguish a ritual action from a person involved. That distinction needs a separate test before either can be proposed as a translation.

## Materials and verification

[OBIMD](https://www.nature.com/articles/s41597-026-06967-0) provides the paired images and catalogue metadata. The earlier removal experiment also uses [HUST-OBC](https://arxiv.org/abs/2401.15365). Source groups approximate independence. A separate redrawing or a scholarly equivalence missing from the catalogue can evade these checks. The [notebook](../notebooks/28-form-and-context.ipynb) recalculates the comparisons from public counts. Run `python tools/check.py` to validate the tables. Original scans, individual records, model weights and restricted data remain local.
