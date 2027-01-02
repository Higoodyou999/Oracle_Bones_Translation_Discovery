# Results

[Home](../README.md) · [Notebooks](../notebooks/README.md) · **[Patch Notes](../CHANGELOG.md)** · [Research](../docs/README.md) · **Results**

Each study links to the measurements behind it. We test sign recognition, reading order and interpretation separately. A model can identify every sign in a line and still misunderstand the sentence.

## Reading across sources

[V7.12 · Recognition across written forms](../docs/form-transfer.md) · [Anonymous patterns, paired counts and case ranks](form-transfer.json) · [Chart](form-transfer.svg) · [Notebook 78](../notebooks/78-form-transfer.ipynb)

[V7.11 · A word without its closest example](../docs/source-removal.md) · [Rank tables and paired counts](source-removal.json) · [Chart](source-removal.svg) · [Notebook 77](../notebooks/77-source-removal.ipynb) · [Checks](../tools/source_removal.py)

[V7.10 · A shared answer on nine objects](../docs/shared-vote.md) · [Grouped outcomes and ranks](shared-vote.json) · [Chart](shared-vote.svg) · [Notebook 76](../notebooks/76-shared-vote.ipynb) · [Checks](../tools/shared_vote.py)

[V7.9 · Context and the influence of one object](../docs/context-holdout.md) · [Eleven comparisons](context-holdout.json) · [Chart](context-holdout.svg) · [Notebook 75](../notebooks/75-context-holdout.ipynb) · [Checks](../tools/context_holdout.py)

[Separate marks on H32673](../docs/mark-windows.md) · [Eight paired comparisons](mark-windows.json) · [Chart](mark-windows.svg) · [Notebook 74](../notebooks/74-mark-windows.ipynb) · [Checks](../tools/mark_windows.py)

[When the right word is missing](../docs/open-options.md) · [Anonymous group counts](open-options.json) · [Chart](open-options.svg) · [Notebook 73](../notebooks/73-open-options.ipynb) · [Checks](../tools/open_options.py)

[Eight similar signs](../docs/paired-evidence.md) · [Counts and paired decisions](paired-evidence.json) · [Chart](paired-evidence.svg) · [Notebook 72](../notebooks/72-paired-evidence.ipynb) · [Checks](../tools/paired_evidence.py)

[Missing-answer test](../docs/missing-answer.md) · [Summary](missing-answer.json) · [Anonymous object and label counts](missing-answer.csv) · [Chart](missing-answer.svg) · [Notebook](../notebooks/71-missing-answer.ipynb) · [Check](../tools/missing_answer.py)

[Repeated contexts](../docs/across-bones.md) · [Summary](across-bones.json) · [Anonymous paired counts](across-bones.csv) · [Chart](across-bones.svg) · [Notebook](../notebooks/70-across-bones.ipynb) · [Check](../tools/across_bones.py)

[Shape checks](../docs/shape-controls.md) · [Outcomes](shape-controls.json) · [Coverage by training exposure](shape-coverage.json) · [Verification tool](../tools/shape_controls.py)

The new comparison recovered 19,638 of 26,679 known signs. Only 71 of 9,156 signs from withheld families passed the strict checks. No unassigned position cleared them.

[V7.8 counts](V7.8.json) · [Reader guide](../docs/neighbours.md) · [Verification tool](../tools/neighbours.py)

The passage search found 792 known targets with a matching neighbour in 1,356 eligible cases. In another check, 24 of 77 unanimous matches were still wrong after omitting the first source. The [tool](../tools/neighbours.py) can include every query and display the smaller result when references are missing.

[V7.7 results](V7.7.json) · [Anonymous paired counts](V7.7-pairs.json) · [Figure](V7.7-comparison.svg) · [Study](../docs/shared-sources.md) · [Notebook 69](../notebooks/69-shared-sources.ipynb)

The paired tables record frequencies of the same pattern of gains, losses and unchanged answers by heading and object group. Run `python tools/shared_sources.py --resample` from the repository root for an independent repeat. A positive mean change on four panels did not meet the heading-based lower bound on difficult passages.

[V7.6 paired outcomes](V7.6.json) · [Comparison chart](V7.6-comparison.svg) · [Study](../docs/folios.md) · [Notebook 68](../notebooks/68-folios.ipynb). Run `python -B tools/folios.py` to verify paired outcomes, resample headings and linked objects, and check the missing-answer trials.

