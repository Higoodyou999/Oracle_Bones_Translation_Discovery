# Neighbouring words and the influence of one object

[Home](../README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 75](../notebooks/75-context-holdout.ipynb) · [Paired outcomes](../results/context-holdout.json) · [Checks](../tools/context_holdout.py)

**V7.9 · Reading across sources**

A sign on H32673 has a branching upper form and a small square below. The best ordinary-word comparison in a list of twenty is 燎 (*liáo*, burn an offering). That result depends on the alternatives. Another catalogue form comes first when all 381 available labels compete. The text alone favours a third choice. The sign remains unresolved.

This study asks how far the neighbouring words help when the target is already known to the catalogue. It also examines what happens when a strong-looking comparison depends on a single source.

## A position with a known answer

Hold the whole object group outside fitting. Hide a labelled position, retain its original box and supply local order with the other readings. Compare its drawing and rubbing with examples from other objects. Then add two kinds of text evidence. Counts record the immediate neighbours in the training material. A masked text model uses at most five positions on each side. Gaps stay in place.

Three text networks were fitted on 24,852 positions across 3,670 object groups. The training pool collapsed 1,231 duplicate lines. The weighting was selected on 2,825 development positions before testing. The combined score adjusts for how common each label was during fitting. Research decisions during earlier studies used some of these same archive materials.

![Correct first choices in two known-sign tests](../results/context-holdout.svg)

| Known test | Eligible | Images | With counts | With counts and model | Fixed | Lost |
|---|---:|---:|---:|---:|---:|---:|
| Main | 7,955 | 6,846 | 7,193 | 7,274 | 572 | 144 |
| Rare within main | 294 | 154 | 160 | 165 | 32 | 21 |
| Difficult images | 2,710 | 1,208 | 1,559 | 1,742 | 584 | 50 |
| Additional objects | 12,392 | 9,280 | 9,936 | 10,194 | 1,148 | 234 |
| Rare within additional | 287 | 115 | 123 | 117 | 24 | 22 |

All rows count positions with a correct heading available. The main test also had 324 unanswered opportunities and the difficult test had 107. Fixed and lost compare the last model with images alone. Rare headings have at most five image references. Results for overlapping subsets must be read separately.

**Most of the main gain comes from immediate neighbours.** Counts recover 347 additional answers on balance. The wider model adds 81 more by fixing 166 and losing 85. In the additional rare set, it loses six relative to counts. With object groups as the resampling unit, the public replay gives a 95% interval of about −3.8 to +5.2 percentage points for the full model versus images on that subset. The evidence for an overall gain on rare words is weak.

## A new fit without 647 groups

We excluded all text from 647 object groups, rebuilt the duplicate index and refitted the three networks. Previously suppressed duplicates on remaining groups supplied 87 replacement positions. The new fit has 21,985 masked examples.

| Eligible positions in the refit | Objects | Positions | Images | Combined |
|---|---:|---:|---:|---:|
| All answerable | 647 | 2,922 | 2,208 | 2,492 |
| Five or more other assigned positions in the line | 157 | 1,008 | 818 | 916 |
| Unseen ten-position window | 628 | 2,496 | 1,888 | 2,136 |
| Unfamiliar immediate pair | 222 | 270 | 213 | 222 |
| Rare labels | 15 | 15 | 3 | 3 |

On longer lines, 72 objects improved in net correct decisions, one worsened and 84 stayed level. The longer lines may contain easier labels. The unfamiliar immediate pair is a different test and shows a smaller change. On the fifteen rare examples, a gained reading and a lost reading cancel.

## Two ways a good-looking answer can fail

**The available labels matter.** Six disputed positions share a provisional grouping. 禱 (*dǎo*, pray or petition) ranks first on four of six among the tracked twenty words. Across all labels its ranks are 1, 3, 4, 5, 5 and 12. Only one first place remains. Removing 361 alternatives changes the comparison without adding a single object.

**The closest source matters.** For each heading, remove its closest comparison object, including other gallery images of that object. Recalculate all image scores and keep the same text scores. The 11,430 removals cover 14 known and 16 unresolved positions. They are sensitivity checks on 30 positions.

| H32673 comparison | Combined | Text alone | Drawing | Rubbing | Without its closest object |
|---|---:|---:|---:|---:|---:|
| 𠬝 (*fú*) | 1 | 7 | 14 | 15 | 5 |
| 尞, compared with 燎 (*liáo*) | 2 | 4 | 22 | 26 | 2 |
| 禱 (*dǎo*) | 5 | 9 | 15 | 10 | 5 |
| 告 (*gào*) | 9 | 12 | 37 | 31 | 17 |
| 歲 (*suì*) | 47 | 1 | 323 | 217 | 50 |
| 焚 (*fén*) | 85 | 352 | 39 | 34 | 125 |

The last column uses a different run in every row. Removing H740 drops the first comparison to fifth and leaves 尞 leading in that particular run. Removing H24966 instead leaves 尞 second. The text-only winner, 歲, has poor visual support. A known association of 𠬝 with 服 (*fú*) in other contexts does not resolve the square on this object.

## Two errors worth preserving

On H24281 the comparison between 月 (*yuè*, month) and 夕 (*xī*, evening) becomes dangerously confident if one label is hidden. A warning derived from reciprocal substitutions blocks that error in a replay. On H14763 the measured image was a six-pixel strip following the drawing outline. A review rule flagged 19 of 45,650 measured positions. One library example was excluded from the sensitivity test while its source was preserved. Both diagnostics arose after observing errors.

The local figure viewer distinguishes 125 catalogue links from printed captions. There are 87 suggested number corrections, 36 matching numbers and two cases left uncertain. The printed sheets contribute no training labels or independent attestations.

**Decision.** None of the 16 open positions meets the image checks. Neither extra views nor filtered first places count toward the requirement for at least eight independent objects across three settings. The reader makes no new modern Chinese assignment.

## Reproduce the paired comparison

Run these commands in the repository root using Python 3.11 or newer.

~~~text
python tools/context_holdout.py
python -m unittest tools.test_context_holdout
python tools/check.py
~~~

[Notebook 75](../notebooks/75-context-holdout.ipynb) reads the same file from the repository root or the notebook folder. Each histogram entry encodes a multiplicity and eight mutually exclusive correctness counts for one whole object. Bits 0, 1 and 2 record the image, counts and combined decisions. The notebook keeps whole groups together when resampling. Its random stream differs from the original run. Rounding and resampling account for small interval differences.

The public files reproduce the reported comparisons, including separate denominators and paired changes. The source images, text sequences and model weights remain in the local archive. The aggregates cannot retrain the classifier or verify a historical reading.
