# Testing a word without its closest example

[Project Oracle](../README.md) · [Notebook 77](../notebooks/77-source-removal.ipynb) · [Rank tables](../results/source-removal.json) · [Checks](../tools/source_removal.py) · [Patch notes](../CHANGELOG.md)

**The best repeated comparison in a 24-word shortlist is 禱 (*dǎo*, pray or petition).** On each of three matched objects it stays in the first five when we remove the nearest visual source. A wider crop leaves only one in the first five. The separate grammar model ranks it 212th, 46th and 19th. We have no basis for changing the translation.

![Ranks for three possible ritual words under changes in crop, reference library and wording](../results/source-removal.svg)

## The mark under the branches

On H32673 the second passage has a branched figure above a small enclosure. It precedes a reference to Father Ding. The words for a libation and a sacrificial animal occur later in the same passage. A ritual action fits this setting. The box below the branches is still unexplained.

- **禱 (*dǎo*, pray).** On H32673 it ranks fifth. With its nearest visual source H22913 removed, it is still fifth. Widening the crop lowers it to seventh. The paired-image rank slips from 15 to 44. The source test and the crop test reveal different forms of dependence.
- **燎 (*liáo*, burn an offering).** This comparison uses the catalogue form 尞. It ranks second on the combined score and fourth on the wording alone. In the original crop the drawing and rubbing each place it at 26. The two other matched plates give grammar ranks 175 and 91.
- **A second position.** The final sign in the short first passage on H32673 has local matches for 伐 (*fá*, strike) and 待 (*dài*, wait or attend). This is a different mark. Including it would conflate two passages on one object.

The [previous trial](shared-vote.md) checked nine plates and removed sets of eight or 14 sources from visual comparisons and language training. The current comparison first removes unusable images and repeated contexts, then changes one visual source at a time. H30940, H32645 and H32673 are the matched sites for the current test. They are selected for source quality and wording diversity. The three clearest pairs of the earlier image study served another purpose. The nine-object result and the current three-object result cannot be combined as additional votes.

## A second family points in opposite directions

On H4493 the position comes between a day and a month. For 祼 (*guàn*, pour a libation), removing H30941 moves the combined rank from 14 to 109. The rubbing alone ranks it 71st. On the other matched plate, H8032, the strongest word in the shortlist is 歲 (*suì*, a sacrificial rite here). It ranks third on H8032 and 207th on H4493.

The grammar comparator favours 尞 in both contexts, ranking it sixth and first. The paired images give ranks 446 and 357. A convincing type of sentence can still point to the wrong sign.

## Construction of the comparison

1. **Split by linked source.** Keep related views and copies together. Use the archive's marked sign area, passage assignment and readable neighbours. The reader tests assisted recognition. It does not have to locate each sign on an unmarked surface in this experiment.
2. **Enlarge the candidate list.** Add 86 headings with 481 drawing and rubbing pairs from 452 source groups. The full gallery has 7,745 active paired references on 2,800 linked sources. A given heading can use at most one pair from a source. Each heading needs at least three sources.
3. **Fit the added scores.** Three cloze networks trained on 25,212 positions from 3,670 source groups over 4,050 optimizer updates on an RTX 5070 Ti. Near-duplicate context and answer pairs share weight. A development comparison selected a blend of model and local word evidence for the new headings with a common score offset of −0.5. The old 381 scores stay fixed. The separate grammar rank excludes matching immediate word frames.
4. **Change the mask.** Trim the original box by 4% or widen it by 6%, where the original image allows it. Each margin provides a sensitivity check on the same sign. More margins never increase the source count.
5. **Challenge every answer.** Find the reference with the strongest paired image similarity for the candidate. Remove the entire linked object across every heading and rescore all competitors. Language evidence and fitted visual weights stay fixed. This gives 11,329,420 candidate trials across 24,260 known positions. Only 418 headings still have three visual sources after removal. An unavailable rank is a failure. Each revised rank belongs to its own trial.
6. **Check the faster calculation.** A heading can lose at most one pair in a trial. The three strongest surviving values of each visual channel must lie in its original first four. Use this fact to update the affected headings and recompute their reference counts. Check ranks against literal removals for existing leading words and a fixed set of 16 additional headings on the initial batch of each stream.

## Results on known labels

We require two visible neighbours and screen out repeated answers in the surrounding window. The table uses the same 22,476 positions throughout. Earlier evaluations have informed design decisions on this archive. Treat these as repeated internal comparisons on held objects.