[V7.5 anonymous outcomes](V7.5.json) · [Comparison chart](V7.5-comparison.svg) · [Study](../docs/print-order.md) · [Notebook 67](../notebooks/67-print-order.ipynb). Run `python -B tools/print_order.py` at the repository root to verify the results and resample 706 test pages.

[V7.4 anonymous outcomes](V7.4.json) · [Comparison chart](V7.4-comparison.svg) · [Study](../docs/lower-marks.md) · [Notebook 66](../notebooks/66-lower-marks.ipynb). Run `python -B tools/lower_marks.py` from the repository root to recover the paired image gains, class-balanced grammar results and conditional intervals. The file contains counts of outcome patterns for 382 drawing pairs, 61 held identities and 35 recorded variants. The 60 nearby grammar cases overlap the 256 two-action cases, which in turn belong to the twelve-action test.

[V7.3 anonymous outcomes](V7.3.json) · [Evidence chart](V7.3-roles.svg) · [Study](../docs/roles.md) · [Notebook 65](../notebooks/65-roles.ipynb). Run `python -B tools/roles.py` from the project root to check all 97 paired spelling outcomes, redraw the chart in memory and compare vision results with and without bronze training.

[V7.2 paired outcomes](V7.2.json) · [Repeated passages](V7.2-context.svg) · [Notebook 64](../notebooks/64-checks.ipynb) · [Study](../docs/checks.md). Run `python -B tools/checks.py` to reproduce gains and losses. Each compact grammar row has twelve binary outcomes and a frequency. The methods are alignment, single passage and companion passage, each with one, three, eight and deduplicated uses. The image and day comparisons use the same five-column count format as V7.

[V7.1 measurements](V7.1.json) · [Image comparison](V7.1-views.svg) · [Notebook 63](../notebooks/63-marks.ipynb) · [Study](../docs/marks.md). Run `python -B tools/marks.py` for paired changes and fresh uncertainty estimates. Each anonymous row gives cases, both correct, gains, losses and the number of groups with that pattern. The group and spelling panels summarize the same positions. Resample them separately.

[V7 measurements](V7.json) · [Paired gains and losses](V7-coverage.svg) · [Notebook 62](../notebooks/62-bronze.ipynb) · [Study notes](../docs/bronze.md). Run `python -B tools/bronze.py` from the repository root to reproduce changes by spelling family, check the figure and test rejection of inconsistent counts.

## Character discovery

[Decision rules for unfamiliar shapes](V6-rejection.json) · [Notebook 61](../notebooks/61-rejection.ipynb). Aggregate counts by family, response overlap and variant sensitivity.

[Commands and capture passages](V6-command-roles.json) · [Notebook 60](../notebooks/60-command-roles.ipynb). Paired decisions, held-spelling tests, larger candidate lists and source corrections.

[Parallel passages](V6-parallel-passages.json) · [Notebook 59](../notebooks/59-parallel-passages.ipynb). Within-object retrieval, missing answers, reference changes and 18 inspected plate numbers.

[Animal context](V6-animal-context.json) · [Notebook 58](../notebooks/58-animal-context.ipynb). Withheld animal terms, visual comparisons, reference omissions and H15918.

[Written forms](V6-written-forms.json) · [Notebook 57](../notebooks/57-written-forms.ipynb). Comparison lists, paired performance, 115 additional objects and repeated reference tests.

[Visible marker](V6-visible-marker.json) · [Notebook 56](../notebooks/56-visible-marker.ipynb). Paired counts by spelling, four internal blocks, omission controls and cue sensitivity.

[Eight sources](V6-eight-sources.json) · [Notebook 55](../notebooks/55-eight-sources.ipynb). Includes 51 sets of ranks, test counts, omissions and the H22698 comparison.

[Picture index](V6-picture-index.json) · [Notebook 54](../notebooks/54-picture-index.ipynb). Figure comparisons, local alignment counts, grammar controls and totals for the extra pages.

[Dates and actions](V6-dates-and-actions.json) · [Notebook 53](../notebooks/53-dates-and-actions.ipynb). Classification errors by role, scores for 22 pairs, image overlaps and blank-label checks.

[Unfamiliar spellings](V6-unfamiliar-spellings.json) · [Notebook 52](../notebooks/52-unfamiliar-spellings.ipynb). Six spelling groups, alternative methods, 16 confusion matrices and the image review totals.

