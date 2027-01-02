# Research notebooks

[Project Oracle](../README.md) · **Notebooks** · [Patch notes](../CHANGELOG.md) · [Studies](../docs/README.md) · [Results](../results/README.md)

These notes follow one sign from the surface of a bone to a shortlist of Chinese readings. Each notebook opens with the evidence, works through a method in Python and records the limits of the result. The saved outputs are readable directly on GitHub.

## Reading order

| Notebook | Working notes |
| --- | --- |
| [01 · Building the inscription archive](01-archive.ipynb) | Count objects, views and passages separately. Group copies before splitting the data. Trace which material entered the training set. |
| [02 · Reading order on rubbings](02-reading-order.ipynb) | Reconstruct neighboring signs, detect a line split or a false join, then compare the same measures across earlier runs. |
| [03 · Learning from long passages](03-long-context.ipynb) | Compare image and language models on the same hidden positions. Separate the ordinary-word test from the experiment with words withheld during training. |
| [04 · Evidence for a character reading](04-character-evidence.ipynb) | Follow the enclosure on H471. Test the proposed reading 牢 (*láo*) against signs on the same object and assess the inner resemblance to 酉 (*yǒu*). |
| [05 · Comparing unfamiliar characters](05-comparing-characters.ipynb) | Hide a character during training and retrieve it from three other families. Trace which signs benefit from grammar and which lose ground. |
| [06 · Testing a proposed reading](06-testing-a-reading.ipynb) | Follow one proposed word from a six-to-one majority through a known error, two positions on the same bone and a challenge from neighboring signs. |
| [07 · Counting independent evidence](07-independent-evidence.ipynb) | Count each family once, follow a mistake across nine families and compare galleries with three to twenty examples. |
| [08 · Testing pairs of written forms](08-variant-pairs.ipynb) | Separate a visual match from a word, reproduce the two false pairings and inspect the effect of adding comparison labels. |
| [09 · Unfamiliar spellings and neighboring signs](09-neighbor-transfer.ipynb) | Count false guesses after 王, reconstruct the results on unseen forms and identify where strict confirmation breaks down. |
| [10 · Repeated signs and independent sources](10-source-dependence.ipynb) | Rebuild the source groups, compare three overlap thresholds and separate a change of column from a change of speaker. |
| [11 · Context clues and missing answers](11-context-controls.ipynb) | Compare paired grammar models, resample whole families and trace a false positive to a missing animal label. |
| [12 · Weighing the evidence for each sign](12-weighing-evidence.ipynb) | Change the answer list, measure the influence of each image and distinguish missed signs from incorrect reading order. |
| [13 · Testing a wider vocabulary](13-wider-vocabulary.ipynb) | Follow the arrow example through 360 choices, measure the cost of an extra competitor and distinguish matching a line from reading a sign. |
| [14 · Recovering known words and leaving unknowns open](14-missing-answers.ipynb) | Reconstruct a false lead supported by 29 families. Compare top-ranked words, selections and withheld readings on unfamiliar forms. |
| [15 · Checking whole signs and the role of a missing word](15-whole-signs.ipynb) | Trace five extra first-place matches and two extra confident errors. Recalculate the family threshold for a possible offering and the effect of hiding nearby signs. |
| [16 · Learning without the right word](16-missing-words.ipynb) | Follow 98 newly introduced mistakes and 40 that disappeared. Compare hiding a word after training with leaving it out from the start. |
| [17 · Reading a detached stroke on two bones](17-rubbing-components.ipynb) | Recalculate the gain by source family, compare displaced marks with wrong rubbings and follow the two strongest examples back to their grammar. |
| [18 · Reading a sign above an enclosure](18-lower-enclosures.ipynb) | Compare known readings on unfamiliar bones, estimate variation across families and distinguish a measured box from a proposed word. |
| [19 · A single stroke changes the reading](19-distinguishing-strokes.ipynb) | Test the two side marks of 分 (*fēn*), compare 82 known sign groups and separate a ritual role from a word. |
| [20 · Testing a reading against its strongest alternatives](20-testing-a-reading.ipynb) | Review the earlier transcription of H32090, count paired scans once and test the crossing on H3140 using [aggregate measurements](../results/V6-reading-review.json). |
| [21 · Eight bones per word](21-eight-bones.ipynb) | Recompute ranks for [137 known words](../results/V6-eight-bones.json), test the effect of additional inscriptions and examine a personal name that already has a published reading. |
| [22 · Evidence for a modern translation](22-reading-audit.ipynb) | Recheck [whole signs and rare labels](../results/V6-reading-audit.json), remove familiar spellings and trace a rank back to its evidence. |
| [23 · Repeated evidence and the risk of a false reading](23-repeated-references.ipynb) | Recompute the effects of [256 reference allocations](../results/V6-repeated-references.json), check [alternative spellings](../results/V6-catalogue-controls.json) and test how dates, names and repeated phrasing affect interpretation. |
| [24 · One sign, two meanings](24-meaning-checks.ipynb) | Trace a year count mistaken for a ritual, compare [image and grammar tests](../results/V6-meaning-checks.json) and count the separate sources behind a repeated phrase. |
| [25 · Rare signs in passages with real gaps](25-rare-readings.ipynb) | Compare [two readings of H4493](../docs/rare-readings.md), measure the effect of repeated evidence and reproduce the [test on 8,171 known signs](../results/V6-rare-readings.json). |
| [26 · Reading two characters in one sign](26-joined-signs.ipynb) | Compare automatic crops with marked boxes and check [the proposed components of H36003 and H35903](../docs/joined-signs.md) using [grouped measurements](../results/V6-joined-signs.json). |
| [27 · When the answer is missing](27-missing-labels.ipynb) | Reconstruct [the eight-source test](../docs/missing-labels.md) on 73 spellings from the [vote counts](../results/V6-missing-labels.json). |
| [28 · Form and context](28-form-and-context.ipynb) | Compare [the crop on H32318 and unfamiliar spellings](../docs/form-and-context.md) using [matched retrieval, missing labels and action votes](../results/V6-form-and-context.json). |
| [29 · Agreement across sources](29-source-agreement.ipynb) | Follow [three lost rare signs](../docs/source-agreement.md) and reproduce [the coverage and error counts](../results/V6-source-agreement.json). |
| [30 · Source coverage](30-source-coverage.ipynb) | Audit [drawing and rubbing pairs](../docs/source-coverage.md) and reconstruct [all four-source comparisons](../results/V6-source-coverage.json). |
| [31 · Offering lists](31-offering-lists.ipynb) | Inspect [three numerical patterns](../docs/offering-lists.md) and recalculate [the grammar and fragment checks](../results/V6-offering-lists.json). |
| [32 · Joined signs](32-written-units.ipynb) | Compare [whole signs and proposed splits](../docs/written-units.md) and audit [all seven control sets](../results/V6-written-units.json). |
| [33 · Sound clues](33-sound-clues.ipynb) | Recalculate [choices on held-out sources](../results/V6-sound-clues.json) and audit [the eight withheld matches](../docs/sound-clues.md). |
| [34 · One sign, two shapes](34-rain-check.ipynb) | Reconcile [false splits and correct pairs](../results/V6-rain-check.json) and compare [unfamiliar spellings](../docs/rain-check.md) under two weighting schemes. |
| [35 · A missing word before prayer](35-prayer-check.ipynb) | Compare [seven known prayer examples](../docs/prayer-check.md) and measure [false visual matches](../results/V6-prayer-check.json) when the correct choice is missing. |
| [36 · Identical wording, different signs](36-same-words.ipynb) | Compare [three readings of a recurring formula](../docs/same-words.md), reproduce [known-sign gains](../results/V6-same-words.json) and count persistent false matches. |
| [37 · The words around a gap](37-words-around.ipynb) | Reconstruct [rare-sign gains](../results/V6-words-around.json) and [the tests of repeated wording](../docs/words-around.md) when the right answer is unavailable. |
| [38 · Independent examples](38-independent-examples.ipynb) | Inspect [the HD267 correction](../docs/independent-examples.md), compare reference budgets and replay the [H5280 evidence counts](../results/V6-independent-examples.json). |
| [39 · When the outline matches](39-when-outlines-match.ipynb) | Compare [the original and retrained image tests](../docs/when-outlines-match.md) and audit [missing references](../results/V6-when-outlines-match.json). |
| [40 · When the answer is missing](40-missing-answers.ipynb) | Rebuild [paired gains and losses](../docs/missing-answers.md) and check [other spellings](../results/V6-missing-answers.json). |
| [41 · Locating a sign on an earlier print](41-earlier-prints.ipynb) | Compare [two pieces of H31981](../docs/earlier-prints.md) and reconstruct the [location and ink checks](../results/V6-earlier-prints.json). |
| [42 · Two dates on H30732](42-two-dates.ipynb) | Rebuild the [placement and role tests](../docs/two-dates.md) and check the [position counts](../results/V6-two-dates.json). |
| [43 · A familiar numeral](43-neighbor-control.ipynb) | Compare [neighbors and word identity](../docs/neighbor-control.md), audit the 29-word test and rebuild the [paired control counts](../results/V6-neighbor-control.json). |
| [44 · Rare signs and stroke direction](44-rare-signs.ipynb) | Audit [mirror errors](../docs/rare-signs.md), inspect the hunting-verb test and recompute [joined-sign results](../results/V6-rare-signs.json). |
| [45 · When a combined score is misleading](45-combined-evidence.ipynb) | Reproduce the [reference-removal test](../results/V6-combined-evidence.json) and follow [three readings](../docs/combined-evidence.md) through their strongest counterexamples. |
| [46 · Distinguishing a resemblance from a reading](46-image-rivals.ipynb) | Inspect a broken reference on [H32673](../docs/image-rivals.md) and separate the [results for familiar and unfamiliar forms](../results/V6-image-rivals.json). |
| [47 · Checking the words around a missing sign](47-restoring-neighbors.ipynb) | Track the gains on rare words and follow [four failed predictions](../docs/restoring-neighbors.md) through [matched removals](../results/V6-restoring-neighbors.json). |
| [48 · Testing a reading against the same bone](48-grammar-check.ipynb) | Recompute the [H32645 comparisons](../docs/grammar-check.md), compare rare-word errors and examine the effect of a negative marker. |
| [49 · Names and repeated questions](49-grammar-cues.ipynb) | Reproduce the [linked source comparison](../docs/grammar-cues.md) and trace a personal name that misled all nine models. |
| [50 · A report mark and an uncertain rite](50-clause-and-form.ipynb) | Recompute the [image and context comparison](../docs/clause-and-form.md) and check a proposed reading against 541 different examples. |
| [51 · Independent comparisons](51-independent-comparisons.ipynb) | Check [groups of related inscriptions](../docs/independent-comparisons.md), count reused sources and distinguish a correct image group from a correct word. |
| [52 · Unfamiliar spellings](52-unfamiliar-spellings.ipynb) | Reconstruct the [blind spelling test](../docs/unfamiliar-spellings.md), inspect action errors and check the cost of duplicate images. |
| [53 · Dates and actions](53-dates-and-actions.ipynb) | Rebuild the [calendar comparison](../docs/dates-and-actions.md), examine the 22 pairs and trace the exclusions for repeated scans. |
| [54 · Following the right drawing](54-picture-index.ipynb) | Check the [31 possible shifts](../docs/picture-index.md) and compare subject and date predictions with and without parallels. |
| [55 · Eight sources for one word](55-eight-sources.ipynb) | Recompute the [51 sets of hidden words](../docs/eight-sources.md), balance the score by word and check H22698 without a repeated expression. |
| [56 · A visible marker](56-visible-marker.ipynb) | Recalculate the [paired tests](../docs/visible-marker.md), separate out 于 and test for missing alternatives. |
| [57 · Comparing written forms](57-written-forms.ipynb) | Reconstruct the [alternative comparisons](../docs/written-forms.md), from 98 possible answers to a separate panel of 115 objects. |
| [58 · Reading the neighboring animal](58-animal-context.ipynb) | Check [the H15918 hypothesis](../docs/animal-context.md) against held-out verbs, related drawings and a contested reference. |
| [59 · Matching parallel passages](59-parallel-passages.ipynb) | Check [H16779 and 18 local lookups](../docs/parallel-passages.md) and trace false matches when no correct answer is available. |
| [60 · Testing a name against an action](60-command-roles.ipynb) | Compare [commands and fishing passages](../docs/command-roles.md), trace paired errors and check the rank of 夾 (*jiā*) on H10471. |
| [61 · Knowing when a match is weak](61-rejection.ipynb) | Reconstruct [two decision rules](../docs/rejection.md), measure calls lost and recovered, and remove documented variants together. |
| [62 · Reading the language of offerings](62-bronze.ipynb) | Measure the contribution of bronze forms, reconstruct gains and losses, test grammar and evaluate the [evidence on H4493](../docs/bronze.md). |
| [63 · One sign or two](63-marks.ipynb) | Recreate the paired image comparison, measure false splits, and separate [two proposed readings of a ten-day question](../docs/marks.md) from a new identification. |
| [64 · Reading the same sign across bones](64-checks.ipynb) | Recover the hidden-spelling comparisons, measure how often the model declines to answer and inspect [the royal rite on H22698](../docs/checks.md). |
| [65 · Reading an unnamed sign in context](65-roles.ipynb) | Compare hidden spellings one passage at a time, remove the right category and follow the [wine vessel example](../docs/roles.md) through both image galleries. |
| [66 · Distinguishing a lower mark from a second sign](66-lower-marks.ipynb) | Reconstruct changes in two-way image retrieval, compute uncertainty for the two-action test and follow the [H32673 comparison](../docs/lower-marks.md). |
| [67 · A verb before the king and a turn between columns](67-print-order.ipynb) | Resample 706 pages, compare the costs of missed links and crossings, and trace an apparent new match to a [known join](../docs/print-order.md). |
| [68 · Seven locations and the mark below the sign](68-folios.ipynb) | Compare the same cut with a different bone, remove the true answer, and test how often eight matches share [one bronze image](../docs/folios.md). |
| [69 · Missing references and the same sign on another bone](69-shared-sources.ipynb) | Reconstruct paired gains and losses, test a partial dictionary and repeat the uncertainty analysis using [anonymous counts](../results/V7.7-pairs.json). |
| [70 · Comparing repeated contexts across bones](70-across-bones.ipynb) | Rebuild a rare-word test from [paired outcomes](../results/across-bones.csv), remove each label in turn and follow the proposed reading of H32673. |
| [71 · The cost of a plausible substitute](71-missing-answer.ipynb) | Reconstruct the [paired 748-label test](../results/missing-answer.csv), compare equal weighting by label and object, and examine a wrong answer that survived seven settings. |
| [72 · Eight similar signs and a missing meaning](72-paired-evidence.ipynb) | Recompute [matched outcomes](../results/paired-evidence.json), inspect H32673 without its closest reference and see why a model that recovers more single words can fail on mixed passages. |
| [73 · Reading a sign when every choice may be wrong](73-open-options.ipynb) | Use [group counts](../results/open-options.json) to separate new correct answers from lost ones. Test the cost of a missing word, inspect rare examples and follow H32673 to an open decision. |
| [74 · Recognition of rare signs and separate marks](74-mark-windows.ipynb) | Use [anonymous outcomes](../results/mark-windows.json) to separate the effect of adding 1,097 references from the scoring rule. Inspect a false split and the cost of using a misread neighbour. |
| [75 · Context and the influence of a single object](75-context-holdout.ipynb) | Use [paired outcomes](../results/context-holdout.json) to separate nearby word counts from a wider grammar model. Test whether a six-object pattern depends on restricting the candidate list. |

