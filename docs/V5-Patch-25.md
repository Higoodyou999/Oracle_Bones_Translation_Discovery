# Can another passage restore a missing sign?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-25.json)

**V5 Patch 25** · Shang grammar and passage translation

On **HD226**, three short passages record an offering on the same day. Two name its recipient as **妣丁** (*Bǐ Dīng*, Ancestress Dīng). The local catalogue leaves the corresponding position blank in the third.

Our model compared the shape, neighboring words and position with signs elsewhere on that bone. All five runs suggested the same name. [Adam C. Schwartz’s edition, entries 226.2–4](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=237), also names Ancestress Dīng there. We restored the reading in the local interpretation and preserved the catalogue gap. The following animal is a separate sign.

## When agreement misleads

On **H30528** the model also agreed five times. It copied **不** (*bù*, a negative) into a question about the king. The reference passage uses the same label for two signs with different shapes. One appears before a question about auspiciousness, the other before a phrase about encountering rain.

The [concordance](https://eoracle.asia/) assigns the same unresolved identifier, B220, to the earlier sign in both passages. The later negative remains clear. [Sun Yabing, example 20](https://www.aisixiang.com/data/190945.html), proposes a dance to stop rain. A [discussion of royal rites on page 223](https://bdcl.nccu.edu.tw/uploads/chapter_file/file/6499d06a36737600804fed99/%E5%86%8D%E8%AB%96%E7%8E%8B%E8%B3%93%E5%8D%9C%E8%BE%AD%E4%B8%AD_%E8%B3%93_%E7%9A%84%E5%90%AB%E7%BE%A9.pdf#page=3) questions an older banquet interpretation. The reader leaves the action unnamed. A match can carry a catalogue mistake across the same bone.

**H35361** illustrates a different limit. Two lines count people and cattle in the same order. The rare form **𣪌** ranked first in all five runs, but only four passed the threshold. [Jao Tsung-i’s printed examples on page 8](https://www.cuhk.edu.hk/ics/clrc/scl_10/jao.pdf#page=8) connect the form with a striking action. This was a previously noticed parallel. Its meaning and pronunciation remain uncertain.

## The test behind the comparison

We hid a known sign and searched only other passages on the same object. The test excluded its spelling from the visual model’s training fold. We fitted a second model to rank matches and let it skip a position when either the score or its lead over another spelling was too small. Both thresholds were fixed before scoring. These two panels use separate groups of objects.

| Outcome | Test | Reserve | Combined |
| --- | ---: | ---: | ---: |
| Positions with the correct spelling elsewhere | 1,616 | 1,194 | 2,810 |
| Positions without a match | 2,214 | 1,995 | 4,209 |
| Right answer | 1,143 | 892 | **2,035** |
| Wrong answer | 15 | 20 | **35** |
| Skipped | 2,672 | 2,277 | **4,949** |

The model recovered **72.4%** of the available references. It was correct in **98.3%** of its attempts. In 33 of 35 errors the correct answer was absent. A shape-only comparison recovered 1,789 references with 30 errors. On words outside our separate 243-label classifier, the combined method attempted only 54 of 498 cases and got 51 right.

For the 568 catalogue gaps, we required agreement above threshold from all four models trained with different words withheld and a fifth with wider coverage. Only HD226 and H30528 passed. The models share training examples. Two cases cannot establish a general success rate on gaps.

## Resolving disagreements in the catalogue

A second experiment used supplied positions and passage order to identify familiar signs on other bones. A model trained on 39,186 positions chose among 243 familiar labels. Its best combined rule on calibration mixed drawing, context and a model that also saw the rubbing. Both panels have appeared in earlier studies, but the new models did not train on them.

| Input | Test | Reserve | Correct out of 12,468 |
| --- | ---: | ---: | ---: |
| Rubbing | 5,872 | 4,429 | 10,301 |
| Drawing | 6,759 | 4,972 | 11,731 |
| Two image scores | 6,744 | 4,972 | 11,716 |
| Surrounding words | 3,044 | 2,239 | 5,283 |
| Combined | **6,925** | **5,100** | **12,025** |

Adding context and a joint model corrected 376 image-only errors and introduced 67. One individual training run beat the selected rule by five correct answers. We kept the rule chosen before testing. These results measure recognition with known positions, neighboring signs and reading order. They do not measure full translation or discovery of new words.

We also compared six disputed pairs. Each side needed at least ten known examples and 70% accuracy in a direct choice. Both training runs then had to choose the same label from all 243 options on both images.

- **Two dates passed.** The evidence favors 庚午 (*gēngwǔ*) on H15829 and H5291, and 乙巳 (*yǐsì*) on H13448 and H12926. These are days seven and forty-two in the [sixty-day cycle](https://www.hko.gov.hk/tc/gts/time/stemsandbranches.htm).
- **One crop question remains open.** On H22345 and H9993, the images favor 舞 (*wǔ*, dance) while the wording favors 黍 (*shǔ*, millet). [A museum parallel](https://museum.sinica.edu.tw/collection/32/item/1213/) supports a question about the millet harvest. The test had only eight examples of dance. The two runs disagreed.
- **Two positions in one rite need different treatment.** [Qiu Minwen, printed page 135](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/13_06.pdf#page=7), identifies the final ritual term on H35438 as 衣 (*yī*), a joint offering. An earlier sign in the same inscription remains open. It is especially easy to misread in searchable text.

## How many independent witnesses?

We flagged **30 image pairs** for possible overlap, including six pairs with matching shapes across views and two partial matches. The broader screen also grouped catalogue associations as a precaution. That reduced 9,894 initial groups to 9,759 for the new tests. We preserved every scan. Neither similar drawings nor a shared reference alone establishes that two objects are the same.

Of 218 automatically aligned positions, 187 had matching labels and eight had different labels. Eighteen had a reading on one side only. Five had no conventional reading on either side. H17973 and H5644 no longer count as independent support for a recurring unknown.

- **Earlier result rechecked.** On 4,602 positions retained from [Patch 24](V5-Patch-24.md), image and context scores together recovered 1,383 broad categories, compared with 1,302 for context alone. The net advantage went from 83 to 81 after screening.
- **A limit on grouping unknowns.** When two known examples were paired with a random outsider, a shape test found the outsider 1,280 times in 2,074 trials. With a close look-alike, it succeeded 13 times and chose incorrectly 29 times in 2,081 trials. It skipped the rest. We kept this as a warning for review.

The local reader has **15 ranked comparisons** covering 39 signs in 37 passages. Thirty interpretations were revised. The existing 17,150 archive ranks remain available. No new decipherment is claimed.
