# Comparing written forms

[Research guide](README.md) · [Notebook 57](../notebooks/57-written-forms.ipynb) · [Counts](../results/V6-written-forms.json) · [Patch notes](../CHANGELOG.md)

**A familiar drawing can be a poor guide to another written form.** With three examples per choice, changing the reference drawings cost 61 of 323 correct first choices. Adding more alternatives revealed a second problem. An answer can look convincing when the nearest rival is missing.

## New words

**No new translation passed.** We reserve that status for a previously untranslated use of a sign that can be rendered in existing modern Chinese. These checks turned up a catalogue gap, a disputed ritual expression and an animal comparison.

| Position | Model result | Conclusion |
| --- | --- | --- |
| H31969 | 禱 (*dǎo*, pray) led in 128 of 128 redraws. It passed the stricter check in 39. | The Guoxuedashi transcription indexed at [Tiānyǐtáng](https://eoracle.asia/) under 50395 already gives this interpretation. |
| H5253 and H5280 | 去 (*qù*) led in 127 and 128 redraws. Both lost all strict support when the preceding 王 (*wáng*, king) was hidden. | The same formula recurs. All three original exemplars of 去 include 王. [Sun Yabing](https://www.aisixiang.com/data/190945.html) discusses H5253 and argues for a ritual to stop rain. We have no basis for translating this sign as the ordinary modern verb “to go.” |
| HD267, line 10 | The wider comparison favored 豕 (*shǐ*, pig). The updated model kept that exact choice in 21 of 128 redraws. | Published interpretations already differ. Compare [Schwartz, HYZ 267.10](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=274) and [the Tunghai table](https://clc.thu.edu.tw/download.php?dir=personal_seminar&filename=f9da2ed88d4f6eb1c96fd924a7d1043d.pdf&title=#page=3). Keep the species and sex unresolved. |

The initial wider screen covered 854 positions without a mapping plus 146 controls. Nine catalogue forms had eight or more independent examples in at least three contexts. None met the remaining requirements. Reranking the same positions produced three individual passes, the first two rows above. H5253 also repeats a prompt already represented in its group. A hundred redraws of one occurrence still represent a single observation.

## The same targets with different evidence

The first study reserved every candidate spelling from training. For each of 38 test words we compared the same query to three examples of its own catalogue subtype and, separately, to three of another subtype. References came from other linked sources. We excluded exact repeated target images, mirror copies and repeated masked windows across partitions.

| Reference type | Individual queries | Disjoint triples |
| --- | ---: | ---: |
| Same form | 280 / 323 | 106 / 107 |
| Alternate form | 219 / 323 | 90 / 107 |

The comparisons reuse the same images across the two rows. Four words selected after inspection explain 28 losses. They are 登 (*dēng*), 河 (*hé*), 艱 (*jiān*) and 尋 (*xún*). They illustrate failure cases, so the full panel is the appropriate comparison.

## More choices, the same scores

In the second study we reserved a wider set of words, including several pig-related spellings. Each word needed three reference groups. We used 98 choices with 97 represented as test answers. On 333 queries whose correct choice appeared in both lists, the model got 252 right with the short list and 208 with all options. The extra words contributed 221 correct out of 355 additional queries. Overall the first wider model got 429 of 688.

The model grouped 24 of 30 pig-related positions correctly, with six false positives among 658 other signs. Only seven of the 30 matched the exact spelling. A separate exploratory check of a returning lower hook used 59 additional objects. The assistant reviewed drawings and rubbings in separate random orders with plate numbers and answers hidden. It found the hook on 12 of 20 dog drawings and none of 39 pig-related drawings. Four dogs looked pig-like in both images. A missing hook is insufficient evidence.

## How much grammar adds

The third study kept the images fixed and compared four context encoders. Restoring known neighbors added 782 tokens in 471 test contexts. The winning combination on a separate 15-word development panel used drawings and syntax with candidate spellings hidden. An additional acceptance check required both image views to agree, two text models to agree and a margin above a threshold calibrated on wrong choices.

| First choice | Earlier test | Additional objects |
| --- | ---: | ---: |
| Rubbing | 287 / 688 | 61 / 115 |
| Drawing | 457 / 688 | 88 / 115 |
| Both images | 393 / 688 | 84 / 115 |
| Both images with visible neighbors and local grammar | 446 / 688 | 81 / 115 |
| Selected drawing and grammar combination | 486 / 688 | 89 / 115 |

The additional objects came from outside both preceding studies and the hook comparison. They cover 28 answers. The selected combination corrected two mistakes and introduced one. Of the 115 trials with the true answer removed, one wrong choice passed the strict checks. More complex grammatical rules lost three answers compared with simpler local cues on paired images. These limits rule out automatic promotion.

## Reproduction and sources

The notebook reconstructs the comparisons from aggregate counts. Run `python tools/written_forms.py` to check the denominators. The 39 GPU fits used local [OBIMD](https://doi.org/10.1038/s41597-026-06967-0) data in three studies. Each model condition used three seeds. No external transcriptions or reference sheets were included in training. The 128 redraws per example sampled existing references and other known test positions, always excluding a query from its own references. They measure sensitivity within this archive. They cannot establish novelty or replace an independent reading.
