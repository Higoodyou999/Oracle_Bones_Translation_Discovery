# Recognizing a role from unfamiliar spellings

[Notebook 52](../notebooks/52-unfamiliar-spellings.ipynb) · [Public counts](../results/V6-unfamiliar-spellings.json) · [Previous image comparison](independent-comparisons.md)

Eight surrounding passages helped the model recognize broad categories. The harder result matters most for decipherment. The model missed every one of the 19 movement, campaign and ritual spellings in the combined panel. We kept its guesses out of the translation rankings.

## The gap between two tasks

A hidden word can still have thousands of training examples on other objects. An undeciphered spelling has no such labeled examples. We imitated that second situation using known signs. A single vote in this study belongs to one spelling. The [earlier retrieval test](independent-comparisons.md) used a vote per query on another bone. Their scores measure different tasks.

## Building the comparison

1. Partition spellings into six groups, balancing by frequency in the training corpus within each broad category. Rotate unlisted words too. Remove the withheld spellings from all training answers and mask them wherever they occur in nearby text.
2. Keep physically linked objects in the same partition. Discard repeat masked strings across partitions in the corresponding run. Exclude the suspected diviner slot following a dated divination marker. Use up to seven visible positions on each side of the gap.
3. Give each spelling eight different strings on eight distinct linked records. Prefer new neighboring patterns before a second pass fills the remaining places. Require at least three patterns, including an adjustment for optional 于 (*yú*). This is a diversity heuristic. Repeated dates, substitutions and broken passages can still create misleading variety.
4. Train a network on sets of one, two, four or eight contexts sampled without replacement. It learns from the average, spread, strongest features and a weighted average of the examples. The model learns both a category and an auxiliary spelling task on known training words. A second version includes cues for date pairs, participants, negation and counted offerings.
5. Compare the two versions, their mean, a nearest-profile method and a blend. A profile summarizes neighboring words, their positions and short patterns by spelling. The blend gives half the weight in log probability to profiles and a quarter to each neural version. Choose the method on development data by averaging correct category assignment and correct rejection of unlisted words with equal weight. The blend won there. We kept it fixed.

The 24 GPU fits use two seeds per input version and six withheld groups. Each fit draws from 9,878 to 12,271 available masked positions, sampling spelling groups with at least three distinct contexts. This training uses the local annotated corpus. The new source images and outside transcriptions were kept separate.

## Results by spelling

| Panel | Listed spellings | Correct with one | Correct with eight | Unlisted spellings | Wrongly assigned with eight |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 35 | 7 | 15 | 29 | 3 |
| Test | 66 | 11 | 18 | 47 | 13 |
| Separate records | 60 | 9 | 18 | 48 | 10 |
| Combined | 97 | 15 | 30 | 68 | 13 |

The combined panel rebuilds the sets from both held pools. Some spellings qualify only when both pools are available. A spelling that occurs in both receives one vote. The combined result overlaps both panels. Across its 165 spellings, the 1,320 positions draw on 937 linked groups. Groups can recur under different spellings, so the errors can be correlated.

Requiring the model to choose one of the listed categories for the 97 in-list examples gives 48 first choices and 77 top-three hits. The forced task supplies information we do not have for a genuinely unknown sign. We report the unrestricted 30 first choices. Even a correct category leaves several possible readings.

## Checking the object before the word

[Kyoto rubbing 2984](https://chise.zinbun.kyoto-u.ac.jp/koukotsu/rubbings/S2984.png) and the archive images for H33127 share the projecting left edge and multiple vertical groups visible in [printed figure 50068](https://eoracle.asia/plate_pages/vol19/v19_p0031.jpg). The reference we began with was 50069, which has three signs. We preserved that reference and recorded the closer figure separately. Eight of 46 comparisons favored an adjacent figure. Seventeen incoming crops had larger versions in local sheets and needed no extra image file.

The [Xu Naichang album](https://commons.wikimedia.org/w/index.php?oldid=968746213) supplied useful alternate impressions for H20619, H30692 and H22797. The direction expression on H20619 also occurs in shorter form on H11467. A proposed link with 流 (*liú*, flow) appears in [an earlier account of travel by boat](https://szzy.7lue.cn/read/104624ab91111a07dadeb6e0b4464ba1/db81d7a44bcfad1331ed6dfd529465de.md). That suggestion belongs to the history of the reading. A second print adds no independent object.

## Reproduction

Run `python tools/unfamiliar_spellings.py` or execute Notebook 52. The release includes 16 confusion matrices, alternative method counts and training settings. They reproduce the arithmetic and the development decision. They do not reconstruct the private archive or rerun the GPU fits.

A new translation still needs a consistent form across different objects, more than one grammatical use, tests against rival words, and a separate search for an earlier reading.
