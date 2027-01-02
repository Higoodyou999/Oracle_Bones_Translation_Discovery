# A shared answer on nine objects

[Project Oracle](../README.md) · [Notebook 76](../notebooks/76-shared-vote.ipynb) · [Data](../results/shared-vote.json) · [Checks](../tools/shared_vote.py) · [Patch notes](../CHANGELOG.md)

A branched figure with a small box below appears on nine objects in the archive. The question is whether an existing Chinese word explains the sign in those inscriptions. One proposed reading, **禱** (*dǎo*, pray or petition), reached the first five choices on seven. After withdrawing the closest source objects, it reached the first five on one.

A second finding explains why even nine consistent appearances would still need scrutiny. We hid the correct heading 雨 (*yǔ*, rain). The model offered 牢 (*láo*, pen or sacrificial animal) in the first five on all nine objects. It had recovered 雨 in first place on all nine while that heading was available.

![A table of nine ranks in each of three source conditions. Seven, four and one rank among the first five. The number of correctly identified examples of prayer stays almost constant.](../results/shared-vote.svg)

## New words

**The reading remains open.** No new translation has been adopted. The following labels describe alternatives for the same disputed use. They do not constitute three discoveries. A catalogue form can also be used in more than one way.

| Candidate | Modern gloss | First five on three clear pairs | First five on all nine | Rank on H32673 |
| --- | --- | ---: | ---: | ---: |
| 禱 · dǎo | Pray or petition | 3 | 7 | 5 |
| 燎 · liáo, compared with 尞 | Burn an offering | 2 | 2 | 2 |
| 求 · qiú | Seek or request | 1 | 1 | 10 |
| 告 · gào | Report, possibly to an ancestor | 0 | 1 | 9 |

These four come first among 17 action comparisons on the three clearest pairs. Each rank uses the full 381 headings. The ordering favours more top-five appearances, then a better worst rank, then a smaller product of ranks. The score never gives a percentage of a discovery. The reader can also show all 381 labels, including names and uncertain catalogue forms.

H32673 mentions Father Ding, a libation and a sacrificial animal. The position could describe a rite. H30692 allows a personal name after the sign for divination. Missing neighbours on H30940 leave the grammatical role uncertain. A single word has to explain the position on each bone. No claim rests on how naturally a word fills an English paraphrase.

## Separating image dependence from language dependence

The three clearest pairs were identified from their shapes before comparing their word ranks. Each contributes three nearby image examples of 禱. One source contributes twice, so there are eight distinct source groups. Extending that search to all nine plates gives 14 groups. We removed entire groups before vocabulary construction and language fitting, and removed the same sources from retrieval. The earlier visual encoder stayed fixed. The experiment measures dependence on references and text, with earlier visual training still present.

| Evidence for 禱 | H30692 | H30940 | H32673 |
| --- | ---: | ---: | ---: |
| Images | 15 | 1 | 14 |
| Context | 3 | 58 | 9 |
| Combined | 4 | 1 | 5 |
| Retrain text without eight objects, retain original images | 3 | 1 | 5 |
| Remove eight objects in both places | 6 | 1 | 7 |
| Remove fourteen in both places | 7 | 2 | 8 |

For each of nine exclusion conditions we trained three language models, making 36,450 optimiser steps in this comparison. The 49 known positions labelled 禱 were scored before reviewing the disputed ones. The known results were 42 correct originally, 42 after the first exclusion and 41 after the wider one. We also removed three alternative sets of eight sources with 禱 and three unrelated sets. All three of the former kept the word in all three top fives, as did two of the unrelated sets. We cannot treat these few control conditions as an estimate of significance.

## A convincing wrong answer

Use three distinct linked objects with different surviving contexts. Look for exactly one label present in all three top fives. With a known word available, the procedure often worked. With no correct option, the same procedure could look conclusive.

| Heading set | Triples tested | Unique shared proposal | Correct | Passed the additional checks | Correct among those |
| --- | ---: | ---: | ---: | ---: | ---: |
| Answer available | 6,904 | 3,462 | 3,363 | 2,279 | 2,273 |
| Answer missing naturally | 202 | 33 | 0 | 4 | 0 |
| Answer deliberately hidden | 6,904 | 1,808 | 0 | 173 | 0 |

The additional checks require an image rank within twenty on all three and a text rank within ten on at least two. The last row uses the same triples as the first. Removing a label from a ranked list differs from retraining an encoder that has never seen its shape. Frequent signs contribute many groups. Using just the first triple per code, only 131 of 149 proposals were correct across 332 eligible codes. On 84 triples containing three rare examples, only 22 of 33 proposals were correct.

Of the 248 codes with at least nine examples and a known heading in the library, hiding that heading still produced 50 proposals on the initial triple. Seven survived in the top five on all six other objects. **Three** also met the initial image and text checks.

