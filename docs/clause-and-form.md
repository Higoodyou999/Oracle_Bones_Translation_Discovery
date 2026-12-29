# A report mark and an uncertain rite

[Notebook 50](../notebooks/50-clause-and-form.ipynb) · [Measurements](../results/V6-clause-and-form.json) · [Research guide](README.md)

The result that changed our reading was a small sign beside 二 on H14049. The catalogue gives 舌 (*shé*, tongue). Comparing the shape to separate sequences on other objects supports 告 (*gào*, report). A prior transcription also separates 二告 (*èr gào*) from the main question. We now flag the boundary and keep the catalogue reading available. The precise function of the note is still open.

Two more tempting readings failed the comparison. On H32673 and H32742 the first set of examples favored 告 on grammar alone. Two of its three examples had nearby catalogue numbers. Replacing all three changed the answer.

## Testing the method on known signs

The images come from the local OBIMD collection. We preserved divisions by linked source and screened for duplicate crops, including mirror copies. In the main experiment we held back 105 known spellings, including their normalized forms in the neighboring text. We trained the image models on 179 other spellings. Three language models learned from 5,331 contexts in 2,034 groups. They saw seven positions on each side of a blank. Missing and unsafe neighbors stayed hidden.

We compared each query with up to three examples of each of 405 alternatives, including 121 catalogue families lacking a modern reading. Rubbing queries use both reference views. For paired queries we compare drawing to drawing and rubbing to rubbing. We give the lower similarity extra weight, average the two strongest examples per model and average across models. A clause can influence the result only when at least two different reference contexts are available. Model selection on development examples fixed the text weights at 0.15 for a rubbing and 0.20 for a pair.

| Known targets | Image score | With surrounding words | Gained | Lost |
| --- | ---: | ---: | ---: | ---: |
| Unfamiliar, rubbing query | 210/509 | 233/509 | 28 | 5 |
| Unfamiliar, paired query | 266/509 | 280/509 | 27 | 13 |
| Separate sources, paired | 166/368 | 183/368 | 30 | 13 |
| Long clauses in the separate sources | 61/134 | 66/134 | 15 | 10 |
| Additional 81 labels, paired | 380/942 | 419/942 | 58 | 19 |

The last test uses 486 choices. Those 81 labels could occur in neighboring text during training. The separate-source test excludes the earlier training, reference, development and test groups. A long clause has at least eight regular positions. Some tests reuse the same sources in different roles, so their totals cannot be added. We kept the earlier scores after checking apparent mistakes.

## Reading the errors

- **H1210, H15393 and H12091.** The three high-priority disagreements on the 509 paired queries all involve 矢 (*shǐ*, arrow) and 寅 (*yín*, third earthly branch). H1210 has 庚 before the sign in a date. Comparison records favor 寅 in all three. Two dates are damaged. H21319, a reference example, also needs review. We did not change the test answers or generalize the date reading to other uses.
- **H14049.** We compared the position after 二 with 27 examples from separate sources. A fixed similarity threshold of 0.65 caught 11 of 11 main-text instances of 告 and also flagged 2 of 114 other characters. The disputed pair scored 0.90122. The closest examples were H10870, H18406 and H13124. The high score concerns the shape. The proposed boundary also relies on position and independent transcription.
- **H17388 and H14049.** The bird form 隹 (*zhuī*) has an existing reading as 唯 (*wéi*) in context. We exclude this from new translations.

For comparison, see the [Academia Sinica inscription database](https://inscription.asdc.sinica.edu.tw/) under the listed 合集 numbers and [Tiānyǐtáng](https://eoracle.asia/) records 08667, 30872, 04757 and 19149. We consulted comparison readings separately from model training. Catalogue agreement can reflect a shared edition.

## Changing the comparison examples

We replaced the library with 541 examples from 469 source groups, including 39 for 告. We compared the same 17 words in all three runs. The wider exclusion leaves fewer than three examples of 劦 and 祝, so we omitted them from all three lists. Each run drew triples 512 times per word. We used the median score over draws. Here we average the image models before taking the two nearest examples. The smaller vocabulary and this pooling change make the scores specific to the new test.

| Query | First context rank of 告 | First joint rank of 告 | Replacement context | Replacement images |
| --- | ---: | ---: | --- | --- |
| H32673 | 1/306 | 26/404 | 尞 (*liáo*) | 冓 (*gòu*) |
| H32742 | 1/306 | 34/405 | 尞 (*liáo*) | 冓 (*gòu*) |
| H32645 | 5/306 | 42/405 | 歲 (*suì*) | 冓 (*gòu*) |

Removing references numbered H32000–32999, then H30000–33999, left the two leading readings in conflict. The unrelated control H30329 also attracted 冓. Changing both the available words and the donors prevents us from attributing the change to any one cause.

With all replacement examples, 153 of 159 known answers were first on images alone. The combined score recovered the same 153. Wording alone recovered 53, including **none of the 14 instances of 告**. In 196 of 737 off-list controls, a single wrong word led on at least 90% of draws and matched the median winner. Even agreement across both views and two context checks left eight false alerts. The positive and off-list panels share 161 source groups.

On H22706 the answer 祼 (*guàn*, libation) won 493 of 512 draws. Its visual similarity fell below all six known examples. The same problem affects 奏 (*zòu*) on H5250. Neither passes review. The earlier [same-object evidence on H32645](grammar-check.md) also counts against equating the disputed form with 歲.

## What enters the reader

Adding word context recovered the existing family at 736 of 1,241 unassigned positions, up from 691. The model also flagged 19 of 1,530 positions without an available family. These are positions, including repetitions. A model can recognize a recurring shape before anyone knows how to translate it.

A new translation still needs an attested unresolved use, agreement across at least eight independent sources in three constructions, credible support in both views, resistance to competing readings and a review for earlier interpretations. No example in this study cleared those checks. The reader shows the corrections and the failed comparisons separately.
