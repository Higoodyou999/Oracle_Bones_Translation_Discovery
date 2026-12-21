# V5 Patch 19 · A crescent that can date a charge

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-19.json)

**The best new reading is on H12538.** The source writes 夕 (*xī*) twice. The first follows 今 (*jīn*, now). The second follows 三 (*sān*, three) after the weather statement. Our working translation is **“Third month. The charge asks whether it will stay dry tonight.”** We leave both reference labels in the catalogue. In the interpretation we provisionally read the last crescent as 月 (*yuè*, month).

The same distinction matters for **H33348**. One published transcription reads the disputed sign as the seventh month. The lower part does resemble a crescent. The opening of the line has three strong ritual parallels. The tests below leave a recipient as the leading explanation, a month and a location possible, and the name unknown. No newly deciphered sign is claimed.

## How the month comparison emerged

In looking for seventh-month forms to test H33348, we found 58 explicit examples in 54 related groups. Of these, 21 are inside a single box and 37 use two boxes. We found another 25 cases labelled seven followed by 夕 (*xī*). We compared the actual words, drawings and rubbings before consulting accounts of how the two characters developed.

| Records | What agrees | What changes |
|---|---|---|
| H16712 and H16713 | Guǐhài day, the entire ten-day charge and seven | The last label is *xī* or *yuè*. The images show different fragments. |
| H16738 and H16736 | Guǐchǒu day, diviner Bīn, the charge and nine | The two last elements are separate in one record and grouped in the other. |
| H16732, two lines | Guǐhài day, Bīn, the charge and eight | The same contrast occurs twice on one object. It counts once as object evidence. |
| H30107 and H30109 | Hé’s charge about the king encountering no rain, followed by seven | The days are consecutive. These fragments are part of one reconstruction. |
| H12538 and H12560 | Tonight comes before rain and a numeral follows the charge | H12560 has an explicit fourth month. The third month on H12538 remains an interpretation. |

