# Evidence for a modern translation

[Notebook 22](../notebooks/22-reading-audit.ipynb) · [Aggregate measurements](../results/V6-reading-audit.json) · [Research guide](README.md) · [Source policy](sources.md)

A **new word** in this project means a new translation into modern Chinese for a sign already attested in oracle-bone writing. We look for an existing character or expression that accounts for the sign’s use. The same graph may have a different meaning in another context. A blank field in the local catalogue gives us a reason to investigate.

**This audit established no new translation.** It found two substantial limitations. Familiar graphic forms make matching easier. Frequent labels account for much of the grammar model’s success. We kept the original experiments and compared their results with narrower controls.

## An example from a ritual inscription

One proposal for the mark on H32673 is 歲 (*suì*), a ritual term in this setting. A broad modern explanation would be 祭祀 (*jìsì*, perform a sacrifice). Another possibility for the wider group is 尞 (*liáo*), compared with 燎 (*liáo*), which would suggest 焚燒祭品 (*fénshāo jìpǐn*, burn an offering). These proposals differ in how specific a claim they make. The broad description can fit several rites.

An earlier study by [Yao Zhihao, section 11, p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) already compares a related written form with 歲. A historical comparison does not settle every use. We keep earlier proposals distinct from any original contribution.

We tested the effect of the opening date on known positions before trying the two open examples. The models restored 672 of 1,436 known signs on the recorded dates. For 606 the correct label stayed first under every date substitution. Each trial keeps the sentence fixed while substituting each of the 60 day names, including the original. A real divination may depend on its day, so a change in prediction alone does not prove an error.

| Plate | Separate models on the recorded day | Combined first choice | First choices across the 60 inputs |
| --- | --- | --- | --- |
| H32673 | 歲 (*suì*) and 歲 | 歲 | 歲 on all 60 |
| H32742 | 貞 (*zhēn*, put a charge) and 歲 | 尞 (*liáo*) | 尞 on 35 and 歲 on 25 |

Averaging can put a label first even though neither model chose it. Stability can also reflect an ordinary phrase that allows more than one verb. The hypothetical dates add no inscriptions. A small box below the upper strokes still needs an explanation. Of nine single recorded marks, only five have long context. Two suggested joins remain separate.

## Recovery of a familiar label

The [eight-bone experiment](eight-bones.md) used eight occurrences of each word and supplied which images belonged together. On a difficult subset, the models placed the correct label first for 15 of 24 words using images, 5 of 24 using sentences and 22 of 24 using both. Only two passed every review check. The source families and answer labels were held out of the visual training. All 24 labels appeared in language training on other bones.

A different experiment searched 92,474 indexed positions using three pre-grouped examples per word. We compared the fixed encoder with direct pixel correlation on the same pool, excluding the query families and exact or reflected image copies. Rubbing crops used coordinates aligned to drawings. The numbers below count known labels recovered first.

| Reference pool | Known labels | Drawing model | Drawing pixels | Rubbing model | Rubbing pixels |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full comparison | 74 | 57 | 15 | 42 | 2 |
| Only labels with another form available, all references | 36 | 30 | 9 | 25 | 2 |
| The same labels with matching subtypes removed | 36 | 12 | 3 | 4 | 1 |
| Different subtypes and a separate reference pool | 29 | 8 | 1 | 5 | 1 |

Of the 57 correct first choices from drawings, 53 shared a subtype with the starting images. For 38 labels, removing that subtype removed every correct reference. The paired comparison uses the remaining 36. In the last row we also excluded all fit, query and guard families. That changed both the possible answers and the distractors.

The 222 query images were held out of the current fit, although 23 had appeared in the preceding single-image training run. Only one of 74 known groups passed the strict visual cutoff. None of the 135 open groups passed. Ten groups pointed consistently to unlabelled entries within one reference catalogue. These are comparisons of images, with no Chinese gloss attached.

## Whole signs and rare labels

The separate grammar diagnostic reuses two fixed networks with a shared training inventory. We tested masked positions on held-out source families. A catalogue position can expand to several characters. Masking one of them can leave the others visible. The second and third rows show why the distinction matters.

| Hidden unit | Count | First choice | Within five | Frequency lookup first |
| --- | ---: | ---: | ---: | ---: |
| All masked characters | 21,781 | 7,802 | 14,008 | 6,233 |
| Part of a compound label | 1,311 | 650 | 1,143 | 460 |
| Whole single-character position | 20,470 | 7,152 | 12,865 | 5,773 |
| Rare whole sign | 975 | 4 | 20 | 14 |
| Longer, less familiar context | 6,721 | 1,997 | 3,583 | 1,393 |
| Rare sign in that context | 447 | 2 | 7 | 3 |

The final three rows are subsets and can overlap. A rare label occurs one to ten times in the positive training masks. The lookup backs off from three neighbours per side to two, one and zero. Each source family votes once per answer and context. Ties follow vocabulary order. The two grammar networks agreed on 331 rare whole signs and were right on three of those agreements.

The longer-context condition requires five other readable positions and a second ordered passage with at least three. It excludes a visible repetition of the answer and any matching two-left, two-right pattern at a training mask. On this condition, the H collection supplied 1,524 first choices in 3,680 cases. HD supplied 473 in 3,041. The two groups differ in subject, formula, preservation and transcription. We cannot attribute that gap to a single cause.

## Reading the archive

The audit reconciled all 17,150 ranked passages with their plate and starting position. Earlier stock summaries account for 13,877, including 61 of the first 100. A useful formula summary may identify the topic without translating the full charge. Another 1,334 entries explicitly leave the relationship between individual words open. Twelve more provide notes on lines without any regular catalogue label. The remaining 1,927 can still include partial interpretations.

The reader now shows local and source numbers separately when they differ. It also counts inscribed positions for its five-sign filter. That removes 279 short lines from the filter without changing any original transcription. In the reader, a catalogue gap, a damaged surface and a proposed meaning have different statuses.

## Evidence required for a new translation

1. Establish a legible, attested sign and check the original context against earlier readings. Set aside unresolved personal names, diviners and likely places.
2. Keep related views together. Check whether the same group survives closer inspection of the strokes, including inconvenient examples.
3. Test competing modern meanings on additional source families. Use the project’s minimum of eight long-context families and six visual checks as a starting screen.
4. Withhold the answer on known controls. Compare with simple alternatives and include failures where the correct label was unavailable.
5. State which features of the whole sign and which uses of the word favor one meaning over another. Record prior scholarship separately and retain uncertainty where the evidence cannot discriminate.

These are retrospective checks on previously studied material. Replaying the original models verifies reproducibility. A future independent test needs a fresh selection, including rare words and different spellings.
