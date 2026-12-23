# Weighing the evidence for each sign

[Patch Notes](../CHANGELOG.md) · [Notebook 12](../notebooks/12-weighing-evidence.ipynb) · [Aggregate results](../results/V5-Patch-69.json) · [Research log](research-log.md)

**V5.11.1 · 24 December 2026**

**No new reading was confirmed.** Learning how much evidence to take from a drawing, rubbing and sentence recovered one more written form overall. It also lost an ordinary word. The four earlier comparisons stay open and the deployed translation scores remain unchanged.

## The stroke that changed the result

On HD223, a drawing shows the side mark of 牡 (*mǔ*, male animal). The rubbing is partly obscured. With that position hidden, the drawing placed 牡 first, the rubbing placed it 162nd and the grammar model placed it eleventh.

| Combination | Drawing | Rubbing | Grammar | First choice | Rank of 牡 |
| --- | ---: | ---: | ---: | --- | ---: |
| Fixed | 40% | 40% | 20% | 茲 (*zī*) | 2 |
| Learned | 77% | 8% | 15% | 牡 (*mǔ*) | 1 |

The percentages are rounded shares of the combined score. They measure influence. The drawing and rubbing document the same position and count together.

In the wider test the fixed combination recovered 牡 on 11 of 15 families. The learned combination recovered it on 10. This example illustrates both what the model can recover and why a favorable example alone is insufficient.

## Controlled comparisons

A source family groups plates that may share evidence. A repeated phrase on one family contributes once. Each model hid the target sign and other occurrences of its word in the surrounding text. The grammar model also had access to adjacent passages, local reading direction and generic markers for an ancestor with a day name or a month. No online interpretation supplied a missing answer.

1. **Available choices.** Add 牡 (*mǔ*), 牝 (*pìn*), 豭 (*jiā*), 豖 (*chù*), 彘 (*zhì*) and 虎 (*hǔ*). The archive supplied 47 eligible additional paired examples. Three image models and three text models trained for 18 epochs on 14,179 image pairs and 19,458 text positions. Each started with random weights. Restrict the same outputs back to 213 labels to measure the effect of answer availability.
2. **Weighting the views.** Three small networks learned weights from 4,439 known positions on 811 families. Those 144 target words exclude every test target. Inputs describe image quality, agreement between runs and the margins between competing predictions. No plate or word identifier enters the weighting network. Grammar contributes between 5% and 35% of the decision.
3. **Held forms.** For each test word, withhold one entire written subtype while retaining other spellings during training. Compare methods on identical examples. The project has examined these internal benchmarks before. The models have no independent external test here.
4. **Missing answers.** Remove the correct label after training and recalculate the weights. Test a second group of 131 written forms whose correct labels genuinely lie outside the vocabulary. Only 16 of those have the required eight families.
5. **Open forms.** Apply the frozen rules to 21 recurring groups, covering 223 positions on 165 connected families. Only seven groups meet the eight-family minimum. No previously unassigned sign changes status.

| Test unit | Fixed | Learned | Interpretation |
| --- | ---: | ---: | --- |
| First choice on 60 unseen written forms | 43 | 44 | Gained 弜 (*jiàng*) and 祝 (*zhù*), lost 艱 (*jiān*) |
| Top three on those forms | 52 | 53 | Includes all first choices |
| First choice on ten ordinary words | 10 | 9 | A subset of the 60 |
| First choice on 41 familiar written forms | 40 | 41 | Other held-out families, familiar spellings allowed |
| Word and family combinations on the animal panel | 253 / 331 | 257 / 331 | 507 positions across 242 source families |
| Mean over the 14 animal-panel labels | 52.6% | 56.8% | Each word gets equal weight |

Two labels in the animal panel illustrate the limits of training on rare signs. With the six added choices suppressed, the fixed model misread 牡 as 牛 (*niú*, cattle) on 13 families. Restoring the six reduced that count to two. For 牝, first choices rose from 5 of 16 with fixed weights to 7 of 16 with learned weights. Each label had just nine image families available for training. The panel overlaps the main test in 23 positions. Its counts cannot be added to the main result.

## A false positive on 31 families

The original rule required a proposed character to appear in the top three for both shape and grammar on at least two thirds of families. It also required both views, several contexts, a clear margin and stability after removing evidence. It accepted **zero of 60** known unfamiliar forms.

A second screen compared the grammar score with the closest competing shape on other families. It shortlisted five correct unfamiliar forms. Four were calendar signs. The fifth was 告 (*gào*, report). This screen also shortlisted the wrong word on a familiar spelling after we removed the correct answer.

With 王 (*wáng*, king) unavailable, both image views placed 于 (*yú*, a grammatical marker) among their first five on all 31 families. Grammar favored it over the rival in 21. Only one family placed it in the top three for both shape and grammar. A weak rival can make an incorrect answer look strong.

## Rechecking earlier interpretations

The following table tracks the proposed word on the left, even when the model chose another label. Each cell counts source families that put the word in the first three. The image and grammar columns overlap. The final column counts only families appearing in both.

| Proposal | Families | Shape | Grammar | Both |
| --- | ---: | ---: | ---: | ---: |
| 禍 (*huò*, misfortune) in a forecast | 9 | 0 | 8 | 0 |
| 至 (*zhì*, arrive) for the arrow-shaped form | 8 | 1 | 0 | 0 |
| 亦 (*yì*, also) after the king | 12 | 5 | 0 | 0 |
| 羊 (*yáng*, sheep or goat) in the animal comparison | 10 | 10 | 2 | 2 |

The last row is an older diagnostic comparison. It supplies no separate label for a sow or ewe. The enclosed sign remains a small study with just two eligible families. Its earlier proposal 牢 (*láo*, livestock offering) has no wider result.

## The difference between finding and ordering signs

The historical audit reproduced all 17,150 passage scores. Of 90,552 catalogue pairs, 46,101 were linked correctly. Another 29,585 pairs contain a position outside the detector targets. On the opening passage of HD223, only one of eight pairs had both signs located. The model ordered it correctly before jumping into another passage. The Reader now shows the exact crossing.

On a **separate** held panel of 885 plates in 882 families, drawing-guided insertions raised correct links from 3,309 to 3,356 of 7,314. Long multi-passage plates gained 22 links. The counts of splits and crossings stayed at 144 and 71. Only 30 of 49 inserted boxes matched eligible signs. When the evaluation skips catalogue gaps, the same intervention gains 50 links and loses 11. Proposals remain available for review only.

## Archive and Reader

The six existing tabs remain. New words shows the underlying families. The Reader displays close-ups, prior notes and hidden-sign diagnostics. Rankings can isolate a missed detection or a crossing. A historical note can explain wording in a translation even when a blank remains in the transcription. The index links 1,218 notes to 1,039 passages.

The archive retains 46 photographs from The Met and 54 from the National Museum of History in Taipei. Two exact duplicates were skipped. The 48 catalogue groups provide surface evidence. None supplies a verified new sentence, a confirmed cross-collection identity or an additional word vote.

[Source records and terms](sources.md) · [Reproduce the comparisons](../notebooks/12-weighing-evidence.ipynb) · [Previous study](V5-Patch-68.md)
