# V3 Patch 5 · Do these signs specify the animal offered?

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/summary.json)

The strongest working reading is a **sex-specific animal term**. Both signs can occupy a position where an offering is counted. Identifying a female animal depends on published readings of the same numbered inscriptions. The model cannot determine male versus female, and the catalogue remains unresolved.

## The two comparisons

| Form and modern gloss | Evidence in the numbered inscriptions | Model result |
|---|---|---|
| HD296 group · 母豬 (*mǔ zhū*), sow | 11 of 13 positions across the group align with sow readings. One is a boar and one is disputed. Ten objects contribute. | 12 of 13 favor a sex-specific animal. HD463 favors an animal without a sex distinction. |
| HD228 group · 母羊 (*mǔ yáng*), ewe | Three positions align with ewe readings. The two lines on HD228 repeat on a single object. HD252 is the only other object. | All three favor a sex-specific animal. Removing numerals changes two of those votes. |

The Chinese terms are modern explanations with Mandarin pinyin. Neither is proposed as the exact transcription or ancient pronunciation of the graph.

### Why sow?

Adam C. Schwartz translates the relevant offerings in [HYZ 296.2 and 296.8](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=214) as sows. [HYZ 215.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=147) is especially informative because the edition distinguishes two pigs by sex within a single inscription. The earlier position is a gap in this catalogue. [Shan Yuchen, examples 16 and 17](https://www.ctwx.tsinghua.edu.cn/__local/5/E9/8C/B422919A698C5E75E803730B6B2_2267EFB8_486A56.pdf?e=.pdf#page=3), discusses the same two numbered objects. These are multiple interpretations of shared objects.

Two readings prevent a blanket substitution. [HYZ 142.5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=104) gives boars. [HYZ 267.10](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=190) gives a white ewe where the [Tunghai transcription](https://clc.thu.edu.tw/download.php?dir=personal_seminar&filename=f9da2ed88d4f6eb1c96fd924a7d1043d.pdf&title=#page=3) shows a pig-based graph. The catalogue grouping, line correspondence and original forms need review.

### Why ewe?

In [HYZ 228.5–6](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=156), two parallel records concern an offering for Ancestor Yǐ. The species and sex follow Schwartz’s reading of the offering. [HYZ 252.7–8](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294-003/pdf#page=177) offers a weaker comparison. A neighboring sign differs between the local and printed readings. The image model favors a ritual role at that position, and the visual animal comparison favors deer.

### Counting, sex and ritual

A catalogue 一 (*yī*, one) immediately follows 9 of 13 positions in the first group and all three in the second. No position has a separate, immediately adjacent animal word from the 14-term control list. This fits a counted animal. An independent sex word used as a noun remains possible. The model pools sex-specific animal readings and has no verified standalone modifier class.

Among held-out known controls, 一 follows 3 of 13 sex-specific terms, 2 of 119 other animal terms and 1 of 173 ritual actions. These are descriptive counts across different writing styles and contexts. The controls are selected by written form and local context. They are imperfect proxies for grammatical roles.

The [Academia Sinica discussion of sacrificial animals](https://museum.sinica.edu.tw/exhibition/75/item/778/) supplies background on sex distinctions on a different object. The comparison includes numerical uses such as [屯 (*tún*) for pairs](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%B1%AF). A sign such as [牢 (*láo*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%89%A2) can refer to sacrificial animals and would be an ambiguous control for a pure unit.

## Test on known signs

The new CNN uses paired drawing and rubbing crops. A GRU reads the two sides of the masked position. The joint head compares general animal, sex-specific animal, unit or measure, ritual action and other uses. A separate visual head compares five animal groups. None of the 12 target objects was used for fitting or checkpoint selection. The published parallels were examined during study design and kept out of the training labels, features and model scores. The interpretation is exploratory.

Training used 2,741 known positions and validation used 392. All six fits ran for 20 epochs with CUDA. The familiar-vocabulary test averages three seeds. Three other fits each withheld a different set of written types, including those types in the surrounding context. Each query then used one fit that had never trained on its type. This is a harder test with less training data and fewer seeds per query.

| What the model sees | Familiar vocabulary | Written types withheld | Withheld and new wording |
|---|---:|---:|---:|
| Paired images | 349/371 | 192/371 | 55/110 |
| Wording | 251/371 | 221/371 | 66/110 |
| Both | 352/371 | 224/371 | 61/110 |

The 371 positions span 253 held-out objects. The joint model made three more correct predictions than wording alone with types withheld, and five fewer in new wording. Its benefit depends on the comparison.

With written types withheld, the model found 9 of the 13 sex-specific terms. It proposed this role 25 times, so its precision was **36%**. Only nine training positions represented a unit or measure. The lone test unit was missed. This sample cannot reliably exclude the unit hypothesis. The five-way animal comparison fell from 102/108 to 8/108. Withholding a written type can remove every training example of that species.

Every target object received equal weight in the group comparison. Leaving out one object at a time kept the same leading role in both groups. The model scores are uncalibrated. Removing numerals preserved 12/13 and 1/3 top choices respectively. Removing kinship and rite cues preserved 10/13 and 2/3.

## Reading order

Four CUDA networks learned to check three successive detections for an intervening mark. Training included nearby decoys among 48,890 triples. The validation set contained 4,847 real triples. The policy can place a suspected interruption on its own path and link the outer signs. Every box is retained. The paired drawing is required for V3 Patch 5. Unmatched uploads still use V3 Patch 2.

| Measure on the same 994 rubbings | V3 Patch 4 | V3 Patch 5 |
|---|---:|---:|
| Correct neighboring links / 7,045 | 4,741 | 4,744 |
| Correct links on multi-passage objects / 4,428 | 2,854 | 2,855 |
| Fully ordered passages / 1,569 | 596 | 597 |
| Fully ordered pages / 994 | 275 | 275 |
| Unnecessary splits | 225 | 225 |
| Links across passages | 92 | 92 |
| Known signs read correctly / 8,903 | 6,484 | 6,485 |
| Faint known signs read correctly / 2,288 | 1,673 | 1,674 |

Five benchmark objects changed. H1926, H3117 and H3281 each gained a correct link. No previously correct benchmark link was lost. H33292 gained a nonadjacent link. The remaining change could not be scored. Resampling whole rubbings 20,000 times gives a descriptive 95% interval of 0 to 7 additional correct links. The benchmark has been examined repeatedly.

To isolate order, we kept the crops and known neighbor labels fixed and changed the sequence. Of 319 aligned known controls with unfamiliar types, the joint role matched 181 with catalogue order and 183 with predicted order. The top choice changed at 33 positions. The 13 aligned offering positions all retained their leading role. Three others had no matched box on a main path. This test does not measure the whole recognition pipeline.

## What changed in the reader

The reader adds 16 provisional interpretations with source links, traditional Chinese, pinyin and English. The 196-item review list includes nine of those positions. It removes the model points for six earlier boar candidates that conflict with sow readings. It awards no extra points for a published gloss. Eighty-four review ranks moved.

Across the full archive, 65 objects received a path change. Forty-nine passage scores rose and one fell. Sorting shifted 8,329 of 17,150 ranks, including many entries whose own scores stayed the same. The full archive includes training objects and cannot serve as an independent benchmark.

[Recheck the role counts](../analysis/offerings-V3-Patch-5.ipynb) · [Aggregate data](../results/summary.json) · [Next experiment](next-experiment.md)

[Full patch guide](patch-guide.md) · [All results](../results/README.md)