[Independent comparisons](V6-independent-comparisons.json) · [Notebook 51](../notebooks/51-independent-comparisons.ipynb). Changes on repeated and separate panels, counts of accepted sources, errors and rare-word exclusions.

[Image and clause scores](V6-clause-and-form.json) · [Notebook 50](../notebooks/50-clause-and-form.ipynb). Paired gains and losses, date conflicts, the H14049 note and three sets of replacement examples.

[Grammar and source controls](V6-grammar-cues.json) · [Study](../docs/grammar-cues.md) · [Notebook 49](../notebooks/49-grammar-cues.ipynb). Revised group counts, paired tests, missing options, and a withdrawn verb on H22438.

[Same-bone and grammar controls](V6-grammar-check.json) · [Study](../docs/grammar-check.md) · [Notebook 48](../notebooks/48-grammar-check.ipynb). Includes visual controls, paired gains and losses, negative markers, and source review counts.


[Restoring neighboring words](V6-restoring-neighbors.json) · [Study](../docs/restoring-neighbors.md) · [Notebook 47](../notebooks/47-restoring-neighbors.ipynb). Paired gains and losses, hidden answers and four guesses tested by removing their usual phrases.

[Image competition](V6-image-rivals.json) · [Study](../docs/image-rivals.md) · [Notebook 46](../notebooks/46-image-rivals.ipynb). Known-sign tests with 972 spellings, an independent final panel, answer removal and a grammar check on 暮 (*mù*, dusk).

[Combined evidence](V6-combined-evidence.json) · [Study](../docs/combined-evidence.md) · [Notebook 45](../notebooks/45-combined-evidence.ipynb). Held-out spellings, reference removal and comparisons with no correct option. The file separates test positions, linked sources and repeated words.

[Rare signs](V6-rare-signs.json) · [Study](../docs/rare-signs.md) · [Notebook 44](../notebooks/44-rare-signs.ipynb). Visual retrieval, orientation checks, stacked signs and hunting verbs. The development, test, negative and additional panels stay separate. The 630 left-versus-right orderings come from 73 positions.

[Neighbor control](V6-neighbor-control.json) · [Study](../docs/neighbor-control.md) · [Notebook 43](../notebooks/43-neighbor-control.ipynb). The paired histograms count overlapping selections of eight from 16 source groups. Use the two margins to check the effect of removing neighbors.

[Two dates on H30732](V6-two-dates.json) · [Study](../docs/two-dates.md) · [Notebook 42](../notebooks/42-two-dates.ipynb). The layout panels overlap. The role matrices count held-out examples by reference row and predicted column.

[Locating a sign on an earlier print](V6-earlier-prints.json) · [Study](../docs/earlier-prints.md) · [Notebook 41](../notebooks/41-earlier-prints.ipynb). Placement and visible ink are measured separately. The earlier text and image predictions are unchanged.

[When the answer is missing](V6-missing-answers.json) · [Study](../docs/missing-answers.md) · [Notebook 40](../notebooks/40-missing-answers.ipynb)

[When the outline matches](V6-when-outlines-match.json) · [Study](../docs/when-outlines-match.md) · [Rebuild the comparison](../notebooks/39-when-outlines-match.ipynb)

[Independent examples](V6-independent-examples.json) · [Evidence and methods](../docs/independent-examples.md) · [Notebook 38](../notebooks/38-independent-examples.ipynb). Includes repeated rare-sign trials, changes when other passages are visible, equal reference budgets and 50 source checks.

[The words around a gap](V6-words-around.json) · [Study](../docs/words-around.md) · [Notebook 37](../notebooks/37-words-around.ipynb). Neighbor prediction, rare labels, repeated settings and source checks.

[Same words, different signs](V6-same-words.json) · [Study](../docs/same-words.md) · [Notebook 36](../notebooks/36-same-words.ipynb). Full text labels, paired image comparisons, four reference checks and missing answers.

[Prayer and visual comparisons](V6-prayer-check.json) · [Study](../docs/prayer-check.md) · [Notebook 35](../notebooks/35-prayer-check.ipynb). Known contexts, repeated reference draws, missing-family tests and the separate stroke check.

[Rain and boundaries](V6-rain-check.json) · [Study](../docs/rain-check.md) · [Notebook 34](../notebooks/34-rain-check.ipynb). Layout matrices, paired spelling errors, context tests and other-source substitutions.

