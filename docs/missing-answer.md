# The cost of a plausible substitute

[Notebook 71](../notebooks/71-missing-answer.ipynb) · [Paired counts](../results/missing-answer.csv) · [Study totals](../results/missing-answer.json) · [Checks](../tools/missing_answer.py)

A wrong answer can look unusually convincing when the correct character is missing from the list. In one test, **seven separate settings all selected 三 (*sān*, three) after 四 (*sì*, four) was removed**. Dropping any one setting left the answer unchanged. Six settings passed both the image and the language checks for the wrong label.

This matters for the central problem of the project. An untranslated sign might be absent from every known-sign reference set. Repetition helps us establish a shape. A translation must also explain why a particular reading fits better than its strongest rivals, including the possibility that the answer is missing.

![Paired change in accuracy under three weighting rules](../results/missing-answer.svg)

## Who benefits from the new model

We matched 5,269 out of 5,560 held-out positions to both image and language records. The other 291 lacked a matched record and are outside all three comparisons. The main panel covers 713 linked object groups and 541 sign labels. The full gallery has no reference for 140 of these positions. They remain in the denominator.

| Test sample | Earlier 748 | Restricted 429 | New 748 | Position count |
|---|---:|---:|---:|---:|
| Main | 4,149 | 4,246 | **4,343** | 5,269 |
| Rare labels in the main set | **263** | 218 | 245 | 421 |
| Known 歲 (*suì*) in the main set | 23 | 24 | **25** | 28 |
| Separate reserve | 391 | **417** | 413 | 477 |
| Known neighbours on protected objects | 4,870 | 5,015 | **5,178** | 6,296 |

These are counts of correct first choices. Rows overlap, and the protected objects also carry the signs under investigation. That final row is a diagnostic. The reserve contains just one labelled 歲. The objects were excluded from model fitting but several of these evaluation panels appeared in earlier experiments. This is an iterative comparison on familiar benchmarks.

The new model recovered 347 positions and lost 153 compared with the earlier 748-label model. Per position the gain was **3.68 percentage points**. Averaging the change separately within each object and weighting the objects equally gives **+3.80 points**. Repeating the calculation for each label gives **−2.29 points**. Many familiar examples can outweigh a few losses on rarely seen labels.

Rare labels here have 1 to 16 examples in the protected grammar training counts. Twelve of 164 rare labels improved, 28 declined and 124 tied. The rare signs lost 18 correct first choices. Leaving out any one label leaves that loss negative. With each rare label given equal weight the change is **−6.30 points**. These results argue against replacing the earlier rare-sign scorer on the strength of the pooled total.

## What was trained

1. **Grammar.** We kept linked plates together and masked the test sign. The language comparison covers 429 labels. Removing 29 local neighbour patterns associated with the research examples reduced grammar training from 27,749 to 26,315 positions. The protected version recovered 1,592 of 5,560 known targets. A local sentence alone recovered 1,557. The experiment with the nearest neighbours hidden recovered 858.
2. **A shared list.** Of the 429 grammar labels, 415 have an image reference in the 748-label gallery. Missing evidence has an explicit mask. The new scorer compares each candidate with the real paired crops. It measures projections, crossings, enclosed space and small stroke differences. It does not generate or restore pixels. It learns from 6,795 positions and sets review cutoffs on a separate 3,295. We trained three seeds per configuration on the local GPU.
3. **Separate tests.** A blind scorer excluded 23 headings from its fitting examples and negative candidates. It recovered 533 of 649 positions with reference images for those labels available at evaluation. The main scorer can use the grammar model's prior exposure to those headings. Neither test demonstrates translation of an unknown character.
4. **Ablations.** The image baseline got 3,908 correct. Adding language and other features without the stroke measurements gave 4,320. The complete model got 4,343. Shuffling one neighbouring-passage input gave 4,353. We cannot credit the true pairing with the gain. The feature changes were motivated by earlier errors, and the same test cases are diagnostic.

## Allowing the answer to be absent

A positive score beats an explicit decline option. The review screen also requires agreement across seeds, a development-set margin, compatible image and language ranks, and stability when one setting is left out for groups. An accepted comparison still requires independent review.

On the ordinary list, 249 of the 5,269 main positions passed the screen and all agreed with the reference labels. None of the 421 rare signs or 28 known 歲 examples passed. The high precision comes with a strong cost in coverage. A separate protected-object control passed with its correct label outside the list.

We then withdrew the correct heading and recomputed the ranks of the remaining headings before applying the same screen. One of 5,129 single positions passed incorrectly. The one error in 106 removable seven-setting groups was the numeral substitution above. A group size can reuse examples from a shorter group. Combining those denominators would overstate the evidence.

## New words

**Confirmed translations** · None. From 86 recurring form groups, 1,006 matched usable positions produced 490 settings after controlling for linked objects and repeated local frames. No group passed the combined screen.

**Unverified proposal** · H32673 may describe a rite involving livestock for Father Ding. A comparison with 歲 (*suì*) would suggest 祭牲 (*jì shēng*, offering livestock). The actual verb remains open. We recovered 71 same-group results in 72 image retrieval slots across nine plates. Seven had enough surrounding text for the matched comparison. These slots reuse the same images and do not represent 71 independent bones.

| Diagnostic for 歲 | Result |
|---|---:|
| First in a single grammar setting | 3 of 7 |
| Pooled grammar rank | 1 of 429 |
| Top five by image in those settings | 0 of 7 |
| Image rank for H32673 alone | 604 of 748 |
| Joint rank for H32673 alone | 89 of 748 |
| Joint rank across all seven settings | 216 of 748 |

All 28 known examples in the matched test placed 歲 in the first four by image. A truly different spelling might evade the model. Evidence for the same written shape has not established its value. The earlier [context study](across-bones.md) used a different word list and reported four individual leads. Those results stay attached to that earlier comparison.

**Earlier readings and corrections** · An apparent grammar match to 貞 (*zhēn*, put a divination question) occurs in a name context. It is excluded. Five drawing references were corrected using the [Fudan catalogue](https://www.fdgwz.org.cn/ZhuLuLab/Home). A corrected lookup never contributes another object. [Wang Ziyang, examples 4 and 5](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=3) prints 杏 (*xìng*) as a typographic substitute for the disputed graph on H32645 and separately transcribes 歲 on that plate. He compares a similar formula on H3668. That parallel supplies a context check only. It does not identify H32673.

## Reproduction

```sh
python tools/missing_answer.py
python tools/missing_answer.py --scope rare
python tools/missing_answer.py --sample reserve --before small
python -m unittest discover -s tools -p "test_missing_answer.py"
python tools/check.py
```

The standard-library tool checks the paired counts and the SVG. Add `--render` to regenerate the chart. The [notebook](../notebooks/71-missing-answer.ipynb) also runs from its own directory. Each CSV row contains a multiplicity and eight outcome counts for one anonymous object or label profile. Bits 4, 2 and 1 indicate a correct earlier, restricted and new answer respectively. Multiply each bin by the number of copies. The two partitions describe the same outcomes. Do not sum them.

The table reconstructs first choices and sensitivity to deleting one unit. The separate JSON records the answers withdrawn, additional diagnostics and aggregate ranks. The public checks verify their internal consistency. Repeating the image experiments requires the original local research inputs. The public bundle contains no source images, full inscriptions, private identifiers or model weights.
