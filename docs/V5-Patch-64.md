# Counting evidence across bones

[Project Oracle](../README.md) · [Notebook 07](../notebooks/07-independent-evidence.ipynb) · [Measurements](../results/V5-Patch-64.json) · [Patch notes](../CHANGELOG.md)

## V5.10.5 · 23 December 2026

Three families put **至** (*zhì*, arrive or reach) among the top three choices for the arrow-like form by both shape and context. Five families had usable passages. This is the strongest agreement across the two tests among our four examples. It falls below the threshold for proposing a reading.

### Counting once per family

Several editions can reproduce the same fragment. A scribe can repeat a formula several times on one surface. We therefore separate the number of sign positions from the number of physical groups we can defend. A family is a conservative catalogue grouping. Two families may still be related.

The test starts with masked labels on known signs. It uses the existing 529-label model. For every position we hide the answer and its repetitions in the text and grammatical tags. We subtract the leading score and limit the size of any single penalty. First we average repetitions of a phrase on one family, then the phrases within that family, then the families. Each family has the same final weight.

We set these requirements before opening the results.

- At least eight target families and three distinct contexts.
- The pooled winner must appear among the top three choices **in both channels on the same family** for at least two thirds of families.
- The lead must be at least 0.5 in the model’s pooled score. It is a score difference, with no probability interpretation.
- Removing each family in turn must leave the winner unchanged.

A candidate must also survive a separate review of at least 12 labelled comparison families and the competing readings before we consider promoting it. A single labelled reference passage can help compare several signs. It cannot supply a missing occurrence of the unknown sign.

### Known signs first

From 3,422 known positions, the selection produced 225 recurring forms in 271 families. The model could name 208 of the 225. Seventeen correct labels were absent from its vocabulary.

| Overlapping group | Forms | Correct first choices | Passed | Correct among passes |
| --- | ---: | ---: | ---: | ---: |
| Recurring forms | 225 | 190 | 30 | 29 |
| At least eight families | 96 | 91 | 30 | 29 |
| Ordinary words in the selected list | 24 | 22 | 8 | 8 |

The rule returned a reading on **13.3%** of the selected forms. The one mistake matters. A form labelled **夕** (*xī*, evening) returned **月** (*yuè*, moon or month). Both channels placed 月 near the top across nine families. Every omission left it in first place. The error also survived removal of the true class from the candidate set. A large majority can reflect a systematic confusion.

The known and unmapped screens share 87 families at different positions. We excluded query families from model fitting and from their reference comparisons. Reuse of earlier evaluation material limits how far the results generalize. The proportion correct among the 30 calls does not estimate the chance of deciphering a new word.

### Four comparisons

The four catalogue forms have 180 occurrences on 85 families before screening. Image checks, passage order and context leave 51 positions across 22 families. The reader retains one additional fragment for inspection. The broader search through 318 positions is a separate selection.

| Candidate | Meaning to test | Positions | Families | Shape | Context | Both |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 至 *zhì* | reach, arrive | 6 | 5 | 4 | 3 | 3 |
| 牢 *láo* | livestock offering | 2 | 2 | 2 | 0 | 0 |
| 禍 *huò* | misfortune | 32 | 6 | 0 | 6 | 0 |
| 亦 *yì* | also, likewise | 11 | 9 | 6 | 0 | 0 |

The last three columns count families where the candidate ranked among the top three. The forecast formula makes 禍 attractive in the sentence, yet zero families place it there visually. With nine usable families around 王 (*wáng*, king), 亦 and 大 (*dà*, great) now rank above the earlier 舞 (*wǔ*, dance) suggestion. The context still fails to support 亦. The 318-position search found 34 recurring forms, four of which reached eight families. None passed the full rule.

### More comparisons per candidate

We held out 16 labels from training and varied the number of labelled families per reference comparison. Each column below uses exactly the same positions within a row. Only positions eligible at all four widths are included.

| Evaluation panel | Positions | 3 families | 6 | 12 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Held | 522 | 426 | 421 | 405 | 390 |
| Fresh | 167 | 137 | 138 | 133 | 127 |

These counts are correct first choices. As the minimum rises, uncommon labels may lose eligibility and distant examples enter the average. We keep the wider galleries available for inspection. On the unmapped search, widening the comparison returned **禱** (*dǎo*, pray) at three widths for a single position already under catalogue review. Repeating a search did not produce three examples.

The Reader provides 4,381 comparison slots for 201 candidate searches. They refer to 848 distinct sign occurrences on 759 plates in 743 families. Of the 201 searches, 195 can display at least 12 families. Only 67 find at least 12 meeting the minimum signal in both image views. None of these gallery counts adds a target family.

**Decision**  We kept the four comparisons open and left the 17,150 passage rankings unchanged.