[Sound clues](V6-sound-clues.json) · [Study](../docs/sound-clues.md) · [Notebook 33](../notebooks/33-sound-clues.ipynb). Counts and paired checks for recorded spellings, withheld proposals and local print alignment.

[Joined signs](V6-written-units.json) · [Study](../docs/written-units.md) · [Notebook 32](../notebooks/32-written-units.ipynb) covers 342 double labels and 5,214 additional single controls.

[Offering lists](V6-offering-lists.json) · [Study](../docs/offering-lists.md) · [Notebook 31](../notebooks/31-offering-lists.ipynb) checks paired amounts, role categories and the local detail in early printings.

[Source coverage](V6-source-coverage.json) · [Study notes](../docs/source-coverage.md) · [Notebook 30](../notebooks/30-source-coverage.ipynb) reconstructs the accuracy of one to four sources from the complete subset histograms.

[Source agreement](V6-source-agreement.json) · [Study notes](../docs/source-agreement.md) · [Notebook 29](../notebooks/29-source-agreement.ipynb) covers the image and text comparison, reference replacement and rare signs.

[Form and context](V6-form-and-context.json) · [Study notes](../docs/form-and-context.md) · [Notebook 28](../notebooks/28-form-and-context.ipynb) covers subtype comparisons, masked grammar, crop controls and the correction to the earlier missing-answer test.

[Missing labels and repeated votes](V6-missing-labels.json) · [Study notes](../docs/missing-labels.md) · [Notebook 27](../notebooks/27-missing-labels.ipynb) compares source counts, repeated alternatives and decisions left blank.

[Character pairs and joined entries](V6-joined-signs.json) · [Study notes](../docs/joined-signs.md) · [Notebook 26](../notebooks/26-joined-signs.ipynb) reports ordered recovery and paired differences between automatic and marked boxes.

[Rare sign controls](V6-rare-readings.json) · [Study notes](../docs/rare-readings.md) · [Notebook 25](../notebooks/25-rare-readings.ipynb) compares an expanded vocabulary, shared reference images and 8,171 hidden signs on lines with real gaps. The histograms support resampling by source group or by groups linked through image retrieval.

[Image and meaning checks](V6-meaning-checks.json) · [Study notes](../docs/meaning-checks.md) · [Notebook 24](../notebooks/24-meaning-checks.ipynb) compares full labels in 20,774 examples, two matched training sets, 1,826 dictionary roles and 39 readings checked in context. The calculation of source support for the open positions is separate.

[Repeated references](V6-repeated-references.json) · [Study notes](../docs/repeated-references.md) · [Notebook 23](../notebooks/23-repeated-references.ipynb) recomputes exact-label mismatches across 256 allocations of the same reference images, along with checks on day labels and possible names.

[Catalogue controls](V6-catalogue-controls.json) separate alternative transcriptions from other mismatches. The report includes five matched training runs in each of five conditions and a test of repeated ritual phrases. The original measurements above are preserved.

[Translation audit](../docs/reading-audit.md) · [Notebook 22](../notebooks/22-reading-audit.ipynb) checks the [aggregate results](V6-reading-audit.json) for whole signs, infrequent labels and alternative spellings.

[Eight bones per word](../docs/eight-bones.md) · [Notebook 21](../notebooks/21-eight-bones.ipynb) recomputes [137 per-word comparisons](V6-eight-bones.json). The [figure](eight-bones.svg) separates image evidence from the contribution of the surrounding signs. Run `python tools/eight_bones.py` from the repository root to verify it.

[The reading review](../docs/reading-review.md) · [Notebook 20](../notebooks/20-testing-a-reading.ipynb) uses [source counts and test matrices](V6-reading-review.json) to distinguish a missing entry from an unknown reading. Its H32090 decision supersedes the earlier study.

[The V6 study](../docs/V6.md) distinguishes modern spelling, cross-bone retrieval and detection of detached strokes. The revised spelling search matched 109 of 273 hidden examples. In a separate test, only four of 19 proposals repeated across six or more source families were correct. [Notebook 19](../notebooks/19-distinguishing-strokes.ipynb) recomputes these comparisons from [aggregate counts and anonymous group results](V6.json).

## Sign recovery on unfamiliar material

The [notebooks](../notebooks/README.md) walk through the comparisons. These tests use different groups of positions. A correct first choice means that the proposed label matched the hidden catalogue label.

