# A same-bone check on 歲

> **Update on source separation.** The experiment below predates five additional catalogue links. The [revised study](grammar-cues.md) replaces the grammar and role scores for current use. The paired image comparison on H32645 remains a separate observation.

[Research](README.md) · [Notebook 48](../notebooks/48-grammar-check.ipynb) · [Data](../results/V6-grammar-check.json) · [Earlier grammar study](restoring-neighbors.md)

A grammar model repeatedly proposed 歲 (*suì*) on H32673. In a ritual sequence, the suggestion concerns an offering practice. Substituting the modern everyday sense “year” would distort the passage. H32645 carries a similar unresolved sign and an indexed 歲 in different lines. The two marks look substantially different in both views.

## The strongest objection comes from one object

| First form | Second form | Drawing | Rubbing | Combined |
| --- | --- | ---: | ---: | ---: |
| H32645, unresolved | H32645, 歲 | 0.125 | 0.230 | 0.151 |
| H32645, unresolved | H32673, unresolved | 0.953 | 0.859 | 0.882 |
| H32645, unresolved | H32742, unresolved | 0.928 | 0.850 | 0.870 |
| H32673, unresolved | H32742, unresolved | 0.944 | 0.875 | 0.893 |

Three existing image encoders supplied representations from each drawing and rubbing, pooling original and reflected features. The combined score gives three quarters of its weight to the weaker view. A cutoff of 0.475 came from the lower fifth percentile of 98 repeated labels on development objects. For each test comparison we used one pair per linked source group in different ordered lines of at least three positions.

- Of 167 repeated-label controls, 9 fell below the cutoff. The lowest score was 0.239.
- Of 258 different-label controls, 239 fell below the cutoff.
- Only 2 repeated pairs specifically tested 歲. The three cross-object comparisons are descriptive.

The H32645 contrast motivated this check. It weighs against a straightforward graphic identification with 歲. Different writers, alternative spellings and two words occupying a similar ritual slot remain possible. A pair of views describes one occurrence. These three records do not satisfy the independent evidence requirement for a translation.

## More context helps some words and hurts others

We expanded the training set to 16,182 masked positions from 3,105 linked groups. The model reconstructs the center and checks the visible neighboring words. Related views stay together. The earlier and expanded models answered the same one-position-per-group panel, including 240 positions whose reference answer was outside the list. We reused earlier held sources, so repeated research decisions can still favor this panel.

| Measure | Earlier | Expanded |
| --- | ---: | ---: |
| First choice | 327 / 1,259 | 346 / 1,259 |
| First five | 599 / 1,259 | 608 / 1,259 |
| First choice on the rare subset | 59 / 291 | 54 / 291 |
| Correct at the same 40 reviews | 37 / 40 | 36 / 40 |
| False alerts with the answer removed at that cutoff | 4 / 1,259 | 6 / 1,259 |

The expanded model gained 63 answers and lost 44. The paired 95% bootstrap interval spans −0.079 to +3.098 percentage points across 50,000 draws. The two-sided exact paired test gives *p* = 0.0814. Rare words lost five correct answers overall. The earlier review policy stays in place.

## Testing the role of a sign after a negative

For a second study we withheld 47 entire spellings across four rotations. Related forms were blocked. Twelve broad role labels came from reference lists. At 926 held groups, spelling-level results give rare signs equal weight. The models made 395 and 405 correct choices over 1,675 positions, yet both identified just 20 of 47 roles when we grouped predictions by spelling.

| Negative environment | Baseline | Revised | Revised with markers hidden |
| --- | ---: | ---: | ---: |
| 勿 or 弜 | 5 / 27 | 6 / 27 | 7 / 27 |
| 不 or 弗 | 42 / 80 | 39 / 80 | 18 / 80 |
| Both sets, excluding 其 | 14 / 50 | 15 / 50 | 9 / 50 |

A frequent spelling, 其 (*qí*), supplied 33 of the original 47 correct predictions across the two sets. Hiding markers did slightly better on the group most relevant to the curled sign. We cannot rely on the classifier to decide that sign's meaning. In four overlapping panels the model also proposed a missing word at 614 / 2,133, 529 / 2,075, 490 / 2,020 and 552 / 2,042 intact junctions. We leave the source text unchanged.

## Two contrasts worth keeping

The curled form has a catalogue label. Its precise function in these passages needs separate evidence. We kept 35 distinct source groups and local frames after filtering. Of 26 with a clear preceding sign, 20 follow 勿 or 弜 and 2 follow 不 or 弗. Among the first 20, 16 also have a known right neighbor. Eight of those 16 are on a list of possible actions.

We searched separate training groups for the same negative class followed directly by the next signs. Of 13 readable two-sign sequences, three recur without the intermediate form. Only one of 11 three-sign sequences does.

- **H2627 and H2626.** Both use the sequence beginning 御 (*yù*, here a protective rite) and naming Fu Hao. H2627 has an extra sign after 勿. The endings differ.
- **H1860.** A line about reporting to an ancestor recurs with a negative and the curled form together. Both elements change, so neither has an isolated effect. The sheet prompted the comparison and was kept outside the test.

These observations leave open a word modifying an action, a separate action or another construction. The test cannot distinguish “again” from “deliberately.” No modern Chinese translation was added.

## Source checks

We compared the claimed catalogue item and its neighbors on both sides. Of 18 additional records, 14 cleared the two-line content screen with 60 matched lines. Six of 1,889 earlier sides have stronger neighboring candidates. These are review flags. No catalogue ID was reassigned. A matched text alone cannot register a glyph on a photograph.

The public files contain aggregate measurements. Reference scans, model inputs and training checkpoints remain local. The [worked notebook](../notebooks/48-grammar-check.ipynb) reproduces the score pooling, paired tests and review counts without redistributing those materials.
