# When a combined score is misleading

[Notebook 45](../notebooks/45-combined-evidence.ipynb) · [Measurements](../results/V6-combined-evidence.json) · [Check the totals](../tools/combined_evidence.py) · [Patch notes](../CHANGELOG.md)

**On H32673, the leading joint answer came third in grammar, eighteenth in the drawing and eleventh in the rubbing.** The model suggested 告 (*gào*, announce). When we removed just one comparison source, the grammar rank fell from 3 to 124. The same problem appeared on two other leads.

## The evidence that changed the shortlist

Each comparison below removes one plate and all other references linked to that object. Rank 1 is closest among 374 options. The square marks a slot under study. The suggestions are possible modern readings, each with a short sense in context.

| Plate | Proposal | Removed reference | Text rank | Joint rank |
| --- | --- | --- | ---: | ---: |
| H32673 | 告 *gào* · 告知 *gàozhī*, announce | H33016 | 3 → 124 | 1 → 11 |
| H15918 | 逐 *zhú* · 追逐 *zhuīzhú*, pursue | H10398 | 1 → 61 | 28 → 158 |
| H6734 | 若 *ruò* · 有利 *yǒulì*, be favorable | H30388 | 1 → 276 | 4 → 143 |

### H32673 · The surrounding formula

The sequence 于父丁 (*yú Fù Dīng*, to Father Ding) follows the gap. Six linked source groups have 告 in that position. H33015 and H33016 count once. The sign on the left changes the comparison.

| Neighbors | Positions | Source groups with known centers | Groups with 告 | Groups with 歲 | Groups with 尞 |
| --- | ---: | ---: | ---: | ---: | ---: |
| □于父丁 | 57 | 43 | 6 | 5 | 2 |
| 佑□于 | 67 | 46 | 0 | 26 | 4 |
| 佑□于父丁 | 9 | 7 | 0 | 1 | 1 |
| 其佑□于父丁 | 3 | 1 | 0 | 1 | 0 |

The comparison counts complete neighboring boxes. In 19 of the 57 positions in the first row a neighboring expression occupies a joined box. Ignoring these would miss the 歲 (*suì*, a sacrificial reading) parallel on H32668. Another parallel on H32674 has 尞 (*liáo*, burn an offering). Neither settles the disputed shape. The counts describe this sample. Unrecorded or damaged inscriptions could provide counterexamples.

Groups can supply several spellings. The table shows selected spellings, including a ritual reading discussed in previous research. [Chih-Hao Yao’s 2007 comparison of the forms on H30692 and H32645, p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) already drew attention to the ritual possibility. That sense cannot be counted as a new discovery here.

### H15918 · The animal clue

The sign before 兕 (*sì*, conventionally rhinoceros) could specify more than one action. Among 26 groups with known centers there were nine with 獲 (*huò*, capture), five with 逐 (*zhú*, pursue) and three with 射 (*shè*, shoot). Requiring 貞 (*zhēn*) immediately on the left leaves one known example. That example is H10398, already used as a reference for 逐.

### H6734 · Identifying the word on the right

Only two groups had a known sign between 帝 (*Dì*, a divine power) and 王 (*wáng*, king). H30388 contributes the comparison with 若. In the other, 王 starts the name 王亥 (*Wáng Hài*). Matching the neighboring characters did not guarantee that the grammar was the same.

## Training and evaluation

The experiment separates recognition of a known spelling from interpretation of its meaning. The tests below check recognition. We kept the answer-bearing comparison images and text out of model fitting.

1. Divide the candidate spellings into six panels. Keep shared graphic identifiers and known sources of confusion together. Remove the panel's spellings and related labels from the training objectives and neighboring features. Keep related plates, duplicate views and reserved targets apart across the data split.
2. Fit two image models and two contextual models per panel on the GPU. One image comparison preserves stroke direction and one also uses reflection. The language models receive up to seven recorded characters on either side of the gap. Network fitting used 2,120 image steps per run and 1,430 and 1,230 text steps.
3. Provide three examples per candidate spelling from separate linked groups at comparison time. Mix similarity to their normalized mean with the closest individual example, using weights 0.74 and 0.26. The image score gives the drawing 60% and the rubbing 40%. Standardize the image and context scores separately across the alternatives. Combine 66% image score and 34% context score.
4. For a known target use the panel that withheld its spelling. Score each unknown with all six panels and average scores before combining. The panels share material. Their agreement is one model result for one position.
5. Repeat the comparison without the correct label and its registered relatives. This is a deliberate challenge with no correct answer. We also kept 121 positions where the answer was unavailable from the start.

The primary set contains one position per linked group. The archive has supported earlier experiments, so this is transfer to held-out examples within a familiar collection. We investigated the weak-image pattern after seeing H32673. Its success rate is descriptive.

## What the individual tests catch

In 918 positions with an answer available, the joint model recovered 564 on the first try. In 59 cases the joint winner had the H32673 pattern. It ranked outside the top five in both images and won no single input. **Six of these 59 joint answers were right.**

For each joint winner, we removed each of its three reference sources in turn. We recalculated all affected candidate scores and kept the strongest conclusion common to the three trials.

| Requirement | Correct among accepted, answer available | False calls after removal, out of 918 | False calls when already absent, out of 121 |
| --- | ---: | ---: | ---: |
| First choice | 564 / 918 | 918 | 121 |
| Remains in first five | 524 / 758 | 652 | 75 |
| Remains first | 358 / 425 | 224 | 19 |
| Remains first and starts in each input's top five | 148 / 153 | 18 | 4 |

The strictest rule kept only 153 of 918 positions. The different error rates in the final row show why this test cannot by itself confirm an unknown sign.

## Repeating a word on different bones

A separate experiment varied the number of **query** sources, keeping all three **reference** sources. For 121 well-attested spellings the joint model recovered 80 from one query and 114 from eight. Only 47 of 87 single rare examples ranked first.

We required a pooled winner to survive deleting any query source, to rank among the top five on at least three quarters of the queries, and to have median rank at most two. The winner then had to agree with the drawing, rubbing and grammar and survive masking animal terms and more distant words. Eleven of 121 spellings passed. All eleven were correct. With the answer removed, no replacement passed this test on eight queries. On three queries, a replacement still passed for one of 207 spellings.

## The limits of role prediction

A separate model learned four groups of predicates plus unrelated words. Each held-out vocabulary group was absent during fitting. The forced choice between field activity and ritual got 156 of 186 examples right. Masking animal terms still gave 152 correct. For benefit versus harm the score was 41 of 86. The roles are proxies based on spellings, which can have multiple uses.

Once other choices were allowed, only 16 of 34 firm calls were right in the 750-position test. A firm call required both models to choose the same specific category on the original wording and two animal controls. The other 716 positions were outside that rule.

## Decision

The image and text screen left eight positions out of 168 after the reference-removal check. The eight belong to six provisional form codes. The repeated deer passages, a familiar animal sign and possible names require different follow-up checks. No unassigned form has the eight screened source groups needed to advance a translation.

The local reader now has 128 passage comparisons. It keeps research priorities separate from the translation ranking of a whole passage. Source images, private catalogues, full transcriptions and model weights remain local. The notebook reproduces the published arithmetic from aggregate measurements.