| Test | Shape | Shape with short context | Shape with longer context |
| --- | ---: | ---: | ---: |
| [Long passages](../docs/V5-Patch-60.md) | 2,468 / 2,721 | 2,501 / 2,721 | 2,509 / 2,721 |
| Ordinary words in those passages | 393 / 458 | 399 / 458 | 398 / 458 |
| Unfamiliar forms of known words | 17 / 42 | 18 / 42 | 20 / 42 |
| Words withheld during training, with references at lookup | 145 / 202 | — | 163 / 202 |

The last row tests retrieval with labeled references. The [component study](../docs/V5-Patch-61.md) records a separate difficulty. The model recognized 1,666 of 1,745 single signs and 107 of 213 expected components inside compounds.

## Context in a ten-day formula

In the [ten-day study](../docs/V5-Patch-22.md), the sequence **旬亡□** (*xún wú* □) has a working interpretation of “Will the next ten days pass without trouble?” The last sign is visible but its exact reading remains uncertain.

We hid the first clue, then both clues, in the same 76 passages. The bars count how often the models supported a sense of trouble.

![Support fell from 73 of 76 passages to 26 when the ten-day sign was hidden, then to zero when both clues were hidden.](ten-day-context.svg)

| Visible clues | Support for “trouble” |
| --- | ---: |
| 旬 (*xún*) and 亡 (*wú*) | 73 / 76 |
| 亡 (*wú*) alone | 26 / 76 |
| Neither sign | 0 / 76 |

These counts measure model agreement with a proposed meaning. The true word is unknown. In the [aggregate data](V5-Patch-22.json), see `grammar.query` and compare `full`, `no_ten` and `no_pair` under `ten`.

## Studies and data