| Hidden label | Wrong proposal | Image ranks on the first three | Context ranks on the first three | Joint top five across nine |
| --- | --- | --- | --- | ---: |
| 月 · yuè | 夕 · xī | 1, 1, 1 | 5, 4, 156 | 9 |
| 雨 · yǔ | 牢 · láo | 1, 1, 1 | 10, 8, 162 | 9 |
| 好 · hǎo, catalogue label in a name | 妌, a competing name label | 1, 1, 1 | 1, 5, 1 | 9 |

These are wrong with respect to the withheld catalogue heading. The third example is useful as a control only. All nine occurrences have the same sign immediately before the name, even though their longer contexts differ. It illustrates why a count of objects and a count of grammatical settings need separate checks. A different control, hiding 大 (*dà*, great), produced the specific wrong proposal 禱 at ranks 4, 5 and 1. This is the same set of ranks as on the three clear open examples.

## Measuring the shape

A neural classifier and stroke counts examine a six-ended upper figure and the separate lower box. On an additional set with 53 examples of the target geometry and 176 others, the network detected 45 and reported 14 false matches. All 14 were among 72 examples of 卜 (*bǔ*, divine). Counting the drawing alone found 51 with zero false matches in this sample. Requiring the network and drawing together found 43. Requiring the rubbing as well left only 18. The single-reviewer geometry labels are provisional. The strict rule can miss a real shape in a faint image.

The scan covered 89,373 in-bounds known drawings. Of 3,274 with separable parts, none passed the complete test. No separate lower part appeared among 224 known 禱 drawings on 167 linked objects. Some 尞 forms show strokes inside the lower region. Among 1,941 coded positions lacking a local reading, the same three disputed objects met the strict shape rule. An unassigned local code can still have a published reading. On H30937, artificially joining two separately recorded signs would also pass the shape test. That illustration counts for neither a translation nor a tenth object.

## Recovering ink boundaries

We trained three networks for 1,550 steps each using 2,917 clean drawings and a pool of 3,197 outside line fragments from the training partition. A fragment from another object was overlaid on an input. During evaluation the model estimated how much existing ink to suppress. The main result averages the original and softened image scores before adding the fixed grammar term. No marks were added. The source images remain unchanged.

| Held-out sample | Eligible | Original correct | Blended correct | Gained | Lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main | 7,955 | 7,274 | 7,273 | 1 | 2 |
| Difficult | 2,710 | 1,742 | 1,821 | 94 | 15 |
| Additional | 12,392 | 10,194 | 10,274 | 91 | 11 |
| Flagged for outside ink | 4,892 | 2,893 | 3,051 | 186 | 28 |
| Rare among flagged | 62 | 20 | 21 | 2 | 1 |

The first three rows partition the 23,057 answerable cases. The last two overlap them. The evaluation started with 24,260 positions, including 1,203 without an available correct label. The gain of 3.23 percentage points on flagged cases has an internal object-resampled 95% interval of +2.67 to +3.82 points. The public resampling check draws from the same 2,358 anonymous object groups with a different random stream. The flagged rare sample gained just one. The filter did not fire on H32673.

## Reproduction

Use Python 3.11 or newer in the repository root. The aggregate checks use the standard library.

~~~text
python tools/shared_vote.py
python -m unittest tools.test_shared_vote
python tools/check.py
~~~

[Notebook 76](../notebooks/76-shared-vote.ipynb) reads the same results from the repository root or the notebook folder. The export stores only model outcomes, aggregate measurements and selected comparisons. It contains no images, inscription sequences, crop coordinates, training weights or file paths.

- **ink** contains a multiplicity and four counts on one object, in the order both wrong, gained, lost and both right. The interval resamples whole objects.
- **triples** contains a multiplicity, answer availability, first-triple flag, rare flag and two blocks of three values. Each block records the proposal outcome (0 absent, 1 incorrect, 2 correct), the additional checks and the number of six later objects retaining the word. A value of −1 means no follow-up set. A value of −2 means there was a set but no initial proposal. The second block hides the answer.
- **actions** and **trials** use the same nine-object order. Zero for a text rank means too few neighbours. **fixedImages** uses the three clear objects in the listed order. **score** records exact first choices and eligible cases. One unrelated control dropped a heading and lost four eligible positions. **falseTop** counts first-place guesses of 禱 among other labels, including unavailable ones.
- **illustrations** gives ranks for the three incorrect proposals that survived the nine-object and initial image and language criteria. **original** is the correct heading’s combined rank before removal. The other fields are the incorrect suggestion’s ranks after removal.

The published counts can reproduce these comparisons. A new historical reading would also require readable original marks, different grammatical settings, independence from a few comparison sources and an assessment of prior scholarship.
