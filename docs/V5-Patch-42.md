[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-42.json)

# Two readings for a sign in the deer hunts

**V5.7.1** · The same unnamed form appears in two hunting records. The two halves swap sides. The drawings matched each other before we checked the published readings. We can now offer two Chinese words, with different consequences for the translation.

| Candidate | Modern pinyin | What the hunt would mean |
| --- | --- | --- |
| 昔所 | xī suǒ | Set out from the earlier location. |
| 昔刊 | Xī kān | Go by a place called Xī and cut trees. |

The working translation uses **所**. It gives a natural starting point after 從 (*cóng*, from) without assuming a named location or an extra activity. The cutting proposal is a genuine rival. The images alone cannot tell us what word a scribe meant. Neither interpretation is a new discovery by this project.

## The mirror test

On [HD35.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=122), a hunt on a Rénshēn day ends with a count of four deer. On [HD295.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=297), a forecast on Xīnyǒu is followed by a count of three. Each drawing chose the other above every named or unnamed candidate in the permitted gallery. Using both views gave the same result. Rubbings alone failed in both directions.

The search compared 3,366 positions with missing, disputed or unmapped labels against a collection of 87,489 paired images. It excluded the same object family and exact crop duplicates. There were **236 reciprocal pairs** with a stronger match than any named alternative. A pair can be two instances of a perfectly well-known character. Some search cases have other material in the visual training set. We reserve separate known cases for measurement.

An early guess of **占** (*zhān*, interpret a crack) came from part of the image. It was wrong as a working reading. The grammar model put 占 first at two actual examples on HD295 and ranked it 138th and 128th at the disputed positions. The model could not rank 所 or 刊 in that vocabulary. It helped eliminate a candidate.

[Shí Bīng’s analysis](https://www.fdgwz.org.cn/Web/Show/538) compares a precursor of 肩 (*jiān*, shoulder) beside 斤 (*jīn*, axe). The proposed reading is 刊 (*kān*, cut). After consulting the study we tested the parts against a broader reference set.

| Object | Rank of 肩 | Rank of 斤 | Position of the axe-like part |
| --- | ---: | ---: | --- |
| HD295 | 2 | 1 | Right |
| HD35 | 1 | 2 | Left |

These are **ranks for parts**, never whole-character identifications or probabilities. A reference can also share a source drawing. The printed edition attributes the reading 所 to He Jingcheng. [HD395+548.5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=342) repeats the date and wording of the first hunt. It supplies an additional example in the same context. We would learn far more from this sign in a different construction, such as a transitive verb with an explicit object. [Yù Suìshēng](https://wxs.swu.edu.cn/info/1024/1416.htm) discusses the grammar of the two forms of the hunting expression on HD35.

## Three further decisions

- **鹿 or 擒** (*lù*, deer, or *qín*, capture). The gap on HD295.4 contains an antlered form in the drawing. In all three views its best match on the same bone was the labelled 鹿 at the end of HD295.3. Lower ranks against other objects, 28th combined and 334th rubbing only, limit the inference. [Qián Wéizhēn, printed p. 12](https://clc.thu.edu.tw/download.php?dir=personal_seminar&filename=8b62df8338f0e93fc6c6a2be423fd52b.pdf&title=#page=12) supplies a capture verb in brackets. [Schwartz, HD295.4](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=297) gives one deer. The separate horizontal stroke above the animal is catalogued in a divination number group with a nearby two. The working draft leaves the number uncertain.
- **曰 and 昔** (*yuē*, say, and *xī*, earlier). Putting the little box and waves together retrieved 昔 first. The waves alone did too. The score of 0.750 fell below 0.956. We retain the separate speech verb and the unusual order discussed in note 452. This local reading of the waves does not replace 巛 (*chuān*) across the archive.
- **北 and [逐]** (*běi*, north, and *zhú*, pursue). Both were first in the cleaned drawing search on [HD381.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=336). The editor marks the pursuit as restored. A modern drawing may follow the restoration. The location next to the direction is left aside.

[HD234.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=244) repeats a forecast of a catch. On [HD289.7](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=291) a western approach has a rival reading 乂 (*yì*, cut grass). Using this disputed verb to verify 刊 would give an insecure proposal too much weight.

## Known signs first

| Test | Result |
| --- | ---: |
| Top label from drawing and rubbing | 1,102 / 1,356 |
| Second held-out sample | 663 / 802 |
| Expected component first, where separable | 163 / 361 |
| Larger gallery, eligible separable examples | 184 / 359 |
| Correct split-sign identification | 1,252 / 1,549 |
| Correct among automatically accepted split signs | 269 / 278 |
| Masked word in previously unseen frames | 5,250 / 13,433 |
| Masked word in Huayuanzhuang hunting passages | 24 / 120 |
| One missing word versus two | 7,291 / 9,890 |

Splitting was possible on 361 of 816 known signs in the first component test. The comparison uses a corrected count made before the disputed images were scored. None of 1,400 ordinary neighboring pairs passed the join threshold. Six of 2,800 repeated single parts fooled it. Without a reference divided in the same direction, only 2 of 28 known forms ranked first.

The text model answered 20 of 21 for 占, 1 of 22 for 擒 and 3 of 12 for 鹿. Its Windows process exited abnormally after saving. A fresh GPU process reproduced the 24,708 word and length test rows. All 124 leading query choices agreed on CPU and GPU. Agreement checks reproducibility. Historical accuracy remains a separate question.

## Passage order

The new page model saw 42,027 labelled positions on 3,294 training records. It learned from actual retrieval errors. All conditions start with supplied boxes. On the same 816 held-out multi-passage records there are 2,221 reference passages and 11,328 reference links.

| Method | Exact passages | Right links | Extra splits | Crossings |
| --- | ---: | ---: | ---: | ---: |
| Previous rubbing | 1,296 | 9,931 | 644 | 567 |
| New rubbing | 1,313 | 9,890 | 729 | 504 |
| Previous combined | 1,378 | 10,110 | 495 | 512 |
| New combined | 1,393 | 10,043 | 630 | 458 |

Complete passages improved and cross-passage links fell. More breaks cost correct links. A further step using neighboring transitions lowered combined exact passages to 1,285. We rejected it. With the disputed positions hidden, the new model grouped HD35.1 correctly but linked HD295.4 to the middle of HD295.3. The reader keeps reviewed boundaries.

## In the reader

Eight ranked cases cover 50 positions and ten passage drafts. Switch between the two translations, inspect the boxes and read 22 new dictionary entries. That brings the phrase collection to 526. The 17,150 archive ranks and source labels stay intact. No prediction has been promoted to a newly deciphered word.