The exact wording comparison gives three matched pairs, two on different archive objects. Related fragments can still be missing from the join records. The archive preserves each spelling. The revised reader annotates **nine particular positions** and leaves the other occurrences untouched. The [CUHK character entry for 夕](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%A4%95) and [National Taiwan University’s account of the crescent forms](https://case.ntu.edu.tw/blog/?p=43290) support the historical overlap. Neither source verifies these nine decisions individually. Compare the [ten-day divinations with month labels](https://rc019.ndhu.edu.tw/var/file/56/1056/img/2548/139052241.pdf#page=14).

### What grammar can and cannot decide

We hid complete expressions, including numerals or the word for now. Four object-group splits excluded the same local masked wording from fitting. The three choices were an explicit numbered month, an expression for tonight and a named or site expression following 于 (*yú*). Three input variants used nearby grammar, positions and local formula words. Each used three independent fits on the GPU. We averaged the decisions on each position and counted it once.

| Held test | Model | Simple position rule |
|---|---:|---:|
| Numbered months | 649 / 685 | 610 / 685 |
| Tonight | 30 / 37 | 37 / 37 |
| Terms following *yú* | 649 / 655 | 655 / 655 |
| Total | 1,328 / 1,377 | 1,302 / 1,377 |
| Mean recall across the three groups | 91.64% | 96.35% |

The simple rule takes a preceding *yú* first, otherwise calling an ending a month and an interior expression a night. It did better when the classes received equal weight. The neural models helped primarily with months. The labels are linguistic proxies. This test does not measure translation correctness on ambiguous text.

On 70 further reserved controls, 55 choices were right. On H12538, all 36 fits identified the first expression as night and preferred a month for the final pair. The 36 fits share data and assumptions. In particular, **all five known months immediately after *yú* were missed**. The same model’s preference against a month on H33348 therefore has little diagnostic value.

## Is the H33348 sign a month?

[Zhou Zhongbing’s comparison of the forms and their transcriptions](https://www.sohu.com/a/381551647_488717) records competing identifications, including a seventh month, and favors an ancestral explanation. This prior discussion motivated the calendar tests. We did not train on the proposed answer.

1. **Recognize a numbered month.** Three GPU encoders trained on 8,635 paired examples, with 3,959 development examples. Every explicitly labelled seventh month was held back. The cutoff used the upper 2% of development scores on comparison cases. The test found 190 of 204 labelled months, including 17 of 21 compact and 33 of 37 separate seventh months. It flagged 94 of 4,160 other examples. That comparison pool includes numeral-plus-*xī* labels, some of which may function as dates. On H33348 the average narrowly passed. The drawing passed and the rubbing failed. Only one of three paired fits voted yes.
2. **Check seven and the crescent separately.** We withheld all 58 seventh months and all 25 seven-plus-*xī* cases from this fit, including related views. The training material included just 13 isolated examples of seven. A fixed series of upper and side splits examined the two parts. At a cutoff set from the upper 1% of development scores the test found 36 of 58 seventh months and 16 of 25 seven-plus-*xī* examples. It also called 28 of 4,334 comparison cases, including one of 149 other months. H33348 looked similar below, but the top did not read as seven. Missing 22 known dates is reason to keep the alternative open.

The two image tests ask different questions. Neither one supplies a word by itself. The second also uses drawing coordinates for both views, so it is not a fully independent rubbing-only comparison.

## A recipient, a place or a date?

The opening 其尞于 (*qí liáo yú*, “should a burnt offering be made to …?”) has three other complete fillers in this search.

| Record | What follows the opening | Reading |
|---|---|---|
| H32161 | 河 (*Hé*) | The River |
| H32358 | 㘡, conventionally 上甲 (*Shàng Jiǎ*) | An ancestor |
| H33331 | 岳 (*yuè*) | A peak or mountain power |

The [published reading of H32358](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/12_01.pdf#page=19) and [Southwest University’s discussion of the enclosed ancestral name](https://chinesekelkip.swu.edu.cn/info/1060/1433.htm) support the second comparison. On H33286, consecutive petitions for grain name Shi Ren and the River respectively. [Qiu Xigui discusses the grammar of *yú*](https://www.fdgwz.org.cn/Web/Show/1227). A [study of Shang petitions for rain](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART002664762) describes both natural and ancestral recipients.

Two separate charges on H33348 ask whether high water will arrive. That gives a possible context for a rite without proving the same event or recipient. See the [paired clauses in the Bulletin of the Institute of History and Philology](https://www11.ihp.sinica.edu.tw/storage/w2_file/2999iYzAZtj.pdf#page=16) and [CUHK on 各 (*gé*) as a verb of arrival](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%90%84).

Three checks limit the proposed reading.

- A model for possible recipients, sites and times got 542 of 712 held examples right against a simple rule’s 571. On H33348 it chose a name in 35 of 36 fits. It also called all six ritual sites and all nine ritual time expressions names. Unanimity would be misleading.
- A four-way test of river or peak words, ancestors, directions and sites got 388 of 623 right. Always choosing ancestor gets 427 right. Mean recall was 39.61%. It selected the river or peak class on H33348, a site on H30178 and an ancestor on H30681. Sites remain outside the active unknown-sign list.
- The three related contexts share two known possible followers in a looser search. In 19,862 of 50,000 frequency-matched comparison draws, at least two words also fit. That overlap cannot identify the missing word.

### Reading the last two positions

The original order ends 即尞 (*jí liáo*). All 30 direction fits preferred 尞即 (*liáo jí*), as in Zhou’s reading. With the preceding seven positions supplied, the ensemble chose the right direction on 1,599 of 1,686 known endings. The simple shift rule got 1,578 right. Both got 23 of 24 similar layouts right. This is a local direction check. It does not establish the order of an entire rubbing.

A separate test asked whether to attach the pair to the preceding charge at all. Nineteen of 20 fits favored attachment. On similar layouts, 43 of 49 continuations were retained and one of 28 unrelated examples was attached. Only one negative was itself a separate two-sign passage. The reader lets the user inspect both orders while preserving the original reference.

## Searching beyond an archive code

The three catalogue examples of the open shape failed a separate identity check. That check accepted 25 of 58 true known trios and 14 of 58 trios containing close lookalikes. For a broader search we used H30178 and H33348 as examples, then ranked 1,324 candidate positions under five views.

| Candidate | Both | Drawing | Rubbing | Top hidden | Base hidden |
|---|---:|---:|---:|---:|---:|
| H30681 | 1 | 2 | 1 | 6 | 4 |
| H33286 | 17 | 11 | 76 | 3 | 161 |
| H30171 | 90 | 417 | 18 | 2 | 60 |

H33286 was nominated by a published comparison. H30171 surfaced in the image search. Hiding the top reduced correct first choices from 22 to 17 on 58 known controls. The apparent match on H30171 therefore needs intact examples. A high relative rank is compatible with failing an absolute identity test.

In another test against 600 reference labels, the visual models got 624 of 946 held first choices right. They accepted 118 and were correct on 109 of those. They also accepted four of 234 labels missing from the gallery. Candidate 㚔 on H30171 and 嘉 (*jiā*) for the first opening on HD280 and its possible parallel on HD293 all remained below the cutoff. None replaced an open sign.

## Reader and record

The local reader has **32 ranked interpretations on 26 records**, 291 position notes and 20 additional entries in a 276-entry phrase dictionary. It retains the prior English and the original transcription. Pinyin is a modern reading aid. The main 17,150 scores, 196 verification grades and 19 paused place groups remain unchanged. Two known-sign grammar entries and three interpretations in the visual comparison changed to agree with the revised readings. No training images or model weights are included in the public results.

[← V5 Patch 18](V5-Patch-18.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 20 →](V5-Patch-20.md)
