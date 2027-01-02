# When the right word is missing

[Project Oracle](../README.md) · [Notebook 73](../notebooks/73-open-options.ipynb) · [Counts](../results/open-options.json) · [Chart](../results/open-options.svg) · [Tests](../tools/test_open_options.py)

On H32673 a disputed sign follows 佑 (*yòu*) and precedes 于 (*yú*) in a charge concerning Father Ding. We asked a model to rank 23 possible readings and gave it one more choice, to leave the position open. It took that option. The strongest named comparison was 燎 (*liáo*, burn an offering).

This distinction matters whenever a sign might have multiple parts. The lower square may represent 丁 (*dīng*) written beside the action, joined to it or forming part of a different graph. In those cases even a good list of single words could omit the right analysis.

![Known readings kept and false matches on other signs](../results/open-options.svg)

## A controlled omission

We used the [previous recognition work](paired-evidence.md) to design an experiment in which the model frequently encounters a list without a correct option. We distinguish a catalogue heading, used as a measurable answer on known positions, from a historical interpretation of the word.

1. **Construct practice questions.** We divided 594 development groups into two halves, using each half in turn as the other's reference bank. For eligible queries we presented similar examples with the correct heading present and then removed. Reference photos and drawings of a single object shared one group. The 23 evaluation headings and their recorded aliases were excluded as practice answers.
2. **Fit two learners.** A total of 3,179 queries yielded 5,768 questions. After 41 quality holds, the training set contained 2,569 positive questions and 3,158 without the answer. Each learner used three GPU fits of 1,350 updates. The first used image comparisons. The second added masked wording, image alignment, enclosed spaces and proportions. Both used a shared reference selection with a 10% contribution from wording. The difference cannot be attributed to grammar alone.
3. **Allow no match.** The three strongest reference groups contribute to a heading. A fourth can stand in after removal. Each heading competes against the strongest alternative and a fixed zero for no adequate match. When we omit the correct heading we recompute the competition. A deleted answer cannot influence the runner-up score.
4. **Set the cutoff on different objects.** On 442 calibration positions in 346 groups, take each group's largest incorrect score across the intact and deleted menus. The primary cutoff uses the upper 1% tail, with a floor at zero. A retained reading must have a unique first place above the cutoff and remain there after its closest reference family is removed across the entire list. A tie or insufficient evidence leaves it open.

These are repeated internal evaluations. The fitting groups and evaluation groups are disjoint for this task. Earlier observations of the evaluation material helped motivate this design. A final test on untouched groups is still needed.

## Correct choices and false substitutions

| Result | Previous rule | Image features | Images and text |
| --- | ---: | ---: | ---: |
| First choice correct among 429 | 381 | 388 | 387 |
| Correct answers retained | 102 | 213 | 169 |
| Wrong answers retained with the truth available | 0 | 0 | 0 |
| Held open | 327 | 216 | 260 |
| False matches after deleting the true answer from the 429 menus | 3 | 4 | 0 |
| False matches on 2,297 other positions | 13 | 22 | 6 |
| Of those, false matches on 370 unfamiliar examples | 0 | 5 | 1 |

The 429 target positions come from 353 groups. The second set starts with 2,304 positions. Seven unusable crops were excluded, leaving 2,297 positions in 738 groups. Another 20 stayed in the denominator as holds because of an exposure check. The unfamiliar subset spans 291 groups and overlaps the 2,297. The calculation uses the corrected position counts from the selected rows.

**The exact changes matter.** Of 102 correct answers retained previously, the combined learner kept 82, lost 20 and recovered 87 others. Both methods withheld 240 positions. Across the 353 groups, 78 gained more than they lost and 20 lost more than they gained. Giving each group equal weight changed the retained fraction from 24.6% to 39.6%.

Among the 13 earlier false matches, 11 disappeared and two remained. Four new ones appeared. Five of the six current errors were assignments to 田 (*tián*, hunt or field). The sixth involved 求 (*qiú*, seek) and 禱 (*dǎo*, petition). The wording could suit a request, but that does not identify the written graph.

The image learner keeps 44 more correct answers than the combined learner at a cost of 16 more false matches on the outside set. Reducing the combined cutoff to the 5% tail recovers 83 more correct answers. It also accepts one wrong answer among the positives, 11 when the answer is deliberately removed and 34 on the outside set. We retain the stricter rule for inspection. These thresholds do not express decipherment probabilities.

## New words

| Group | Scored positions | Leading named choice | Matching first choices | After removing the closest family |
| --- | ---: | --- | ---: | ---: |
| H32673 | 6 of 9 | 燎 (*liáo*, burn an offering) | 4 of 6 | 5 of 6 |
| H4493 | 2 of 4 | 御 (*yù*, ward off harm) | 2 of 2 | 2 of 2 |

The last column counts positions with the same named leader as the anchor after removing the leading candidate's closest reference family at each position. Several decisions reuse evidence. These counts are neither independent witnesses nor accepted readings. Four further diagnostic positions are outside this two-group ranking. The no-match alternative outranked all named choices on all twelve positions.

On **H32673**, the graph 尞 is the catalogue comparison for 燎. The drawing ranks it first, the rubbing fifth and the wording fourth. In the combined ranking it comes first among named alternatives. 告 (*gào*, report) ranks third and 焚 (*fén*, burn) thirteenth. The model retained only six of 47 rare examples. It retained none of the four known 焚 examples, making the low rank weak negative evidence. The [earlier examination of H32645](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=3) also cautions against treating a printed substitute as a decipherment.

On **H4493 and H8032**, the drawings have six and seven stable enclosed spaces. Among 321 known 御 examples, the largest count was five. The visual resemblance still needs a structural explanation.

The six-tab local reader now displays 184 ranked comparisons and their source images. It keeps modern readings and pinyin separate from the original signs. Three transcriptions with two modern characters each occupy a single catalogue position in this view. An earlier manuscript image, another printing and a second view of the same object remain linked.

**No new translation was accepted.** A credible claim would require an attested unresolved use, at least eight independent objects across at least three settings, a consistent word and grammar, reliable shape evidence and a check against earlier scholarship.

## Reproduce the comparison

Run these commands from the repository root with Python 3.10 or later. The [notebook](../notebooks/73-open-options.ipynb) goes through the same counts and a small paired example.

~~~text
python tools/open_options.py
python -m unittest discover -s tools -p test_open_options.py
python tools/check.py
~~~

Each row of the [public data](../results/open-options.json) gives the number of families with a pattern, followed by eight position counts within one family. Bits 1, 2 and 4 indicate an event for the previous rule, image learner and combined learner. Bin 0 means no method recorded the event. Bin 7 means all three did. Events are correct rank-one predictions in `first`, correct accepted answers in `kept`, and errors in the other three tables. Tables are independently aggregated, so they cannot be joined by row number. The per-word arrays contain position count, correct first choices and correct retentions in that order.

The public files reproduce the comparisons and arithmetic. Training and image verification require the private archive. See [Sources](sources.md) for dataset provenance and the [research log](research-log.md) for the sequence of experiments.