| Scoring rule | Correct first choices | Change |
| --- | ---: | ---: |
| Previous 381 headings | 18,022 | — |
| Add images with neutral wording for the new headings | 17,902 | −120 |
| Replace wording for every heading with the earlier expanded model | 17,604 | −418 |
| Refit wording for all headings | 18,084 | +62 |
| Keep the previous scores and fit the new headings | **18,146** | **+124** |

The gain of 0.552 percentage points comes entirely from coverage. Of 374 positions newly answerable, 161 are now first. The larger list displaces 37 earlier correct choices. Another 731 positions still have no correct option. On the 529 previously answerable rare positions, correct first choices fell from 263 to 261.

The first-choice gain has a 95% paired bootstrap interval of 0.428 to 0.678 points when resampling 2,970 linked sources. Resampling 813 spellings instead gives 0.305 to 0.884 points. Each uses 4,000 draws. The two views of dependence are separate. Neither accounts for repeated model development. [Notebook 77](../notebooks/77-source-removal.ipynb) reconstructs both sets of paired counts and a linearized standard error from the anonymous histograms. The bootstrap intervals are stored measurements.

On H23006 the correct label 牝 (*pìn*, female animal) replaces 牡 (*mǔ*, male animal). In the other direction, on HD178 the three crops all place 豐 (*fēng*, abundance) ahead of 盟 (*méng*, covenant). Removing H3955 restores the correct first choice. On H306 the previous correct 殺 (*shā*, kill) gives way to a different leader at every margin.

## Convincing errors

The local screen requires a combined rank in the first five on the original, both revised margins and after source removal. At **every** margin the drawing, rubbing and paired images must each rank in the first 20. The separate grammar rank must be in the first ten. The stricter version requires the combined choice to rank first in all four comparisons.

| Strict local test | All screened | Rare subset |
| --- | ---: | ---: |
| Positions | 22,476 | 529 |
| At least one answer retained | 9,114 | 33 |
| Correct among retained | 8,922 | 25 |
| Wrong when every co-listed answer is hidden | 753 | 14 |

The final row comes from a second trial with each primary heading and every directly co-listed alternative removed. Its denominators are 22,476 and 529. The strict rule can still accept the wrong word when the intended word is missing. It is particularly selective on rare signs.

A separate group-level test started with known sign groups and labelled visual references. It got 254 of 259 first choices right. A rule based on four of five fitted models kept only 22 groups, all correct with the answer present. Hiding the primary alone allowed a false group match between 月 (*yuè*, moon or month) and 夕 (*xī*, evening). The [catalogue documentation](https://huggingface.co/datasets/KLOBIP/OBIMD#hierarchical-character-metadata-supplement) distinguishes lookup labels from meaning in context. The [CUHK character resource](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%9C%88&sub=1) and [NTU discussion](https://case.ntu.edu.tw/blog/?p=43290) provide historical comparisons for the early forms. Removing every directly co-listed answer stopped that one group error. The five models share data, and low coverage limits this result.

## Decision on new words

Of 1,914 positions lacking a local reading, 797 remained across 738 plates in 726 linked sources. We allow one vote per source and distinct masked context within a form group. We require at least eight supporting sources and two thirds of the matched contexts. At least three must have disjoint words immediately beside the sign. Only 12 groups had enough evidence for this test. None passed.

| Requirement | Positions with a candidate | Choices | Groups meeting support and diversity |
| --- | ---: | ---: | ---: |
| Original first five | 797 | 3,985 | 3 |
| Also first five without one source | 760 | 1,797 | 2 |
| Also first five at both margins | 61 | 65 | 0 |
| Also agreement from images and wording | 58 | 62 | 0 |
| First throughout | 30 | 30 | 0 |

The 62 choices represent 58 positions. Four allow two competing words. Separately, 96 positions on 81 numbered plates in 68 linked sources have catalogue clues. None contributed to the 797 matched sites. The two Penn Museum inspection photos also stayed outside training and the source counts.

**No new translation is confirmed.** No passage has been reordered or given a new translation. The private reader exposes the ranked comparisons, source images and failed checks. The public package contains anonymous counts, selected plate-level ranks and reproducible checks. It excludes source images, full transcriptions and model weights.

## Reproduction

Run from the repository root with Python 3.10 or later. The notebook also needs a Jupyter environment for interactive execution. Its saved outputs are readable directly in GitHub.

~~~shell
python -B tools/source_removal.py
python -B -m unittest tools.test_source_removal
python -B tools/check.py
~~~

The [public code](../tools/source_removal.py) verifies the data digest and chart, rebuilds the two 24-word orders, checks paired changes and tests zero ranks, missing answers and the inclusive thresholds. It does not retrain the private model. The [notebook](../notebooks/77-source-removal.ipynb) uses these same measurements.
