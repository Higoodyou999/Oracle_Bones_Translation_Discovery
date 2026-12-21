# When a blank already has a reading

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-23.json)

**V5 Patch 23** · Shang grammar and passage translation

Five instances of the same sign were blank in our local catalogue. In three passages a lord asks for something. In two others the item accompanies a sacrifice. Could the same word fit both uses?

## The missing grain

On three of the five drawings paired with rubbings, the visual model found a cereal-like top and a lower part resembling 米 (*mǐ*, rice). The grammar model favored an action in all five contexts. The two clues disagreed.

We recorded those predictions before checking Adam Schwartz’s edition of the Huayuanzhuang East inscriptions. He reads the item as **黍 (*shǔ*, millet)**. The five appearances represent three objects and two settings.

| Record | How the word is used in the edition |
| --- | --- |
| [HD218 · HYZ 218.1–2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=232) | Two proposals about Lord Jīn asking the royal consort for millet. One singles out today. |
| [HD379 · HYZ 379.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=335) | A similar request raises a question about whom to summon. |
| [HD416 · HYZ 416.4–5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=354) | Millet from a royal source accompanies livestock in a proposed offering to Ancestress Gēng. The wording repeats. |

The reader preserves the blank and shows the edition’s interpretation separately. **Credit for the reading belongs to the edition.** Two independent rice examples supplied the training shape, and the rubbing alone never gave rice as the top match for the base. Recognizing part of a character cannot establish a crop species.

The grammar result shows why genuinely unfamiliar words are difficult. On other bones the model assigned 21 of 39 known cereal positions to the cereal category. When the corresponding words were excluded from training, that fell to **1 of 39**. These categories use common functions of written labels. A word can have more than one use.

## A question about the next ten days

The working sense of **旬亡□** (*xún wú* □) is “Will the next ten days pass without trouble?” An idiomatic modern paraphrase is **來旬能否平安？** (*Lái xún néngfǒu píng’ān?*). We can propose the meaning of a question while leaving its last word open.

The ordinary grammar model chose the harm label for all 76 examples across 35 groups of related objects. Once we removed every training group containing 旬 (*xún*, ten days), the same model family chose harm 36 times, 尤 (*yóu*) 31 times and other labels nine times. These are predictions, with no known answer for the disputed slot.

Both 禍 (*huò*, misfortune) and 憂 (*yōu*, concern) fit parts of the evidence. [Zhang Weijie’s discussion of H3755, example 27](https://www11.ihp.sinica.edu.tw/storage/w2_file/2818edwNiXV.pdf#page=18) uses 憂 in a passage with a report of fire. A real calamity can follow a question phrased in terms of concern. The later event alone cannot choose the sign’s spelling.

### Nine exceptions

A separate warning asks a reviewer to inspect unusual endings before accepting a familiar formula. On a retrospective comparison, the revised warning found two more exceptions while raising fewer false alarms.

| Review set | Earlier warning | Revised warning |
| --- | ---: | ---: |
| Nine exceptional spellings | 6 / 9 | 8 / 9 |
| Ordinary endings flagged | 17 / 221 | 8 / 221 |
| Closest lookalikes within those controls | 8 / 8 | 5 / 8 |

The missed exception was on H33282. A flag calls for inspection. It does not establish what the sign meant.

## Which signs remain open?

The review covered **502 catalogue forms** at **1,816 positions**, plus a separate check of 813 marks with missing or disputed labels. Three examples meet the reader’s criteria for close study.

- **H1448** places an action before the ancestral name Dà Jiǎ. An offering or petition is plausible. The exact action is open.
- **H30073** associates a two-part sign with rain. A ritual or an object prepared for it would both fit.
- **HD280** contains a form resembling two linked people. A paired performance is an existing proposal. The image alone cannot establish it.

H33348 remains on hold because the competing readings involve a possible place, a recipient or a date. The short list reflects the material checked so far. No new word is confirmed.

## Reading order

**When sign locations are provided**, we can shuffle the signs on each page and hide their labels, order and passage boundaries. The test covers 14,546 positions in 2,443 passages on 1,510 pages. The page count includes related views of 1,485 object groups.

| Input | Correct links out of 12,103 | Exact passages | Links across passages | Neighbors separated |
| --- | ---: | ---: | ---: | ---: |
| Layout alone | 10,610 | 1,406 | 374 | 974 |
| Rubbing | 11,275 | 1,870 | 213 | 489 |
| Rubbing and drawing | 11,344 | 1,920 | 175 | 481 |

The drawing helped recover 50 more complete passages in total. For 689 passages where every sign was in the model vocabulary, both order and labels were correct on 417 from rubbings and 521 with drawings. Repeating the shuffle preserved the paired links on every page.

**When both locations and order are provided**, grammar corrected 323 labels and spoiled 29 on rubbings. The total rose from 3,382 to 3,676 correct out of 3,988 signs. This test uses 679 fully labelled passages of at least three signs.

**When the system must locate the signs itself**, the 994-page comparison is harder. A small correction on H23284 recovered one link, taking the reader to 5,082 correct links and 665 fully ordered passages. A later experiment reduced crossings from 105 to 75, but raised unnecessary splits from 232 to 1,108. We kept the earlier result. The same page can appear in more than one experiment, so their totals cannot be combined.

## In the reader

The local reader compares 202 ranked readings from 137 object groups and provides 329 phrase entries. English interpretations, Traditional Chinese paraphrases and modern pinyin appear alongside the source images. The 17,150 historical passage ranks are preserved. The reader’s evidence ranking measures the support for an interpretation.

[Measurement definitions](evaluation.md) · [Source handling](sources.md) · [Previous study](V5-Patch-22.md)