Read **04** and **05** together for the H471 comparison. The three earlier notebooks explain how a copied image, an incorrect passage boundary or a familiar formula can make the evidence seem stronger than it is.

## Running the examples

Open any notebook in Jupyter with a Python 3.10 or newer kernel. Restart the kernel and run all cells in order. The examples use the Python standard library, small worked examples and published aggregate counts. Each notebook runs independently. Where a companion CSV is available, the reading-order notebook checks it against the included measurements.

The calculations reproduce comparisons and diagnostic examples. The original GPU experiments depend on the local images, data splits and trained weights. Their inputs and restrictions are documented in [Sources](../docs/sources.md). See the [long-passage measurements](../results/V5-Patch-60.json) and [component measurements](../results/V5-Patch-61.json) for the recorded test counts. The fifth notebook checks [reference results](../results/V5-Patch-62.json) when the file is present. The sixth uses a small example and [published counts](../results/V5-Patch-63.json) from the check on H32397. The seventh requires [the family and reference counts](../results/V5-Patch-64.json). The eighth reads the [pair tests](../results/V5-Patch-65.json). The [follow-up study](../docs/V5-Patch-65.md#restoring-nearby-words) reports the effect of showing more neighboring signs. The ninth uses the [neighbor and transfer tests](../results/V5-Patch-66.json). The tenth rebuilds the groups from [anonymous plate indices](../results/V5-Patch-67.json). The eleventh uses [anonymous family counts](../results/V5-Patch-68.json) to measure the effect of a grammar clue. The twelfth uses [paired model results and order counts](../results/V5-Patch-69.json) to measure gains and losses. The thirteenth uses [model and alignment results](../results/V5-Patch-70.json) to compare answer coverage, false matches and abstentions. The fourteenth uses [missing-answer tests](../results/V5-Patch-71.json) to measure recovery and errors at the same score cutoff. The fifteenth uses [whole-sign and grammar tests](../results/V5-Patch-72.json). The sixteenth uses [vocabulary omissions](../results/V5-Patch-73.json). The seventeenth uses [rubbing and family measurements](../results/V5-Patch-74.json). The eighteenth uses [enclosure and recognition measurements](../results/V5-Patch-75.json). Notebook 19 uses [the V6 measurements](../results/V6.json). Keep the results folder beside the notebooks folder.

## Earlier case notes

- [Recurring signs across bones](../analysis/cross-bone-V3-Patch-4.ipynb)
- [Separating animal terms from offering terms](../analysis/offerings-V3-Patch-5.ipynb)