| Patch | Study | Data |
| --- | --- | --- |
| V5.11.7 | [A six-rayed mark above a box](../docs/V5-Patch-75.md) | [Enclosed areas, passage counts and character ranks](V5-Patch-75.json) |
| V5.11.6 | [Reading a detached stroke](../docs/V5-Patch-74.md) | [Family counts, image tests and passage scores](V5-Patch-74.json) |
| V5.11.5 | [Learning without the right word](../docs/V5-Patch-73.md) | [Missing answers, retained words and source counts](V5-Patch-73.json) |
| V5.11.4 | [Whole signs and missing words](../docs/V5-Patch-72.md) | [Matched visual tests, concealed words and passage turns](V5-Patch-72.json) |
| V5.11.3 | [Recovering known words and leaving unknowns open](../docs/V5-Patch-71.md) | [Refusals, long passages and cross-family controls](V5-Patch-71.json) |
| V5.11.2 | [Testing a wider vocabulary](../docs/V5-Patch-70.md) | [Vocabulary, alignment and link tests](V5-Patch-70.json) |
| V5.11.1 | [Weighing the evidence for each sign](../docs/V5-Patch-69.md) | [Word tests, order audit and museum counts](V5-Patch-69.json) |
| V5.10.9 | [Context clues and missing answers](../docs/V5-Patch-68.md) | [Paired tests and family counts](V5-Patch-68.json) |
| V5.10.8 | [Repeated signs and independent sources](../docs/V5-Patch-67.md) | [Anonymous source groups and label checks](V5-Patch-67.json) |
| V5.10.7 | [A misleading neighbor](../docs/V5-Patch-66.md) | [Neighbor and transfer tests](V5-Patch-66.json) |
| V5.10.6 | [Two forms beside the king](../docs/V5-Patch-65.md) | [Pairs](V5-Patch-65.json) · [Context](V5-Patch-65-context.json) |
| V5.10.5 | [Counting evidence across bones](../docs/V5-Patch-64.md) | [JSON](V5-Patch-64.json) |
| V5.10.4 | [Testing a proposed reading](../docs/V5-Patch-63.md) | [JSON](V5-Patch-63.json) |
| V5.10.3 | [Three source families per candidate](../docs/V5-Patch-62.md) | [JSON](V5-Patch-62.json) |
| V5.10.2 | [A recurring shape inside an enclosure](../docs/V5-Patch-61.md) | [JSON](V5-Patch-61.json) |
| V5.10.1 | [Longer passages and hidden words](../docs/V5-Patch-60.md) | [JSON](V5-Patch-60.json) |
| V5.9.1 | [Matching each rubbing to its drawing](../docs/V5-Patch-59.md) | [JSON](V5-Patch-59.json) |
| V5.8.8 | [Did the king predict pigs or trouble?](../docs/V5-Patch-58.md) | [JSON](V5-Patch-58.json) |
| V5.8.7 | [Did the king dream of killing ten hares or setting ten traps?](../docs/V5-Patch-57.md) | [JSON](V5-Patch-57.json) |
| V5.8.6 | [Did the prince dream of his own image or of recovery?](../docs/V5-Patch-56.md) | [JSON](V5-Patch-56.json) |
| V5.8.5 | [Whom did the king dream of? Testing 妻 and 敏 on H17382](../docs/V5-Patch-55.md) | [JSON](V5-Patch-55.json) |
| V5.8.4 | [A drum beside a sickness sign. What happened to Fu Hao?](../docs/V5-Patch-54.md) | [JSON](V5-Patch-54.json) |
| V5.8.3 | [One name in three forms. Who comes before 羌甲?](../docs/V5-Patch-53.md) | [JSON](V5-Patch-53.json) |
| V5.8.2 | [A prayer for rain and two offerings. Does the curved sign match 求?](../docs/V5-Patch-52.md) | [JSON](V5-Patch-52.json) |
| V5.8.1 | [Who served the king, and what did they bring?](../docs/V5-Patch-51.md) | [JSON](V5-Patch-51.json) |
| V5.7.9 | [What comes before the offering?](../docs/V5-Patch-50.md) | [JSON](V5-Patch-50.json) |
| V5.7.8 | [A possible word for a royal offering](../docs/V5-Patch-49.md) | [JSON](V5-Patch-49.json) |
| V5.7.7 | [Will Zi Shang recover?](../docs/V5-Patch-48.md) | [JSON](V5-Patch-48.json) |
| V5.7.6 | [A raised dish and the grain from Ding](../docs/V5-Patch-47.md) | [JSON](V5-Patch-47.json) |
| V5.7.5 | [A name recovered and four animals in dispute](../docs/V5-Patch-46.md) | [JSON](V5-Patch-46.json) |
| V5.7.4 | [Who would muster three thousand people?](../docs/V5-Patch-45.md) | [JSON](V5-Patch-45.json) |
| V5.7.3 | [A rite for Sī Yú and a harvest question](../docs/V5-Patch-44.md) | [JSON](V5-Patch-44.json) |
| V5.7.2 | [Jade gifts and the sign beside a hand](../docs/V5-Patch-43.md) | [JSON](V5-Patch-43.json) |
| V5.7.1 | [Two readings for a sign in the deer hunts](../docs/V5-Patch-42.md) | [JSON](V5-Patch-42.json) |
| V5.6.9 | [Two ways to write recovery on HD241 and HD467](../docs/V5-Patch-41.md) | [JSON](V5-Patch-41.json) |
| V5.6.8 | [How a foot beside a road gives 延 on HD264](../docs/V5-Patch-40.md) | [JSON](V5-Patch-40.json) |
| V5.6.7 | [The dark horse and a disputed verb on HD191](../docs/V5-Patch-39.md) | [JSON](V5-Patch-39.json) |
| V5.6.6 | [A missing rain sign and the hand above the stand](../docs/V5-Patch-38.md) | [JSON](V5-Patch-38.json) |
| V5.6.5 | [Tracking Lord Jin across ten bones](../docs/V5-Patch-37.md) | [JSON](V5-Patch-37.json) |
| V5.6.4 | [Three ancestors and a food offering](../docs/V5-Patch-36.md) | [JSON](V5-Patch-36.json) |
| V5.6.3 | [Dance titles, linked figures and two readings of 羌](../docs/V5-Patch-35.md) | [JSON](V5-Patch-35.json) |
| V5.6.2 | [A prayer, a date and a disputed ritual](../docs/V5-Patch-34.md) | [JSON](V5-Patch-34.json) |
| V5.6.1 | [Which character fits?](../docs/V5-Patch-33.md) | [JSON](V5-Patch-33.json) |
| V5.5.4 | [A day, a rite or a number?](../docs/V5-Patch-32.md) | [JSON](V5-Patch-32.json) |
| V5.5.3 | [A feast or a group of people?](../docs/V5-Patch-31.md) | [JSON](V5-Patch-31.json) |
| V5.5.2 | [Tonight or this month?](../docs/V5-Patch-30.md) | [JSON](V5-Patch-30.json) |
| V5.5.1 | [Reading numbers, names and commands](../docs/V5-Patch-29.md) | [JSON](V5-Patch-29.json) |
| V5.4.6 | [One shape, four contexts and five readings on HD467](../docs/V5-Patch-28.md) | [JSON](V5-Patch-28.json) |
| V5.4.5 | [A possible hunting rite and 964 whole rubbings](../docs/V5-Patch-27.md) | [JSON](V5-Patch-27.json) |
| V5.4.4 | [Arrival, offerings and disputed passage endings](../docs/V5-Patch-26.md) | [JSON](V5-Patch-26.json) |
| V5.4.3 | [Shared images and competing readings](../docs/V5-Patch-25.md) | [JSON](V5-Patch-25.json) |
| V5.4.2 | [Words held out of training and seven order reviews](../docs/V5-Patch-24.md) | [JSON](V5-Patch-24.json) |
| V5.4.1 | [Millet, unusual endings and shuffled signs](../docs/V5-Patch-23.md) | [JSON](V5-Patch-23.json) |
| V5.3.7 | [Ten-day questions](../docs/V5-Patch-22.md) | [JSON](V5-Patch-22.json) |
| V5.3.6 | [Reading order](../docs/V5-Patch-21.md) | [JSON](V5-Patch-21.json) |
| V5.3.5 | [Line endings and crack notes](../docs/V5-Patch-20.md) | [JSON](V5-Patch-20.json) |
| V5.3.4 | [Month or evening](../docs/V5-Patch-19.md) | [JSON](V5-Patch-19.json) |
| V5.3.3 | [Whole rubbings](../docs/V5-Patch-18.md) | [JSON](V5-Patch-18.json) |
| V5.3.2 | [Titles and dates](../docs/V5-Patch-17.md) | [JSON](V5-Patch-17.json) |
| V5.3.1 | [The ritual calendar](../docs/V5-Patch-16.md) | [JSON](V5-Patch-16.json) |
| V5.2.8 | [Lookalikes for 祭 (jì)](../docs/V5-Patch-15.md) | [JSON](V5-Patch-15.json) |
| V5.2.7 | [Repeated names](../docs/V5-Patch-14.md) | [JSON](V5-Patch-14.json) |
| V5.2.6 | [Handwriting](../docs/V5-Patch-13.md) | [JSON](V5-Patch-13.json) |
| V5.2.5 | [Names and variants](../docs/V5-Patch-12.md) | [JSON](V5-Patch-12.json) |
| V5.2.4 | [Parts of a sign](../docs/V5-Patch-11.md) | [JSON](V5-Patch-11.json) |
| V5.2.3 | [Shape and grammar](../docs/V5-Patch-10.md) | [JSON](V5-Patch-10.json) |
| V5.2.2 | [Campaign targets](../docs/V5-Patch-9.md) | [JSON](V5-Patch-9.json) |
| V5.2.1 | [Ritual recipients and places](../docs/V5-Patch-8.md) | [JSON](V5-Patch-8.json) |
| V5.1.7 | [Matching historical scans](../docs/V5-Patch-7.md) | [JSON](V5-Patch-7.json) |
| V4.1.5 | [Catalogue gaps](../docs/V4-Patch-5.md) | [JSON](V4-Patch-5.json) |
| V3.1.6 | [The white animal](../docs/animal-review.md) | [JSON](animal-review.json) |

### Earlier benchmarks

- [Recurring signs](../docs/V3-Patch-4.md) · [Chart](context-transfer.svg) · [Notebook](../analysis/cross-bone-V3-Patch-4.ipynb)
- [Offerings](../docs/V3-Patch-5.md) · [Chart](offerings.svg) · [Notebook](../analysis/offerings-V3-Patch-5.ipynb)
- [Reading order through V3.1.5](../docs/evaluation.md) · [Chart](reading-order.svg) · [CSV](reading-order.csv)

The [early summary](summary.json) covers work through V3.1.5. Use the [run index](../docs/releases.md) or its [JSON mapping](releases.json) to match an archive identifier with a patch. See [Sources](../docs/sources.md) for the underlying collections.

## Verify the results

Run this command from the repository root with Python 3.10 or later.

```sh
python tools/check.py
```

The checker uses the Python standard library to verify published totals, charts and local links. It runs without the private archive or a GPU. Reproducing model training requires the local data.
