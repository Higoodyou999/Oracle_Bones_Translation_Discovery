# Research log

[Home](../README.md) · [Notebooks](../notebooks/README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Results](../results/README.md)

This log records work in progress, including tests that failed. Entries use China Standard Time (UTC+8), newest first. [Patch Notes](../CHANGELOG.md) covers changes adopted by the project.

## 3 January 2027

- [V7.12 · Recognition across written forms](form-transfer.md) · The reader found 6,340 correct first choices on 7,977 known positions. The same number of randomly withdrawn references left an average of 5,949 correct. Withdrawing the matching subtype left 4,607. We tested two models and retained the previous ranking. Five positions survived the local checks across five different groups. The connection on H30765 remains sensitive to small shifts. Longer wording weakens 擒 (*qín*, capture). [Notebook 78](../notebooks/78-form-transfer.ipynb) · [Counts](../results/form-transfer.json)

- [V7.11 · A word without its closest example](source-removal.md) · Keeping the earlier 381 scores fixed and adding 86 options recovered a net 124 known positions on the same 22,476 cases. A full refit gained only 62. The expanded reader still lost two of 529 rare answers.
- [Known errors](../notebooks/77-source-removal.ipynb) · With the primary heading hidden, the group check accepted 夕 (*xī*, evening) in place of 月 (*yuè*, month or moon). Removing all directly co-listed alternatives closed that route. At individual positions, 753 false passes remain. Of 12 unresolved groups with enough sources and settings, none passed every check.
- [Comparison across plates](../results/source-removal.svg) · Three matched sites remain in the illustrated prayer test after source and wording checks. An expanded crop leaves one top-five match. On H4493 the proposed libation depends on H30941. The reader now distinguishes the two positions on H32673 and separates catalogue clues from candidate words.

## 2 January 2027

- [V7.10 · Removing the nearest sources](shared-vote.md) · 禱 (*dǎo*) falls from seven top-five appearances to one on nine objects. H32673 stays open. Hiding the correct heading left seven wrong answers in the top five across all nine examples of their codes. Three also passed the initial image and grammar checks. Filtering outside ink recovered a net 158 first choices on 4,892 flagged positions.

- [V7.9 · Context and the influence of one object](context-holdout.md) · A grammar refit with 647 groups withheld recovered 916 of 1,008 eligible positions in longer lines. On a separate test of 287 rare labels, counts alone beat the full model by six. First places for 禱 (*dǎo*) dropped from four to one when the wider list was restored. [Notebook 75](../notebooks/75-context-holdout.ipynb) reproduces the paired changes.
- [V7.8 · Two marks on H32673](mark-windows.md) · Adding 1,097 references gave 134 gains and 59 losses on 7,955 answerable positions. Context recovered six known square endings and lost one. The two views agree on one of nine upper marks. All nine readings remain open. [Notebook 74](../notebooks/74-mark-windows.ipynb) tracks the comparisons.
- [V7.8 · When the right word is missing](open-options.md) · A model trained to leave positions open kept 169 correct answers and withheld 260 on the 429-position test. It made six errors on 2,297 positions outside the list, including one on 370 unfamiliar examples. [Notebook 73](../notebooks/73-open-options.ipynb) traces the paired changes by object. The local archive now links seven additional collections to their sources. **New words** · 燎 (*liáo*) led four of six scored H32673 comparisons, but none surpassed the no-match option. No translation changed.

## 1 January 2027

- [V7.8 · Eight similar signs](paired-evidence.md) · Correct first matches rose from 57 to 72 of 179 eligible forms and from 30 to 35 of 87 on additional objects. For H32673 the strongest comparison changed when we removed one source. A refit recovered more individual ritual terms and fewer complete mixed passages. We kept the role predictions out of the translations. **New words** — No confirmed translation. Earlier use of 木丁 and 杏 remains separate from a modern reading. [Notebook 72](../notebooks/72-paired-evidence.ipynb) records the tests.
- [V7.8 · A missing answer](missing-answer.md) · The new scorer recovered 347 positions and lost 153 among 5,269 known examples. Giving all 541 labels equal weight reverses that gain. In separate withdrawal tests, seven settings agreed on the wrong numeral. The image search recovered 71 of 72 same-group neighbours around H32673. The proposed 歲 (*suì*) still ranked 216th of 748 across the seven usable contexts. No new reading passed.

- [V7.8 · Rare words across bones](across-bones.md) · Among 92 rare labels tested with eight settings, 38 improved and 54 were unchanged. The balanced method recovered 75 of 181 trials. On separate objects it improved from 18 to 28 of 88 rare singletons. No rare eight-setting trial was available on those objects. The H34622 parallel adds an image but repeats the wording on H32742. No new translation was approved.

## 31 December 2026

- [V7.8 · Stroke checks and source dependence](shape-controls.md) · The visual comparison improved from 5,104 to 5,882 correct on 9,156 examples from sign families withheld during fitting. Only 71 passed the strict rule. When a reference heading was deliberately suppressed, two known 夕 (*xī*) still passed as 月 (*yuè*). The reader preserves the H32673 gap and shows all nine forms, the grammar comparisons and every image check.

- [V7.8 · Passage search and source removal](neighbours.md) · Training on nearby shapes helped locate another line. Additional images added 10 net matches across 2,366 known targets. On the separate test of 801 known positions, 24 of 77 remaining agreements were wrong even after removing the first source. The six comparisons share evidence. The 100 stable matches on catalogue gaps require individual checks.
- [V7.7 · Shared sources](shared-sources.md) · Across six seeds, training for the exact cut improved drawing-to-rubbing matching but lost matches for the same spelling on other bones. A second experiment traced a net loss of 16 correct choices to missing coverage in the added index. The new rule gained 26 on the difficult set and missed the adoption threshold by heading. The [source audit](source-audit.md) accounts for all 13 source groups. No unassigned sign was translated automatically.
- [V7.6 · Seven locations](folios.md) · The model gained 261 exact rubbing matches overall and lost 189 matches on different objects. Masked context improved the learned shape comparison by 110 of 1,409 supported positions. Removing the right spelling still led to 25 false proposals in 1,494 held trials. Seven of eight comparisons for the lower enclosure chose the same bronze image. No new translation passed.

- [V7.5 · A verb before the king](print-order.md) · The printed parallel for H6734 and H1464 can clarify a negative inquiry. It adds no independent witness. On 706 held pages the new rule removed 44 crossings overall and lost 14 correct links. Its advantage over a geometry-only model remains uncertain.

- [V7.4 · The lower mark on H32673](lower-marks.md) · The two candidate actions can both precede Father Ding. The drawing and the wider grammatical comparison favor different explanations. H32742 also differs from the pooled result.
- [Notebook 66](../notebooks/66-lower-marks.ipynb) · Reconstruct the paired image gains, the held-range grammar test and the separate limits of Old Chinese sound evidence.

- [V7.3 · Wine measures and cattle terms](roles.md) · The text and two bronze-trained models agree on 卣 (*yǒu*, wine vessel) in a published passage. An earlier edition resolves the opening of HD157.2. The proposed identification on H4493 remains open.
- [Notebook 65](../notebooks/65-roles.ipynb) · Reproduce the comparison of one to eight groups, 35 stable errors after deleting the answer, and two image tests that differ on the value of bronze training.

## 30 December 2026

- [V7.2 · Reading the same sign across bones](checks.md) · Distinct uses improve the spelling comparison. Requiring a second passage fails its test. H35530 writes two different signs for rites to Dà Jiǎ and Xiǎo Jiǎ. H22698 stays in earlier proposals.
- [Notebook 64](../notebooks/64-checks.ipynb) · Rebuild the held-out tests and compare a regular calendar opening, a participant and an irregular date.
- [V7.1 · One sign or two](marks.md) · Three of nine ritual examples passed the image comparison. None had enough grammatical support to insert a second sign. H35757 joins earlier published parallels.
- [Notebook 63](../notebooks/63-marks.ipynb) · On the same 701 unfamiliar joins, including the rubbing lost 89 correct answers and recovered 26. The study separates full signs, known joins and unverified parts.
- [V7 · The language of offerings](bronze.md) · The images suggested 饗 (*xiǎng*, present a feast). None of nine dated records with the spelling puts a number immediately after it. On H8032 one uncertain neighbor flips the leading verb between 宜 (*yí*) and 尞 (*liáo*). H14552 has both verbs with ten cattle.
- [Paired error analysis](../notebooks/62-bronze.ipynb) · A broader list recovered 170 answers and lost 21. Of those recoveries, 161 came from newly available options. A diagnostic on roles reached 47.29% average recall. No sound match had the independent component evidence required for a new translation.

- [Recognition with missing answers](rejection.md) · Separating abstention from accuracy reduced the number of cases worth inspecting. The image match on H10307 has publication history and the grammar test missed both known hunting examples.

- [Roles in commands and fishing](command-roles.md) · The 69-example model scored 59 of 74. The rule scored 61. We kept H10471 out of the ordinary-word list after checking an earlier personal-name reading. Neither of the two wider word searches cleared the threshold.

- [Parallel passages](parallel-passages.md) · With grammar the model found 214 of 220 available matches. Of 11 pairs retained on study plates, ten repeat a catalogue identifier and H16779 likely fills a missing entry for 旬 (*xún*). No new translation passed.

- [Animal clauses](animal-context.md) · The selected model recovered 18 of 54 verbs. A separate model with grammatical roles got 26 but missed all four cases of 射. The only direct image match for H15918 has a different word order.

- [Comparing written forms](written-forms.md) · Alternate forms cost 61 correct answers on 323 queries. Drawing plus grammar got 89 of 115 additional cases right, one more than drawing alone. H31969 already has a reading. H5253 and H5280 lost strict support without 王.

- [A visible marker](visible-marker.md) · The model recovered 15 additional contexts. Most of the repeat-test gain came from 于. The H313 family changed answers with its neighbors. No reading advanced.

- [Eight sources](eight-sources.md) · Grouped joined fragments before retesting. The combined approach got 27 of 51 fresh sets right and grammar alone 23. Grammar led when each word counted equally. A repeated royal expression drove most of the support for 祭 on H22698.

- [Picture index](picture-index.md) · Matched 31 printed figures to rubbings listed one entry later. The visual review distinguishes the form on HD267 line 10 from the one on lines 4–6. An experiment on person references and dates improved from 139 to 157 of 182 with peers, while the simpler first-word comparison gave 158. Preserved all source readings.

- [Dates and actions](dates-and-actions.md) · Corrected a context mask that hid passage boundaries on 14 of 315 evaluation positions. The selected system caught 152 of 172 day branches and 14 of 39 time modifiers after cue removal. Grouping 440 possible image overlaps reduced the number of separate groups by 375. Five of eleven proposed gap readings have prior parallels. No discovery was added.

- [Unfamiliar spellings](unfamiliar-spellings.md) · Across 937 linked groups, 165 known spellings met the eight-record rule. The model put 30 of 97 in the right category and rejected 55 of 68 outside the list. The 19 movement, campaign and ritual spellings all failed. Earlier impressions helped check three sign positions. H33127 demonstrated a one-figure discrepancy in the printed index. No translation was promoted.

### Independent comparisons

The multi-passage test gained 161 correct answers and lost 23 out of 1,079 separate source groups. The stricter rule accepted 130 cases. Sixteen had the correct group but the wrong answer. One more group mixed different signs.

**New words** · Only H313 reached eight sources among 1,536 open positions. Seven shared the same following word. The proposed 佑 (*yòu*) also repeated a visible neighbor on two objects. No new translation passed. A related mark on H34623 already has an indexed interpretation as 燎 (*liáo*).

[Source checks](independent-comparisons.md) · [Notebook 51](../notebooks/51-independent-comparisons.ipynb)

### A short note and a failed ritual comparison

The disputed mark after 二 on H14049 resembles 告 (*gào*) in separate notes on other objects. Among 125 main-text controls, the two-view check picked all 11 examples of 告 and two other signs. An earlier transcription already separates 二告. We retain the finding as a boundary correction.

On H32673 and H32742 an earlier context match to 告 fell away with different examples and a shorter list of choices. Even a repeated winner with support in both views and two wording checks failed on 8 of 737 controls without a correct option. The current evidence cannot identify a new translation.

[Study](clause-and-form.md) · [Notebook 50](../notebooks/50-clause-and-form.ipynb) · [Data](../results/V6-clause-and-form.json)

### A name mistaken for a verb

H22438 lost its apparent match to 乘 (*chéng*). The test hid only 望 (*wàng*) at prediction time, preserving all eight training examples. The change to 百 (*bǎi*) shows how heavily the result relied on its neighbor. The boxed sign remains open.

The source audit added five links. One of them connected an earlier development source to a training source. After the exclusions, the expanded training set recovered 348 of 1,259 positions against 318 in the smaller set. Explicit grammar cues brought the count to 351, with worse results on the wider set of 6,210 positions. A separate comparison recovered 36 of 48 withheld spellings from lists of twelve.

[Analysis](grammar-cues.md) · [Notebook 49](../notebooks/49-grammar-cues.ipynb) · [Data](../results/V6-grammar-cues.json)

### Two different marks on H32645

The unresolved mark and indexed 歲 (*suì*) score 0.151 together. The minimum among 167 repeated reference pairs was 0.239. This weakens a visual match. A shared ritual sense remains open. The grammar model improved overall and lost five correct answers on the rare subset, so it stays experimental.

H2627 and H2626 share three signs after an optional position in an instruction. Their endings differ. On H1860 two changes occur together. We kept both comparisons for study without assigning a modern translation.

[Analysis](grammar-check.md) · [Notebook 48](../notebooks/48-grammar-check.ipynb) · [Data](../results/V6-grammar-check.json)


## 29 December 2026

### Four confident guesses that depended on familiar wording

Reconstructing the words around a gap raised correct first choices from 288 to 327 on 1,259 known tests. When correct answers were suppressed, false alerts rose from eight to 17. A model that ranks more real words first can still mislead the search for an unknown one.

All four initial alerts among 169 eligible positions held up after equally sized random removals. All four lost first place when the selected phrases were removed. On H22438 this also removed all seven training examples of 乘 (*chéng*), so its drop in rank cannot separate the two explanations. We kept the four cases for inspection and left their readings open.

[Study](restoring-neighbors.md) · [Notebook 47](../notebooks/47-restoring-neighbors.ipynb) · [Results](../results/V6-restoring-neighbors.json)

### The shorter form on H32673

Seven of eight image searches favored 暮 (*mù*, dusk). The bone breaks under the sign in the closest reference for H32673. On a more complete example the catalogue includes a further mark below the box. The surface on H32673 continues beyond the box without a matching mark.

On the final 753 control objects the learned review rule flagged 98 correct matches. Hiding the right answers still produced six false matches. Across all three panels the gain came from familiar signs. We kept the three ordinary-word proposals open and added the wider views to the reader.

[Study](image-rivals.md) · [Notebook 46](../notebooks/46-image-rivals.ipynb) · [Results](../results/V6-image-rivals.json)

### Removing a close parallel

We traced three proposals back to the individual reference sources that most closely matched their wording. Removing H33016 took 告 (*gào*, announce) on H32673 from first to eleventh overall. Without H10398, 逐 (*zhú*, pursue) on H15918 fell from first to 61st in grammar. Without H30388, 若 (*ruò*, be favorable) on H6734 fell from first to 276th in grammar.

The stricter test accepted 153 of 918 known examples and got 148 right. With the correct option removed it accepted 18 false alternatives. Eight out of 168 open positions survived the same screening rule using averaged scores across the panels. They represent six provisional codes. None establishes a new translation.

[Study](combined-evidence.md) · [Notebook 45](../notebooks/45-combined-evidence.ipynb) · [Results](../results/V6-combined-evidence.json)

### The direction of the short strokes

A search over 6,567 held-out positions found 478 of the 631 known rare signs on the first try. The strict rule made only four calls. Three returned 左 (*zuǒ*) for 佑 (*yòu*). With the same batches and seeds, training without reflection and preserving orientation at evaluation reduced that confusion. On a further 29,356 labelled positions it still accepted 51 wrong matches. The model can help locate comparable images, but an automatic identity assignment would be unreliable.

A separate grammar study recovered 384 of 918 unseen contexts from the exact spelling inventory. When the right word was withheld, the model recovered the activity group for just three of 42 hunting examples. We recorded the earlier proposal on H10321, the weak result on H35986 and the ambiguous animal on H32513. The archive has no newly verified reading from these tests.

[Study](rare-signs.md) · [Notebook 44](../notebooks/44-rare-signs.ipynb) · [Results](../results/V6-rare-signs.json)

### A repeated neighbor can explain a split

We used six encoders to check whether the divided sign on H17238 behaves differently before an animal term. The model grouped seven of eight examples by the next word. Hiding neighbors and line boundaries left four of eight. A control using 十 (*shí*, ten) placed the cattle split first in 3,148 of 3,150 overlapping selections from just 16 sources. Six selections kept at least seven individual matches in both conditions.

The earlier review set aside 30 potential participants and 49 positions with possible ritual readings. The same comparison shape led on 40 of 40 sources in a two-way test, then stayed stable on only five after expanding the field and removing references one by one. In a separate benchmark, 36 of 61 stable shape choices matched the reference. Shape alone remains insufficient.

The four new context holds bring the working list to 192 positions across 178 plates. H17238 already figures in a published proposal. The other comparisons remain open. No new word passed.

[Study](neighbor-control.md) · [Notebook 43](../notebooks/43-neighbor-control.ipynb) · [Results](../results/V6-neighbor-control.json)

### V6 · Pairing repeated endings with dated openings

Two readings of H30732 place 歲 (*suì*) under different dates. The five directional models favored the archived pairing on all 1,280 small shifts of the boxes. Those shifts represent a single inscription. Only two reserved comparisons had the closest matching structure. We preserved the disagreement in the reader.

A separate context model matched the broad role of 71 out of 125 held-out spellings, including only three of 13 names. The stricter action and object check retained six calls. Five matched the reference role. That left 53 of the 58 reference actions and objects unrecovered.

[Study](two-dates.md) · [Notebook 42](../notebooks/42-two-dates.ipynb) · [Results](../results/V6-two-dates.json)

### V6 · Checking the exact position on the sheet

The H31981 copy with the strongest surrounding match left the disputed sign outside the printed fragment. The other copy preserved it. Across 333 research positions we found 33 plausible placements and retained 17 for visual review. Reprints supplied no new witnesses. Checking previous interpretations also caught a mismatch on H13359. The dictionary already covered 大驟風 (*dà zhòu fēng*, a violent gust) while the research pool still included the middle sign.

[Study](earlier-prints.md) · [Notebook 41](../notebooks/41-earlier-prints.ipynb) · [Results](../results/V6-earlier-prints.json)

### V6 · Withholding the right word

The text model changed its substitute on 187 of 432 controls when the correct spelling was removed from training instead of being hidden only at scoring. Agreement with the images rejected many guesses. In the second panel it still admitted 射 (*shè*) in place of 彘 (*zhì*) on H15942 when the model could no longer choose 彘. Four out of 68 rare positions passed correctly with the answer available.

[Study](missing-answers.md) · [Notebook 40](../notebooks/40-missing-answers.ipynb) · [Results](../results/V6-missing-answers.json)

### V6 · Testing the inside of a sign

Matching a shared outline produced 12 alerts for 宜 (*yí*) in 349 positions. After retraining, three remained. The upper part disagreed on H17238. The other two examples may be personal designations. The reserve now contains 347 positions across 294 linked source groups. The [comparison](when-outlines-match.md) separates the effect of retraining from simply adjusting the cutoff.

### V6 · Changing the evidence behind a proposed reading

The text models used 于 (*yú*) three times on HD39 when other passages were available. The two image views suggested sheep in two places. The source audit found earlier animal readings, including the ewe interpretation on HD267. We preserved the original predictions and moved 50 positions into source review. Of the 353 still eligible for screening, no repeated form passed the wider check.

[Independent examples](independent-examples.md) · [Notebook 38](../notebooks/38-independent-examples.ipynb) · [Counts and ranks](../results/V6-independent-examples.json)

### V6 · Testing what a proposed sign explains

H1464 illustrates why eight text scores cannot substitute for independent visual witnesses. All favored 害 (*hài*, harm). Neither image model put that answer first. The new comparison also separates the weather use on H13132, 放晴 (*fàngqíng*, for the sky to clear), from an earlier transcription on H35361. Those plates no longer contribute evidence to each other. [Study](words-around.md) · [Notebook 37](../notebooks/37-words-around.ipynb) · [Measurements](../results/V6-words-around.json)

### V6 · Separating shared wording from shared meaning

The wording around 旬 (*xún*, ten days) on H16852 also surrounds 畫 (*huà*) on H32772. The text model repeated 旬, but its low image ranks prevented acceptance. Across 12,087 known positions the combined model corrected 1,044 image choices and lost 138. The unresolved signs on H13132, H14049 and H32057 deserve review for different reasons. None passed. [Study](same-words.md) · [Notebook 36](../notebooks/36-same-words.ipynb) · [Measurements](../results/V6-same-words.json)

### V6 · Comparing the same shape across different sentence positions

H1439 matched a visual neighbor group above the cutoff in 26 of 31 reference draws. Eleven of the 14 comparison marks precede 貞 (*zhēn*) in catalogue order, whereas H1439 follows it. A text model recovered only two of seven known signs between 貞 and 禱 (*dǎo*, pray). The surviving phrase is readable. Its missing word remains open. [Study](prayer-check.md) · [Notebook 35](../notebooks/35-prayer-check.ipynb) · [Measurements](../results/V6-prayer-check.json)

### V6 · Keeping component evidence on the same bone

H30031 passed the graphic parts test and H30029 passed the layout test. Neither passed both. Two known single signs still split incorrectly, including 步 (*bù*) on H32941. In a separate dictionary transfer experiment, the 216,386 donor comparisons showed a stronger image effect under equal spelling weights than under equal position weights. No new translation was accepted. [Study](rain-check.md) · [Notebook 34](../notebooks/34-rain-check.ipynb) · [Measurements](../results/V6-rain-check.json)

### V6 · Testing a sound clue on unfamiliar bones

Across 1,032 held-out source groups, context gained 146 choices and lost 39 against frequency. The extra loss for competing spellings failed to outperform the simpler networks. Eight apparent changes from 刀 (*dāo*) to 召 (*zhào*) failed image checks. The same contrast had one correct control in four. An earlier source already suggests 麂 (*jǐ*) for the hunt on H10307. [Study](sound-clues.md) · [Notebook 33](../notebooks/33-sound-clues.ipynb) · [Measurements](../results/V6-sound-clues.json)

### V6 · Testing a sign before splitting it

The detector retained 39 correct pairs from 57 accepted across 342 known expressions. All seven surviving successes in the unfamiliar subset came from two expressions. H30940 has a possible visual split without enough neighboring text. H32673 supplies text without a reliable split. [Study](written-units.md) · [Notebook 32](../notebooks/32-written-units.ipynb) · [Measurements](../results/V6-written-units.json)

### V6 · Offering lists and early printings

Two numerical patterns on H32090 and H32099 survive an arithmetic check. Alternative proposals and different recipient groups still fit the wording. H32087 fails the same check. Additional parallels corrected 33 known positions and lost 38. The separate printings of H32107 also caution against transferring context across a join.

[Study](offering-lists.md) · [Notebook 31](../notebooks/31-offering-lists.ipynb) · [Measurements](../results/V6-offering-lists.json)

### V6 · Testing source selection and correcting evidence counts

On 90 held-out labels, using all available images recovered 80 first choices by the combined method. Averaging each source's best match recovered 82. Only five of ten labels with entirely different writing subtypes were recovered by the combined method. We tested every one- to four-source subset so that the choice of a convenient example could not determine the reported average.

The new pairing check removed only one of 1,014 positions that passed the earlier screens. Restoring those earlier exclusions to the group comparisons mattered more. H32742, H4493 and H3140 now lack enough usable text for a group rank. The one group with eight or more varied long contexts has a prior transcription as 升 (*shēng*). The specific ritual action remains open.

[Study notes](source-coverage.md) · [Notebook 30](../notebooks/30-source-coverage.ipynb) · [Earlier transcription](reading-review.md)

## 28 December 2026

### V6 · Agreement across reference sources

The image models and the sentence model chose the same group 3,645 times on 11,480 known positions. Twenty-two of those agreements were wrong. With both views, a score cutoff and a second reference, 474 passed. 貞 alone accounted for 240. The strict rule missed all 363 rare positions, even though 340 had at least two available source groups.

**New words** — H32241 matched the same group before 伐 (*fá*) as H32099 and H32090. The alternative setting before 歲 (*suì*) on H32421 placed that group second. The overlap in sources limits the evidence. No new Chinese equivalent was established.

[Study notes](source-agreement.md) · [Notebook 29](../notebooks/29-source-agreement.ipynb)

### V6 · Comparing written forms and checking the crop

A search on 1,906 usable positions without a local mapping found ten matches for review. Six led to the same example in a probable name slot. H32318 led to a question about the boundary of a sign. The original box looks like 羊 (*yáng*, sheep). When the neighboring mark is included the two images disagree. Both crop errors proved risky on known signs, so we kept the original annotation.

On the known test the sentence improved first choices from 233/531 to 247/531. On a separate matched subset, changing the true reference to the same catalogue subtype improved 153/329 to 214/329. Only two of four accepted sparse matches agreed with the raw transcription.

**New words** — The action comparison suggests 伐 (*fá*) for 𠬝 on seven of 15 sources. Verbs alone cannot rule out a word for a person. H32742 and H4493 remain unresolved. Five earlier repeated alternatives were recorded catalogue spellings, so the new report corrects the interpretation of those results.

[Study notes](form-and-context.md) · [Notebook 28](../notebooks/28-form-and-context.ipynb)

### V6 · Testing a repeated match against a missing answer

We compared 1,222 known positions with three outside lists, then added 939 archive examples. The combined model kept 31 matches with the archive included. Of these, 28 matched the scoring key. Removing the answer produced six false calls on 1,166 positions where the correct key had been available.

On a separate set of source groups, 月 (*yuè*, month) attracted 夕 (*xī*, evening) on 13 of 16 groups after removing 月. The two views agreed in each case. A strong score cutoff rejected that substitution but also rejected many legitimate matches. We will test agreement across different sentence patterns and check whether alternative spellings are already known.

**New words** — H32742 and H4493 remain unresolved. The reader labels the earlier interpretation of 雈 (*huán*) as 舊 (*jiù*, old) on H30681 separately from the analogy on H30693.

[Read the study](missing-labels.md) · [Review the calculations](../notebooks/27-missing-labels.ipynb)

### V6 · How accurately the model separates two signs

When a rubbing shows two shapes close together, the archive can record them as one entry or two. Recognizing two neighboring labels gave a much better result than reading a two-character entry. The automatic cropping test used 1,950 pairs. Supplying their marked boxes recovered 128 missed readings and lost 37 that were right before.

**New words** — An apparent 羊牛 (*yáng niú*) sequence on H36003 has an earlier published interpretation. The comparison around H35903 suggests two visible components on four positions in three source groups. Its meaning remains unresolved.

[Read the study](joined-signs.md) · [Run the numerical checks](../notebooks/26-joined-signs.ipynb)

### V6 · Rare signs on incomplete lines

The expanded inventory covers 841 spellings. Rare recovery on the original held-out comparison rose from 270 of 363 with 496 labels to 292 of 363. After correcting a masking difference on H35459 and H35536, no unresolved position passed the strict screen. The apparent five-sign gain in Huayuanzhuang East came from one set connected through shared images.

The next check hid known signs on lines containing real gaps. The cross-bone model recovered 270 of 371 rare examples, up from 269. Across all 8,171 positions it made 157 wrong rare calls, up from 145. A model trained with extra weight for rare answers recovered 283 of 371 but made 200 wrong rare calls. No replacement qualified.

The H4493 and H8032 drawings found one another first. A possible gap reverses the grammatical preference between 宜 (*yí*) and 燎 (*liáo*). All 26 known 宜 and all 57 known 尞 used as visual controls matched their own references more closely than H4493 did. A name remains possible. The two ordinary-word priorities are H32742 and H3140. Neither has a confirmed modern translation.

[Study](rare-readings.md) · [Notebook 25](../notebooks/25-rare-readings.ipynb) · [Measurements](../results/V6-rare-readings.json)

## 27 December 2026

### V6 · Components, uncertain training labels and meanings

The sign 祀 (*sì*) on H35368 belongs to a year count. A different ambiguous occurrence of 祀 on H29714 supplied the only target for this spelling in the final grammar fit. Withholding it and hiding the corresponding clues changed 26 dictionary predictions, including three gains and two losses. Two campaign readings lost under the wider screen come from a single source group.

Screening the fitting images improved recognition for some pairs and hurt single labels. On 20,462 shared evaluation examples the net difference was 21 fewer complete labels against a matched random exclusion. Of 343 unassigned positions with sufficient context, 57 kept a consistent role. No combination of catalogue code and role had more than three source groups. The new reader explanations distinguish established meanings from open translations.

[Study notes](meaning-checks.md) · [Notebook 24](../notebooks/24-meaning-checks.ipynb) · [Measurements](../results/V6-meaning-checks.json)

### V6 · Repeated agreement and source selection

We found that eight agreeing sources could rely heavily on a single reference. We compared each of 176 known groups with two separately sourced sets of examples, removed the right answer and repeated the comparison with the same references divided 256 different ways. The original grouping let no wrong answer through the full-group comparison. Altering that grouping exposed recurring errors in 199 runs. Stronger conditions caught those errors but retained very few known examples.

The reader now distinguishes two uses of 御 (*yù*) on H177, where the opening uses 午 (*wǔ*) as a date. Training without suspect dates and names had mixed results. On H9055, the visual resemblance to 行 (*xíng*) remains insufficient evidence for the verb 前往 (*qiánwǎng*, to go). No modern translation was established for a previously untranslated sign.

[Study notes](repeated-references.md) · [Notebook 23](../notebooks/23-repeated-references.ipynb) · [Aggregate checks](../results/V6-repeated-references.json)

### V6 · Reading a sign and translating its use

We checked the earlier eight-family comparison against the label inventories. The language models had seen all 24 labels in the difficult panel on other bones. The original 22 correct first choices stand as a recovery test. A separate fixed-model test recovered only four of 975 rare signs when the entire catalogue position was hidden.

We then removed reference images that shared a catalogue subtype with a query. The answer remained available in another form for 36 of 74 words. On those 36 the drawing model lost 18 correct first choices and gained none. We kept earlier rankings for comparison and labelled template text in the reader. No proposed translation was promoted. [Analysis](reading-audit.md) · [Notebook 22](../notebooks/22-reading-audit.ipynb)

### V6 · Eight examples and the risk of grouping by sight

We compared the pictures and the neighboring signs on eight different bone families per word. The two vision models trained on 24,657 pairs and the two sentence models on 27,299 masked positions. Earlier tests on later Chinese texts gained nine first choices over images alone on a 187-word panel. The advantage over a simple frequency adjustment was only two words. The new experiment allows the sentence models to learn a word on other Shang inscriptions.

On the hardest 24-word comparison, adding the actual sentence evidence recovered seven more first choices. Shuffling those sentence scores among the words reduced the mean to roughly 14 of 24. Removing the correct answer produced no accepted replacements among 136 covered words. Without supplied group membership, 46 of 88 high-scoring sets mixed recorded labels. We did not merge their codes.

One of eleven recurrent groups passed the first review. The model recovered 畢 (*Bì*) in a name, already printed for H33114. Several of the thirteen long examples share a command formula. We also compared day names with similar ritual forms, recovered a missing label by repetition on H32216 and recorded forty additional passage reviews. [Study](eight-bones.md) · [Notebook 21](../notebooks/21-eight-bones.ipynb)

### V6 · Reviewing the origin of a reading

We traced an earlier reference to H32090 by the order of the ritual terms and quantities. The editor printed 升 (*shēng*). The date differs by one stem. We preserved that disagreement and retired the forked sign from the discovery queue.

Adding spatial information recovered 35 of 48 complete five-position paths in a held-out comparison. The strict filter still accepted a false location when the correct sign was removed. In a separate trial, two GPU models correctly identified just one of 21 combined 五十 (*wǔshí*) spellings in single boxes. Both failures restrict what we can infer from H3140. [Source details and limits](reading-review.md) · [Notebook 20](../notebooks/20-testing-a-reading.ipynb)

## 26 December 2026

### V6 · Character discovery

The final V5 work on offering totals and compounded signs led to a stricter test. Two rubbing models learned which short strokes occur beside a central mark. They recognized 11 of 59 two-sided controls. On H32090 the positions with apparent extra strokes in the drawings differed from those in the rubbings. Checking wider views exposed other marks and damage.

A separate search ranked 分 (*fēn*) first on average across periods. The answer changed when a period or source series was omitted. We also tested how often known signs produced misleading agreement. The finding justified keeping the reading open. [Study](V6.md) · [Notebook](../notebooks/19-distinguishing-strokes.ipynb)

Future entries group related work by research result. Experimental runs retain local identifiers for reproduction.

## 25 December 2026

### 23:06 · A sign, a pair and the limit of a shape match

**H32742.** A small lower enclosure recurs on nine plates. Two other records, H30937 and H30981, split the marks into separate positions. In the [comparison](V5-Patch-75.md) we considered both ways of dividing the inscription. Seven cases meet the longer-passage rule. The strongest image match, 暮 (*mù*, dusk), ranked 343rd on the surrounding words.

**Measurements.** A model that receives only the supplied rubbing crop located 1,257 of 2,110 lower enclosures on known signs. The intensity check located 618. The strict cutoff gave 418 correct proposals out of 519, below our precision target. On the original paired crops, adding grammar gained 149 correct readings and lost 40 across 603 source families. A separate later-script comparison recovered 25 of 41 held-out words.

**Release.** The reader adds the images and a comparison of 1,293 passages. [Notebook 18](../notebooks/18-lower-enclosures.ipynb) reconstructs the tests from [aggregate data](../results/V5-Patch-75.json), including a family bootstrap interval of 1.24 to 2.14 percentage points for the overall gain on known signs. The investigation left the modern character open.

### 21:12 · A detached stroke on H32508 and H32113

**The two images agree on a detail.** H32508 and H32113 both show a small separate stroke beside a forked figure. The sequence 佑 □ 歲 于 (*yòu … suì yú*) appears 13 times on eight source families. Six families meet the long-passage requirement. Two also pass the location and component checks. The masked sentence model returned an adjacent word on 12 of the 13 examples.

**A test of the tempting reading.** Both examples came closest to 八 (*bā*, eight) on a restricted reference list. When the correct character was absent, 八 came first in 3,041 of 7,586 known cases. The other candidates also lack sufficient support. We kept the gap. [The study](V5-Patch-74.md) connects these results to the older work on the offering formula.

**Rubbings.** The initial reader scored 13,257, the wider reader 13,627 and the final reader 13,635 on the same 26,111 positions. On unfamiliar shapes the final model fell from 33 correct to 26. The guided crop recovered six of the nine previous livestock mistakes and three passed the stricter location checks. Automatic recognition missed all nine.

**Release.** The local reader shows 67 separate parts, 703 ranked recognition tests and the 64 regressions. [Notebook 17](../notebooks/17-rubbing-components.ipynb) rebuilds the comparisons from [aggregate measurements](../results/V5-Patch-74.json). The retest covered 1,714 unassigned positions. No new character met the eight-family rule.

### 19:00 · Reading direction, repeated signs and a missing side mark

**The most useful error came from the images.** Eight 牡 (*mǔ*, male livestock) and one 牝 (*pìn*, female livestock) in the HD controls were confidently matched to 牛 (*niú*, cattle). In all nine cases the automatic box concentrated on the central shape and excluded at least part of a lateral mark. On HD181 the same failure recurred three times. Repetition can multiply the same cropping mistake. The original images and labels remain intact.

**Reading order.** On 127 held HD rubbings there were 5,069 scorable adjacent links. With reference boxes, layout alone recovered 3,438. Adding grammar while joining signs reduced this to 3,298. Using grammar to orient chains after assembly instead recovered 3,593, with 247 gains and 92 losses against layout. Starting from whole rubbings this step improved 1,731 to 1,794, with 143 gains and 80 losses. Only 25 of 406 complete known passages of three signs or more had every internal link correct with automatic boxes. A separate H-series comparison fell from 83 to 81 correct links among 112 proposals. The local reader now separates passage order from wording.

**Predicting a hidden word.** Across the same 4,463 known positions in longer passages we withheld the target image and identity from the language prediction. Correct first choices fell from 788 with recorded neighbors to 628 with recognized neighbors, 437 when the order was also inferred, and 253 from whole rubbings. In the last case 1,616 positions were unavailable. Excluding the correct answer still produced 392 suggestions with the cleanest context.

**Eight sources per group.** We fitted two image matchers on 10,201 paired positions from 4,582 source families. On longer held chains the selected matcher recovered at least one entirely consistent group for 26 of 36 eligible forms, compared with 28 for the earlier method. On the broader control the development threshold selected 15 groups, only 11 of which were uniform. In 4,470 candidate positions on 364 additional source families, grouping by image before consulting text produced 259 non-overlapping groups. Of 23 that passed the image cutoff, 18 also met the context rule. All 18 pointed to familiar words or names, including nine groups for 貞 (*zhēn*) and three for 其 (*qí*).

**Searching from one example.** Letting a single paired example start a search increased the number of unassigned reference forms from 151 to 578. On known forms excluded from both visual training lists, just 6 of 18 selected matches had the correct exact form. On the additional long scans, 194 positions had an unassigned form as their nearest choice. None cleared the locked cutoff. This is an internal follow-up on reused test material. No new word entered the rankings.

### 17:04 · A missing reading for 黃 and a check on whole rubbings

**What changed in the reader.** After recording the local prediction, we checked the individual occurrences against editions. Of 37 positions, 22 on 16 source families support 黃 (*huáng*). Six already had an explicit note, so 16 notes are new to this archive. Six occurrences before 尹 (*yǐn*) on five families belong to a name. Six color uses come from just two bones. The clearest ordinary phrase is 黃璧 (*huáng bì*), a yellowish jade disc on HD180. For ten other occurrences we record the graph alone. Fifteen remain open. This recovers existing readings. It supplies no new decipherment. See [Cai Zhemao, example 3 on H7865](https://www.huamulan.tw/data/content/978-986-518-673-9_c.pdf#page=6) and [Adam C. Schwartz, HYZ 180.3 and 223.1–5, note 338](https://www.academia.edu/43303720/The_Oracle_Bone_Inscriptions_from_Huayuanzhuang_East_Translated_with_an_Introduction_and_Commentary).

**Counting independent evidence.** The image audit covered 19,900 files. It found 976 exact pairs and 324 more strong links between views. Shared material counts once. Of the 637 long scans, 580 groups remain eligible after accounting for repeat views, local overlap and uncertain matches. A separate set of 391 scans without boxes includes 118 copies of local plates and 273 additional scans for inspection.

**Locating signs.** On 127 held-out HD rubbings, the first detector located 3,295 of 7,189 known signs at 50% box overlap and returned 433 unmatched boxes. Only 263 of 1,673 low-contrast signs were located. For the 6,508 signs in the recognizer’s vocabulary, the first choice was correct 4,225 times with supplied boxes and 2,315 times from the whole rubbing. The more selective detector setting reached 92.7% precision against a 98% requirement.

**Checking the paired images.** On HD237, six neighbors corroborate a shift of 23 pixels left and four down for 且 (*qiě*). The stricter reader rule still accepted 15 of 7,189 deliberately similar wrong drawings. The local reader offers an optional alignment on 2,298 positions, preserving the original frame. A broader diagnostic setting corrected 195 known readings and lost 71, raising 4,225 to 4,349 on the same positions. The test used paired drawings, which the additional 273 scans lack.

**Comparing detectors fairly.** On a broader setting for human inspection, we selected both cutoffs on the same development objective. A new model trained with aligned drawing supervision, combined with one previous detector, raised matched signs from 4,327 to 4,628 and reduced unmatched boxes from 1,056 to 958. The unchanged recognizer recovered 440 readings and lost 253. Exact first choices rose from 2,989 to 3,176 of 6,508. Paired resampling of the 108 held source families gave a 95% interval of +2.16 to +3.54 percentage points for that difference. These are repeated tests on the same held plates. Removing the correct answer still triggered 261 false suggestions in 4,152 trials. None of the 4,467 proposed regions on the additional scans enter the word rankings as verified evidence.

### 16:04 · A candidate for 黃 and a test of the missing-label problem

**A figure before 尹 (*yǐn*).** The local single-sign vocabulary lacks 黃 (*huáng*). Seven combined boxes carry the label 黄尹. Two share source families with reference or training material. Searching the remaining five for a match to the first member put one unlabelled figure first overall, by only 0.00003 over 艱 (*jiān*) on the averaged image score. It won on two individual boxes and lost the lead in two of five leave-one-out checks. The figure precedes 尹 on five other source families. 伊 (*yī*) has a stronger association with 尹 on context alone. We are checking a possible missing name element. This evidence cannot establish a color meaning.

**Known boxes.** In 187 test boxes with the first character present in the comparison set, the best unrestricted region recovered 76. Locating the second character first recovered 119. Counting separately written pairs on other bones raised that to 132 in a follow-up analysis. Among 121 boxes with no exact first label available, the image rule still offered 22 substitutions. Eighteen paired 祖 (*zǔ*) with 且 (*qiě*). Similar written forms and different transcription conventions can produce a confident mismatch.

**Unseen spellings.** We withheld whole graphic variants from the image and context models. In 124 six-source tests where another spelling of the answer remained, one example recovered 68 answers, three recovered 96 and six recovered 101. Images alone recovered 83. The experimental shortlist got 30 of 34 right and made seven false offers when the answer was deliberately removed. The calibration requirement failed. No suggestions were promoted.

**Longer rubbings.** The second collection yielded 637 larger scans with 13,101 marked regions before checking for near duplicates. Only 13 of 54 test groups of eight all shared the same indexed form. Two different catalogue numbers, HB4558 and W389, appear to show the same surface. These groups locate images to inspect. They do not count as eight independent confirmations.

### 15:04 · The mark below H30270 and a disputed label on H33363

**H30270.** Five of the eight passages had enough local context and an uninterrupted order. Together they ranked 奏 (*zòu*, perform or present) first by grammar and eleventh by shape. No passage on its own ranked 奏 first. Dropping H30271 moved it to nineteenth. H30270 itself has gaps in the recorded order. Its three occurrences of 風 (*fēng*, wind) help distinguish the weather clause from 雨 (*yǔ*, rain) on H30271. They give no independent votes for the missing word.

**H33363.** An edge crosses the part of the figure that might distinguish it from 偁 (*chēng*). Two catalogues group this example differently. We kept the local label and marked it for review. The original image model had seen the disputed record. We trained four fresh models without any of the six related source groups, then supplied four reference images. The remaining known example on H15929 ranked fourth. The models also incorrectly chose 偁 for 官 (*guān*) on HD248.

* On 251 held-out groups of known signs, one context recovered 48 answers at rank one. Six different contexts recovered 117. Only 36 of 40 suggestions above the cutoff were correct, well short of the goal of recovering a quarter of all groups reliably.
* On 614 two-character boxes with an available second label, a model trained to choose an image region recovered 342 second labels. The strongest unweighted region recovered 257, the whole image 118 and a fixed lower crop 75. The trained method recovered 22 of 46 combinations absent from its training pairs. The strict acceptance rule declined every box.

We recorded the local predictions before comparing the catalogues and [Liu Zhao’s discussion at Fudan University](https://www.fdgwz.org.cn/Web/Show/599). The proposed connection with a structure used during royal travel predates this project. The two indexes together point to 28 catalogue records to check. This count includes the original eight and does not establish 28 independent examples. No new reading entered the rankings.

### 14:04 · A missing label on H33069 and a stricter test for H35903

**H33069, position 52.** The drawing and rubbing each ranked 步 (*bù*, walk or set out) first among 449 labels. The result survived removing each of the six reference groups in turn. We recorded the prediction before checking two archived transcriptions. Both place 步 after 貞 (*zhēn*), although they number the passage differently. This recovers a known word for the local reader. Both catalogues describe one bone. The other 53 positions still need their reading order checked.

* In a follow-up search specific to 步, the initial comparison recovered 17 of 36 labelled examples. It returned no incorrect 步 among 30,345 other labelled positions. Ten positives from eight groups survived all six omissions. We chose this particular word after the search, so these counts are exploratory.
* In the broader test, the model saw six examples of each word. Among 5,802 held-out positions with answers outside the image encoders’ training vocabulary, the model accepted 776 and got 711 right. That is **91.6% correct among accepted answers and 12.3% of all possible recoveries**. It also guessed 15 times on 864 positions with no available answer. Coverage fell short of the 25% target.
* Three new GPU models tested how several examples of the same written form help locate a match on other bones. With four references, the correct form appeared in the first five results on 161 of 171 trials, up from 130 with one reference. With six, the model made 118 correct selections in 137 accepted results. It still made 14 false selections in 125 trials where we removed the right form.

**H35903.** The drawing favored 畢 (*bì*), while the rubbing favored 牛 (*niú*). Both views show a gap at the same height. None of 87 known 畢 pairs met that test. Only H35903 and two positions on H33012 retained the gap in the comparison set. Two source groups are too few to assign an exact word. The proposed sense of presenting an offering remains provisional.

The local reader now shows the comparisons and five source sheets. Matching fragment outlines and neighboring signs corrected the drawing references for H26007, H26010 and H26015. No new decipherment entered the rankings.

### 00:20 · The uncertain stroke on H35903

Three printed views of the same sign showed no connection at any of 54 settings. The drawing showed one at 52 settings. In a controlled GPU test on known signs, marking a covered area helped preserve correct readings in both views across 25 placements. The count rose from 110 to 119 of 182. Results on intact signs did not improve. On H35903, the two views still pointed to different upper components.

## 24 December 2026

### 23:55 · The upper strokes on H35903 change with orientation

The strongest conclusion concerns **where the word belongs**. We found five passages with a known 出 (*chū*) and a related royal formula. In all five, 出 immediately precedes 貞 (*zhēn*). The gap on H35903 follows the named ancestor. That position contained 85 labelled examples from 64 source groups. None read 出. The observation weakens a literal reading of the upper strokes as the whole word.

* In the first image test, two known 出 looked like 隹 (*zhuī*) after a half turn. Two known 隹 made the reverse switch. Six new GPU models compared the two orientations directly. On H35903 the drawing favored inverted 隹 and the rubbing favored 出. A separate check found a connected stroke in the drawing and a gap in the rubbing. Only five of 21 held-out 出 had a clear gap in both media.
* Seven positions on six sources resembled a turned 隹 above an upright 示 (*shì*). Four source groups remained after setting aside damage and earlier warnings. H35903 itself failed the lower-part check. A search of 2,038 other labelled positions and 133 unlabelled positions produced no additional pair. A repeated arrangement alone cannot identify a word.
* Preserving stroke direction helped a separate test of when to decline both supplied words. Correct recoveries rose from 14 to 151 of 778, with two wrong choices and ten false acceptances on 778 companion trials where neither word fit. The model declined all but one of 21 known examples of 祭 (*jì*) or 薦 (*jiàn*). Neither reading qualifies on H35903.

Two early scans of H14844 place the surviving stroke near a break. We kept this proposed parallel outside the count. The local reader now shows the disagreements beside the originals, with 40 shape examples and a sentence comparison. No new reading entered the rankings.

### 22:55 · Two near-identical texts allow different ritual terms

The search for H35903 produced a useful check on our method. Of 19,642 distinct passages with one position hidden and at least six positions in all, 233 patterns occurred in multiple source groups. In 73, different known characters fit the hidden position. Twelve patterns paired a known reading with an unlabelled or disputed sign.

* H35612 and H35615 agree in nine of ten positions, including the date. The known word is 祭 (*jì*, perform a rite). H35872 and H35867 also agree in nine of ten. Here the known word is 薦 (*jiàn*, present an offering). The two gaps belong to the same catalogue family, distinct from H35903. Neither pair supplies another occurrence of the target.
* On a choice between these two words, the drawing and rubbing both preferred the correct word for 17 of 21 known examples across development and test. They also agreed on a wrong word for 492 of 778 test signs that meant neither. A stricter score threshold rejected every known example of the two words. The preference for 薦 on H35903 therefore carries no identification credit.
* Training with more examples of other words improved their recovery from 8 to 76 of 98 in a fixed test. Recovery fell from 22 to 16 of 30 ritual terms and from 25 to 10 of 28 animal terms. A separate test of which word came first improved from 93 to 107 of 128 pairs. Always using the more common order got 114 right.

The local reader now compares the royal passages against examples naming animals. H35903 remains unresolved. A [1978 journal scan](https://toaj.stpi.niar.org.tw/journals/4b1141f97ce46933017ce469b63f009c/issues/4b1141f991fa0f28019207c5e65a0182/articles/4b1141f991fa0f28019207c6577f0188) groups the example from 1.20.1 with one from 4.34.5 on preview page 16. We will check the original rubbing before counting a second witness. The machine-readable text misrepresents the printed graph.

### 21:55 · H35903 and the cost of relying on a familiar phrase

The first choice changed from 薦 (*jiàn*, present an offering) to 祭 (*jì*, conduct a rite) when training excluded the H35905 group, which includes H35906. Across 24 runs, each of eight training conditions used the same three random seeds. The mean score for 薦 fell from 0.395 to 0.114 in this comparison. The mean for 祭 rose from 0.238 to 0.347. These are model scores. They cannot establish what the graph meant.

* Three new image models learned from 17,489 paired drawings and rubbings across 5,777 linked groups. The final test held out 250 known identities. The strict rule recovered 15 of 319 known repeats on a single plate, no pairs among 815 same-form comparisons across plates, and one of 593 cross-form comparisons. It is too insensitive to settle graph identity. The short-line sign on H32545 ranked first against H35903 in the drawing comparison and 71st in the rubbing comparison.
* The known references in 64 groups with the royal phrase and 22 groups with the proposed second phrase shared no answer at the target positions. Dropping the requirement for 其 (*qí*) let 祭 and 翌 (*yì*) recur in both positions in the training and final test groups. Neither repeated in both positions in validation. The only final-test 祭 before 于 (*yú*) is cut by the edge of H23132. Both royal examples of 翌 are linked and followed by 日 (*rì*).
* A separate comparison of the sign catalogued as U+2BA40 recovered 57 of 76 examples across five held-out folds with one false match among 35,183 alternatives. Requiring four models to agree in both media on the separate test recovered six of thirteen. H35459 merits a catalogue check. H35903 did not match.
* [Academia Sinica’s source table](https://xiaoxue.iis.sinica.edu.tw/obm/) identifies the early prints for H35903 and H35657. The [additional scan](https://commons.wikimedia.org/wiki/File:Yin_xu_shu_qi_(IA_yinxushuqi01luoz).pdf) shows a small tilted outline beside the upper figure on H35657. Its status is unresolved. [Fudan’s register](https://www.fdgwz.org.cn/ZhuLuLab/Home) connects H32546 to two museum fragments, Guobo 033 and 111. They count as one source at most.

The local viewer adds 16 comparisons, including the broken edges. No sign was relabelled, no new independent confirmation was added and the ranking is unchanged.

### 20:55 · H35903 and the lower strokes

The lower part of the sign resembles 示 (*shì*), possibly an altar or ancestral tablet. Whether that shape is a component, a separate word or a visual coincidence remains open. Assuming a single missing sign, a new grammar model ranked 薦 (*jiàn*, present an offering) first for H35903 and 祭 (*jì*, conduct a rite) first for H35802. The same model wrongly chose 薦 on H35536. We have started a controlled retraining test to measure how much two closely related lines influence this ranking.

* In an image test learned from standalone signs, ten of 15 provisional lower sections matched 示 in both views through five crop placements. In the previously selected main set, four of seven usable positions matched across three source groups. The method recovered only ten of 24 known instances of the component inside 宗 (*zōng*). Our minimum was twelve.
* H35903 extends over about twice the ordinary sign height. The paired spacing model correctly distinguished a single character from two separate signs in 1,435 of 1,663 tests. In a group with similar height and spacing it got 44 of 59 right. Predicting a pair every time would have got 48. A separate three-way model recovered just 20 of 42 cases with two readings in one space.
* With one or two signs hidden behind a common blank, the grammar test found a missing 示 in 18 of 22 held-out groups and also predicted it wrongly in 518 of 1,385 comparison groups. In the closest ancestor formula it missed all ten two-sign spans across three groups. Nine ended in 日 (*rì*), one in 夕 (*xī*).
* The reader now includes earlier prints, a corrected drawing locator for H35358, and examples where the predictions fail. A separate comparison of 取 (*qǔ*, take) shows the ancestor and disputed sign together before or after the verb. That observation leaves their precise relationship unresolved.

The archive retains the original single box. No modern reading has been promoted. Multiple editions of the same specimen add no independent confirmations.

### 19:55 · H35903 and the position after an ancestor

The evidence favors an act connected with an offering. The particular word is open. Direct inspection of 34 positions across 25 plate labels produced useful comparisons, including a possible proposal and outcome on H32360 and a tiger with two different recipients on H27339. Several entries repeat a plate or depend on a restoration. None counts as an independent confirmation of a modern character.

* Across 68 linked source families with 賓 (*bīn*), an ancestor and a readable following sign, 17 different references fill that position. None belongs to the 16 animal names in our test. Requiring 王 (*wáng*, king) immediately before 賓 still leaves 15 references in 60 families.
* We ran 24 GPU fits with separate words and source families withheld. Both approaches favored the ritual group on H35903 and H35802. Neither cleared the reliability check for that group. The selected model identified 198 of 727 held-out ritual examples. Only 13 of 64 families with material terms behaved like animal examples.
* On H10316, the known 獲 (*huò*, catch) ranked first in both views among 170 options. For the damaged mark after 鹿 (*lù*, deer), only one of three upper cuts favored that same rotated sign in both views against four local alternatives. None cleared the threshold for a repeat.
* Matching earlier and later Chinese contexts identified just one of 25 withheld words in first place. Direct overlap found two. We left this method out of the rankings.

The local reader now includes the source comparisons and lets readers test how the crop affects H10316. No new word has entered the confirmed list.

### 18:55 · H35903 and the direction of the upper figure

The current lead is a ritual action. In the new context test, 祭 (*jì*, conduct a rite) and 薦 (*jiàn*, present an offering) came close together on H35903. H32545 and H30677 share a possible construction with different signs in the repeated position. Across other held-out plates only 3 of 12 eligible short lines repeated the reference in the longer construction. All three repeated 佑 (*yòu*). Randomly reassigning the short-line words gave at least three matches in about 18% of trials.

* In the same 41 two-sign boxes without numerals, identifying both positions in order rose from 2 to 12. There were 11 gains and one loss across 20 source families. Eight gains involved 小 (*xiǎo*). The new model also succeeded 12 times without turning any image.
* In a separate search among 3,256 bronze headings the correct label came first in 75 of 433 held-out trials. An apparent match to 畢 (*bì*) on H35903 fell from fourth to 253rd after removing it and competing labels from training. The retrained model also missed all eight known 畢 controls in the top 20.
* All nine selected upper figures matched three bird-like reference shapes better upside down. Other labels shared that preference. Seven met a closer two-part comparison with both views combined, but only two passed on the drawing and rubbing separately. The criteria were set after inspecting those nine examples.
* Six classifiers recognized 84 of 109 known examples of 隹, 獲 and 雀. None of the three passed the full reliability checks. We have no new word to add to the rankings.

[Liu Zhao’s 2013 study](https://www.fdgwz.org.cn/Web/Show/2094) already discusses a living offering in connection with H32545. This is a published interpretation to test. The models did not establish it. The local study now shows both source views, alternate orientations and the results of hiding contextual clues.

### 17:55 · H35903 and a test using the ancestor’s day

A branching sign appears after the name of Ancestor Jia on H35903. Three context models suggested 祭 (*jì*, perform a rite). The closest visual label was 寧 (*níng*, pacify). They disagree, and neither identifies the word. [An earlier study, pp. 10–11](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=10) already compares H35903 with H35802. The [UK encoding proposal](https://www.babelstone.co.uk/CJK/IRGN2107R2.pdf#page=14) documents a related printed form. Its code supplies no pronunciation here.

* Preserving compound references in the context model recovered 114 more of 3,846 affected known positions across 296 held-out families. There were 207 gains and 93 losses. Adding the calendar feature lost seven of the net gains on this subset.
* With one image pair as the query, 376 of 552 searches returned the same recorded form from another family first. These are six correlated queries per held-out form. Only 17 of 36 searches on the six rarer forms succeeded at rank one.
* The first masked comparison found no clear whole-sign match in 173 checks. A further date-first search returned two drawings worth comparing and another with supplied context. A separate test retrieved the right two-character combination first in 37 of 40 cases when scoring both parts. Naming both parts from standalone signs succeeded on just 2 of 41 eligible pairs without numerals.
* The date test reproduced a [published contrast between the evening and the main day](https://www.dpm.org.cn/Uploads/pdf/1516/T00049_00.pdf) for a different ritual sign. Among 19 comparison records, ten had a day marker on the named stem and two an evening marker one stem earlier. Three markers were supplied and four absent. These are editorial comparisons, with no new word promoted.

### 16:55 · H5651 and the limits of shape matching

The folded sign on either side of 不 (*bù*) belongs to an existing scholarly debate. [Shen Pei, note 68](https://www.fdgwz.org.cn/Web/Show/212) discusses this inscription and a possible record of failure. [Schwartz, note 63](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=103) discusses judgments of trust in another collection. [Lee, 2024](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003143365) considers fulfillment of the prediction. The two marks on H5651 count as one source. We have no new decipherment.

* We recorded the local model output before comparing it with the literature in this experiment. Both image channels favored 御 (*yù*). The grammar models disagreed. 孚 (*fú*) was outside the 549-word vocabulary. None of seven source families satisfied the combined rule for the leading word.
* On 92 known variants held out during training, the wider model placed the correct character first in 62 cases. Four passed the stricter checks. One of those four confused 夕 (*xī*) with 月 (*yuè*). Rubbing-only retrieval found a matching form first in 75 of 92 trials, including only two of six rare forms.
* In the drawings, a separate stroke ended a median of 28% down the box across seven study families and 76% across 42 comparison families. Four comparison drawings also had short strokes. Replacing the related training examples weakened the visual lead without changing the top choice.
* We searched 51,656 positions in a second image index with frozen weights. The first two additional hits were portions of larger signs. We checked the two faces of H5611 and both positions on H4530 separately. Extra views and surrounding text help test a hypothesis, but do not add independent votes.

The local Reader now links a comparison of H5651 and related forms. The translation ranks and New words list are unchanged.

### 10:34 · Training on alternate written forms

We selected 671 additional rubbing and drawing pairs from bones with at least two substantial passages. We split 32 written forms into two sets of 16 and trained 36 models. For each form, one set of models saw examples from other bones and the other set had no examples of that form. The two sets also differed in which other forms they saw. The control results describe this split.

* With examples, 30 of 32 forms ranked first, up from 24. Across 2,691 positions, correct first choices rose from 1,657 to 2,362 and confident errors fell from 113 to 69. 日 (*rì*) overtook 丁 (*dīng*). One form of 子 (*zǐ*) still ranked below 巳 (*sì*).
* On the 28 forms unseen by both sets, averaging the models recovered 20 first choices against the preceding model’s 19. On the long-passage test with the correct word withheld, confident errors fell from 162 to 126 across 7,918 positions. When the word remained available in four related trials per position, the average kept 16,875 of 18,065 earlier high-confidence correct choices. This missed the 95% requirement.
* A separate experiment combined neighborhood counts and image similarity. With the same number of decisions across five related trials per position, it reduced long-passage errors from 432 to 386. At the fixed threshold, errors on withheld answers rose from 162 to 165.

All known panels ran before the open cases. None of the 31 recurring forms cleared the evidence checks. The Reader keeps the earlier predictions. The order trial recovered a stable link on H52 but lost two correct links overall on the 312 historical sheets. It remains under review.

We retained 175 additional full-page images from 續編 and 97 from the six 鐵雲藏龜 volumes including the supplement. These are additional views. H16795 appears as two pieces in the early collection. Repeated signs around 不 (*bù*) on H5651 support a possible contrast between an action and its negation. The exact word remains open.

### 09:40 · [V5.11.5 · Learning without the right word](V5-Patch-73.md)

We trained 18 paired models on complete and reduced vocabularies. On 7,918 long-passage positions, hiding the answer after training produced 104 high errors. Omitting it throughout training produced 162. The difference included 98 newly introduced mistakes and 40 reversals. No replacement passed.

The Reader links 20 examples of 宜 (*yí*) confused with 且 (*qiě*) to the exact signs. It adds nine dictionary entries, a three-date comparison and 89 source records. Seventy-one additional image files contributed no extra votes. No unresolved form reached eight families with the required agreement.

[Notebook 16](../notebooks/16-missing-words.ipynb) · [Results](../results/V5-Patch-73.json)

### 08:46 · [V5.11.4 · Whole signs and missing words](V5-Patch-72.md)

Adding two-way stroke coverage raised first-place recovery from 289 to 294 of 362 positions on 57 reserved families. Confident mistakes rose from five to seven and from 100 to 113 in the additional long-passage test. We kept the earlier model.

Five of 17 families favored an offering context. All five shared one formula. Two of seven high offering scores agreed with known references in the long test. The separate reading-order trial recovered 18 links without losing any, but added a split. The previous single-view model did better on a separate set of numbered lines.

The Reader places translations above research notes, keeps the plate visible on wide screens and lets readers search 44 historical and museum comparisons. Thirty-two new files added no independent votes. No word was confirmed.

[Notebook 15](../notebooks/15-whole-signs.ipynb) · [Results](../results/V5-Patch-72.json)

### 08:00 · [V5.11.3 · Recovering known words and leaving unknowns open](V5-Patch-71.md)

The new model placed 45 of 60 unfamiliar forms first, up from 41. When 月 (*yuè*, month) was unavailable, the images and grammar agreed on 夕 (*xī*, evening) in 29 of 63 families. The wider rule rejected that reading. On 8,399 additional long-passage positions the model made 100 high-scoring errors. The Reader links those occurrences back to the original images.

Of 22 unassigned forms on eight or more families, only three kept that coverage on long inscriptions. None passed. The separate external search covered 789 families. Its strongest motion example overlapped an existing character assignment. The new order trial added 14 links on known passages and left automatic order unchanged.

[Notebook 14](../notebooks/14-missing-answers.ipynb) · [Measurements](../results/V5-Patch-71.json)

### 07:09 · [V5.11.2 · Testing a wider vocabulary](V5-Patch-70.md)

Three new pairs of image and grammar models learned 360 possible answers. The 141 additions came from longer passages in 737 training families. When we withheld 60 written forms, the new model put 41 first. On the 67 forms that previously had no correct answer, it recovered 52. Only four of those spellings were unfamiliar. The main ranking stays on the earlier model.

For the arrow-shaped sign, 射 (*shè*, shoot) ranked second. 矢 (*shǐ*, arrow) ranked 32nd. None of eight families supported either strongly in both grammar and shape. The forecast still suggests harm by grammar alone. No new reading qualified.

The longer-line rescan added 1,178 distinct sequences. After checking neighboring signs, we located 67 unassigned positions. Four apparent matches near the king belonged to a different written form. Seven of 121 known positions on the eight new comparison plates were usable, all correct. The small sample limits conclusions.

The passage-end test recovered 32 known links, including two beside unassigned signs. A drawing-only control recovered the same number. We retained the original automatic order and exposed the proposals in the Reader. The local photo index adds five comparisons and separates similar text on different objects.

[Run the calculations](../notebooks/13-wider-vocabulary.ipynb) · [Published counts](../results/V5-Patch-70.json)

### 06:22 · [V5.11.1 · Weighing the evidence for each sign](V5-Patch-69.md)

Six image and text networks learned 219 possible answers. Three further models learned how much to trust each channel from 4,439 examples of different target words. The learned scores recovered 弜 (*jiàng*) and 祝 (*zhù*) and lost 艱 (*jiān*). First choices rose from 43 to 44 of 60 withheld forms. Among the ten ordinary words, the score fell from ten to nine.

Restoring 牡 (*mǔ*) to the answer list reduced mistaken 牛 (*niú*) calls from 13 to 2 in 15 families under fixed weights. A second test produced a serious failure. Removing 王 (*wáng*) let 于 (*yú*) pass a comparative screen on 31 families. Only one family supported it strongly in both grammar and shape. The stricter method also missed every correct answer on the unfamiliar-form test. No open sign was promoted.

The historical order audit reproduced all 17,150 passage scores. Drawing-guided boxes recovered 47 links on a separate panel of 885 rubbings. Nineteen of 49 proposed boxes missed their targets. They remain review material. The new Reader shows sign crops, traceable prior interpretations and image-by-image support. A further 100 museum photographs support inspection only.

### 05:34 · [V5.10.9 · Context clues and missing answers](V5-Patch-68.md)

The matched context study gave 15 additional first choices in 227 tests. Removing 于 (*yú*) and 歲 (*suì*) reversed the gain. A false call of 牛 (*niú*, cattle) for 牡 (*mǔ*, male animal) reached the two-thirds threshold on 15 families when the target word was missing from the answer list. The cases on HD223 provide a useful next test because the same surrounding text occurs with both labels.

The historical parallel on H7304 was present in the original text fit. We repeated the experiment without that family, another example of the same subtype and a damaged comparison. The restricted trial used 19,411 training targets. None of the open forms passed. [Notebook 11](../notebooks/11-context-controls.ipynb) reproduces the paired counts and a family-level sensitivity check. The new museum views stay outside training and the word rankings.

### 04:38 · [V5.10.8 · Repeated signs and independent sources](V5-Patch-67.md)

The H35703 sign sits below 亡 (*wú*). The visible judgment starts in another column. In 23 related sequences a separate 王 (*wáng*) introduces the judgment. Repeated wording links all ten numbered plates behind those sequences. We kept the forecast reading open and added a comparison of grouping rules.

The local review also found 21 differences between archive labels and a published reading of the speaker before 占曰 (*zhān yuē*). The Reader keeps both readings visible. [Notebook 10](../notebooks/10-source-dependence.ipynb) reproduces the counts. No training labels or rankings changed.

### 01:30 · [Photographic checks on two disputed comparisons](V5-Patch-66.md#checking-the-photographs)

The first views from Cambridge now connect 101 photographed fragments with 296 retained catalogue lines. Twenty-seven records carry a join or grouping warning. The Reader keeps the full line apart from the area visible on a single object.

We found a six-sign block on CUL149 that includes a candidate for the branching figure. The shape has long forked legs and a crossbar. The other occurrences in the combined entry are still unlocated. CUL66 also shows writing between two rules across an area missing from its comparison drawing. Neither observation establishes a new word or adds an independent vote.

### 01:04 · [V5.10.7 · A misleading neighbor](V5-Patch-66.md)

The 248-label comparison was biased toward 夢 (*mèng*, dream) after 王 (*wáng*, king). Removing the previous sign on both sides reduced false matches from 52 to two but missed all three true examples. A separate model trained on 213 labels recovered 42 of 60 withheld forms. Among the 43 forms with at least eight families, only one met the text support threshold. None met the joint threshold. [Notebook 09](../notebooks/09-neighbor-transfer.ipynb) reproduces the counts.

Cambridge first views and the six-volume historical scan set remain inspection material. No rankings, sign labels or passage orders changed as a result of these checks.

### 00:08 · [V5.10.6 · Two forms beside the king](V5-Patch-65.md)

[Notebook 08](../notebooks/08-variant-pairs.ipynb) separates finding related forms from naming them. In a follow-up on 657 additional families, ten proposed pairs shared a label. The two false pairs kept their lead when we removed individual families. Removing the six families behind the best three links together displaced both errors and one real match. Three more correct matches had too little evidence left for this test.

The original context experiment accidentally hid all three neighbors in 王◇叀吉 (*wáng ◇ huì jí*). We compared two new language runs with identical visual inputs. After restoring the neighbors, 夢 (*mèng*, dream) ranked first on wording and 96th by shape. Neither that reading nor 亦 (*yì*, also) had a single family supporting both cues in the top three. We left the forms separate and all 17,150 passage scores unchanged.

## 23 December 2026

### 23:16 · [V5.10.5 · Requiring each reading to travel across bones](V5-Patch-64.md)

The stricter test made 30 calls among 225 familiar forms. It recovered 29 and mistook 夕 (*xī*, evening) for 月 (*yuè*, moon or month). The mistake persisted when we omitted each of the nine target families in turn. [Notebook 07](../notebooks/07-independent-evidence.ipynb) follows that failure.

On 522 fixed examples, the correct first choices fell from 426 to 390 as the minimum number of comparison families rose from three to twenty. We kept the extra images for inspection. The four comparisons now display 52 positions, including one excluded fragment. No passage score changed.

### 22:10 · [V5.10.4 · Testing the word suggested by a familiar phrase](V5-Patch-63.md)

Matching three or more visible neighbors yielded 17 answers among 3,422 known positions. The sole error used the same frame and reference votes as two gaps on H32397. The [sixth notebook](../notebooks/06-testing-a-reading.ipynb) follows the check on those gaps.

Requiring every reference family to agree removed one error and 18 correct answers in five further family splits. None of the 13 recurring forms in long passages met the joint criteria. No passage score changed.

### 21:45 · [V5.10.3 · Testing the role of context](V5-Patch-62.md)

The image and context search gained 91 correct positions and lost 19 in the larger unfamiliar-form test. Three signs accounted for most of the gain. We repeated the test after excluding reference families with matching phrases, then hid 其 (*qí*) from both sides. That changed the leader on H471. A separate test of the central and outer strokes found a similar disagreement. We retained the blank in the transcription and all existing passage scores.

The [fifth notebook](../notebooks/05-comparing-characters.ipynb) gives the calculations. Each candidate comparison in the reader now shows three original image pairs from separate source families.

### 20:39 · [V5.10.2 · The enclosed sign](V5-Patch-61.md)

A repeated shape can have a familiar frame and an unusual center. On H471 and H15823 a known 牢 (*láo*) is available for direct comparison on the same object. A component test favored 酉 (*yǒu*) in the drawings of three families. Only the H15823 rubbing agreed. We kept the shortlist open and put the examples beside their candidate characters. The [method notebooks](../notebooks/README.md) preserve the counts, comparisons and limitations.

### [V5.10.1 · Ordinary words in long passages](V5-Patch-60.md)

We screened the longer material, trained on 2,050 passage units and compared short and long contexts on the same known signs. The longer model gained eight positions overall on 372 passages and lost one on the ordinary-word subset. A separate reference search gained 27 and lost nine among 202 positions. The four possible side notes lowered their passages’ scores by six points each.

### [V5.9.1 · Image correspondence](V5-Patch-59.md)

We tested whether a convincing drawing could conceal a wrong rubbing by substituting other occurrences, including examples of the same character. The revised word check made far fewer calls. Its high accuracy applies to the small group it accepted.

### 12:16 · [V5.8.8 · Two nets and a pig](V5-Patch-58.md)

**往〔網〕豕** (*wǎng [wǎng] shǐ*) may mean “go net pigs”. The action is now the best part of the proposal. The evidence for a particular word is weaker.

- With other hunting verbs and nearby passages removed, the language model recovered 逐 (*zhú*, pursue) on all three direct comparisons. It missed all three when the pig was hidden. In 50 different continuations of “go” it never chose pursue under the first test.
- The same woven shape appears on both sides of the pig. The printed label 䍡 (*lù*) has a close competitor, 罞 (*méng*, a deer net), that has no example in the drawing index. A later glossary uses distinct terms for deer nets and pig nets.
- The separate royal forecast is open. The focused image model recovered four pig forms and five of six 求 (*qiú*) signs in the challenge. It favored pig on the broken forecast. Direct stroke comparison still favored 求 on the drawing. Grammar put that word first on only one of the six parallels when the formula was withheld. Those six records form five source groups.
- The reader has a clickable join, two possible endings of the forecast, 60 passage readings and 26 new phrases. An older search result now opens its own edition. File and local server checks passed on 4,032 positions. The audit preserved all 17,150 passage ranks.

A new test is separating the bird after 吉 (*jí*) from the earlier sign describing the king’s action. No secure new word has been established.

### 11:40 · A pig between two nets

The strongest lead is a possible use of the net sign to mean “net” or “catch”. On the [proposed join of H10729, H10727 and H10730](https://doi.org/10.5281/zenodo.17749727), the four shapes read provisionally as 往〔網〕豕〔網〕 (*wǎng [wǎng] shǐ [wǎng]*). The first three may mean “go net pigs”. The last net could begin another clause. The pieces count as one object. The transcriptions in the two data releases disagree on the line.

- The first and second net shapes both retrieved 䍡 (*lù*) in all 12 crop settings. Removing the closest reference group weakens that identification. A [previous study of H10756–57](https://gredos.usal.es/bitstream/handle/10366/139771/DLE_XuJ_Sufijos.pdf?sequence=1#page=90) already discusses this character.
- The lower shape has a close parallel in the head of 麋 (*mí*). In a five-way test, all seven nearest sources suggested that animal on H10729. Two examples labelled 眉 (*méi*) produced the same unanimous result. A [discussion of the shared component](https://case.ntu.edu.tw/blog/?p=44189) helps explain why.
- The mark across the break matched 豕 (*shǐ*, pig) with all three comparison sets, including a run without H10227, H10234 or H10634 in training or retrieval. Across 224 labelled pig signs, the model found the right family 178 times and the exact label 91 times. All twelve crops depict one occurrence.
- The grammar model recovered 逐 (*zhú*, pursue) between 往 and 豕 on the three held-out bones. Given the shorter proposed join, it preferred 獲 (*huò*, capture). This supports an action at that point. It does not identify the disputed sign. An initial training split included one parallel and was rejected before evaluation.
- The catch formula needs further work. The model missed all nine masked 擒 (*qín*) endings when the formula was withheld. H10784 also has a possible negative. Translating it as an assured catch would hide a genuine conflict.

On the separate, damaged forecast the evidence splits. The local label 求 (*qiú*) has six parallels after 曰有 (*yuē yǒu*). A [study of H16846, example 29](https://tdr.lib.ntu.edu.tw/bitstream/123456789/3870/1/ntu-105-1.pdf#page=124) restores 咎 (*jiù*, trouble) there. On the six held-out parallels the new image model ranked 求 first on four rubbings, falling to three when the corner was covered. It preferred pig forms on H10730, where a tighter cut of the drawing can change the result. I am keeping both alternatives open. No new decipherment has been established.

### 10:44 · Hares, horned game and the name Yang Jia

[V5.8.7](V5-Patch-57.md) adds 41 passage readings and 19 phrases. Switch between killing ten hares and setting ten traps, or leave the verb and noun open. The expanded image test favors a different noun depending on the references included. H20732 has a firmer candidate, 兕 (*sì*), after capture.

The name comparison excludes animal and compact-name examples during fitting. It links H35886 with H35749 and supplies comparisons for five probable compact forms of 陽甲 (*Yáng Jiǎ*). The separate reading of another recipient on H35750 depends on a transcription.

The local and served pages passed tests covering 3,725 distinct positions, including navigation, images, filters and narrow screens. The export check preserved all 17,150 rankings and original labels. The next investigation returns to a disputed net-shaped graph with two different outlines.

### 10:36 · One archive code, two different animals

On H17391, a sign in a royal dream and the name 兔 (Tù) on H199 pick each other in two searches. H20732 carries the same archive code, yet the drawing, rubbing and capture formula point to 兕 (sì). The archive labels remain intact. [Zhang, note 26](https://journals.ncl.edu.tw/files/current_chinese_studies/01_043_003_01_05.pdf#page=11) and [Wang, section IV](https://www.fdgwz.org.cn/Web/Show/1095) offer different readings of the dream, killing ten hares or setting ten traps.

The new GPU comparison recovered 32,831 of 36,674 known positions, up from 31,809. The layout test assigned 1,970 of 2,075 numbers to the correct type of passage. It would detach twelve actual inline examples of 二 (èr), so the archive order stays in place. Six of seven disputed signs favored 㭉 (huá) against numbered references with all six target bones excluded. The word behind that shape remains open.

The local reader now has 41 new passage reviews and 19 dictionary entries. Interface and navigation checks are in progress.

### 09:40 · A missing eye and a possible animal after “kill”

[V5.8.6](V5-Patch-56.md) compares the rival dream readings and shows where the proposed characters fail.

Recentring the sign images improved agreement with known labels from 14,406 to 15,079 across 23,159 held-out positions. The change fixed 1,536 readings and lost 863. On H13422, an eye-shaped graph that touches the edge now ranks first as 目 (*mù*, eye). The printed transcription had already been consulted when designing that check.

The three copies on HD124 still leave the content of a dream open. One branch of 彗 (*huì*) resembles the crest in two drawings. None of the rubbing cuts put it first. The earlier HD241–HD467 recovery match holds for the two drawings in the local HD search and weakens in the full collection.

A wider comparison returned 54 reciprocal links from disputed positions to labelled examples. Among them H17391 and H199 agree on a shape labelled 兔 (*tù*, hare). The expanded model recovered two of six known hares, down from four. This candidate needs a dedicated check, including the possibility of a name.

### 08:49 · A word in a dream and a word about rain

[V5.8.5](V5-Patch-55.md) restores most of a locally blank line on H17382. The first guess in a broad image search was 妻 (*qī*, wife). Removing a likely copy of the target dropped it to second, and restricting the gallery to numbered sources outside the archive put it twelfth. Allowing other identified local plates brought 敏 (*mǐn*) on H532 to the front. The object of the dream is still open.

On H10145, a published reading of the same wife-shaped graph as 霋 (*qī*, rain clearing) fits a harvest question. Changing the following sign from 獲 (*huò*) to 隹 (*zhuī*, read *wéi*) switched the model’s choice from a person to weather. The grammar pass recovered 116 known signs and displaced 33. Keeping picture matches supported by numbered sources rescued another 12 and lost seven on a separate follow-up excluding H10145. The reader adds 50 passage drafts, a comparison of possible copies and 35 phrases.

### 07:57 · Two disputed signs in one passage

[V5.8.4](V5-Patch-54.md) compares the wide mark above 延 (*yán*) on H17391 with 壴 (*zhù*) beside 疒 (*nè*). The model identified both regions at seven cuts. Removing the closest four source groups pushed the right component to third at the main cut. A cautious gloss is 疾 (*jí*, illness). Liu Ying had proposed a compound here. The word and the middle strokes remain unresolved.

A separate sign occurs before dogs and in recovery questions. The image test found no clear division between these uses. Pairing charges supports 瘳 (*chōu*, recover) for the **ending** of H17237. Its subject is harder to identify. The new visual models scored 21,366 of 24,756 known signs. Checking the fit of neighboring words gave 158 first choices in 341 recurring known labels, up from 149 after frequency adjustment. The reader includes 43 drafts, 28 more phrases, a movable comparison of the components and a local date correction on H15216.

### 07:07 · A name across three graphic forms

[V5.8.3](V5-Patch-53.md) compares **戔甲** (*Jiān Jiǎ*) before **羌甲** (*Qiāng Jiǎ*) in five successive pairs of ritual entries. The five belong to two conservative source groups. The printed calendar supports reading the disputed name on H35589, H35656 and H35657. This recovers a known ancestor. The name on H35574 stays tentative.

Seven other signs exposed overlap between H35667 and H35636. Removing the training relative dropped 戔 from first to fourth on H35667. The new cross detector found 102 of 129 known 甲 endings, up from 62. The complete name was right in 95. Turning all images hurt accuracy. H35749 now has an optional rotation for the published ancestor comparison. The reader adds 41 passage drafts and 38 phrases.

### 06:14 · One sign before two animals

[V5.8.2](V5-Patch-52.md) links a repeated curve on H14358 with **求** (*qiú*). The focused image models suggested the character before comparison with the published plate. Both occurrences belong to one object. Other tests favour 亦 (*yì*) or 禱 (*dǎo*). The title may refer to a specific recipient or a group.

A stronger sentence on H30391 distinguishes **侑** (*yòu*, make an offering) before Di’s five ministers from **有** (*yǒu*, there will be) before heavy rain. The initial fragment remains open. H14348 now shows a local comparison of 夌 (*líng*) and 禱 (*dǎo*).

The GPU tests include 3,851 natural controls and 740 examples with the right label absent. Joint scoring improved the first result and increased confident errors in the second. Eight local cases add 43 drafts and 45 dictionary phrases. Earlier readings remain available. No new word has been confirmed.

### 05:21 · Three young animals on the coming Guǐhài day

[V5.8.1](V5-Patch-51.md) compares **豰** (*bó*, a young animal) with the label 南 (*nán*) in offerings. The grammar suggested a counted object on H32700. The index supplied the word 豰, which also fits H1742. The model put a pig term first in only 3 of 27 known cases. The species remains unresolved.

A second test followed a possible participant across 61 source families. Try **吳** (*Wú*) in the order to inspect the granary on H33237. The name comes from a published reading of another order. Three verbs remain possible for royal service.

The GPU tests with two choices improved from 2,199 to 2,348 correct in 2,608 trials when we added language to the images. Twelve confident lookalikes were wrong when we hid the correct label in 46 separate trials. The reader shows the alternative words, pinyin and translations for 51 draft passages, with 40 new phrases. File, server, phone, export, history and archive checks passed. The 17,150 source ranks are intact. No new decipherment is claimed.

### 04:30 · Three prayers and one disputed sign

[V5.7.9](V5-Patch-50.md) compares **升** read as **陞** (*shēng*, ascend) with **勺** read as **礿** (*yuè*, a rite). The model grouped three signs on HD142 that the archive marked 介, blank and 介. The extra sign on H32113 comes and goes before 歲. H32397 keeps it while the preparation changes. H22930 remains a disagreement about a possible date.

We retrained on the RTX 5070 Ti after finding eight probe families had supplied unrelated images. On 944 held-out known signs, the model scoring both images got 827 right. Adding context raised that to **863**, with 43 gains and seven losses. Twenty unlabelled images matched the indexed family, including thirteen earlier checks. The exact Chinese word is open.

The reader adds 42 drafts, 375 positions and 39 phrase entries. Desktop, phone, local server, export and history checks passed. All 17,150 ranks were preserved. No new decipherment is claimed.

### 03:40 · A word to test in a royal ceremony

[V5.7.8](V5-Patch-49.md) adds the tentative word 磔 (*zhé*) to the comparisons for H35436 and H35438. The first tests gave 不 with 又 or 力. The drawings then prompted a test of 乇 after the literature and a close line on H22622 suggested it. The result was strongest on the drawing of H35436. The index contradicts a claimed alternation on H22648. The action remains open.

The new models recognised 173 of 182 single signs and 358 of 464 familiar compound templates. An earlier, harder test that withheld whole template types gave 110 of 464. The grammar model changed its first word when we moved the gap. The reader now separates the proposed word, the sense of the sentence and an open position. We recovered the indexed name 武乙 (*Wǔ Yǐ*) on H35440 and the form 執 (*zhí*) on H35375.

Local and hosted tests checked 1,137 sign comparisons, 17 passage drafts and 32 new dictionary entries. The 17,150-row export has 581 fields. The next comparison concerns the simpler, disputed sign before 伐 (*fá*) in a second passage on H35436. We will test whether it can safely be translated by a specific Chinese verb.

### 02:50 · A proposed word for the sign after Zi Shang

Published [V5.7.7](V5-Patch-48.md). The component search isolated 求 (*qiú*) between long strokes on H2954 and H2955. The literature supplied rival readings, 瘳 (*chōu*, recover) and 咎 (*jiù*, suffer harm). Three other records connect the written form with illness. We recorded the model predictions before looking up those readings. Neither word is a new decipherment.

Of 18 closely matching pairs, one ran against the assumed direction of the question. The key outside comparison, H6016, has a competing transcription. The reader can now switch between both interpretations and the blank. The mobile view has a shorter sign selector. Tests checked 967 sign comparisons and the export of 17,150 passages across 563 fields. The next test separates the shape and ritual role of a sign on H35436 and H35438.

### 02:01 · A match on three shells

Published [V5.7.6](V5-Patch-47.md). All five grain-over-dish drawings matched the printed character 登 (*dēng*) after the proposed wording had been recorded. The complete phrase on HD416 asks about presenting millet from Ding. Two reference drawings accounted for all four visual first choices. The result restores a known word and shows where image comparisons can overstate the evidence.

Checked the 835 sign comparisons locally and over the temporary server. The export preserved the order of 17,150 passages and all earlier study fields. The next comparison is testing whether the graphs in H2954 and H2955 really resemble the last sign of 旬亡□ (*xún wú …*) when frequent forms have fewer chances to win.

### 01:15 · A name confirmed in an earlier edition

Published [V5.7.5](V5-Patch-46.md). The proposed 亥 (*Hài*) on H30447 matched the illustrated reading of 王亥 (*Wáng Hài*). The decorated sign on H32088 still lacks the first word. Its animal list probably includes four pigs. One test outside the neighbouring catalogue range recognized just 16 of 33 dogs and pigs, so both translations remain visible.

The local checks covered 725 linked positions and all 17,150 exported passages. The next comparison isolates six marks above a vessel that recurs on HD39, HD363 and HD416.

### 00:32 · Compare the Chinese readings on the same bone

Published [V5.7.4](V5-Patch-45.md). The H7344 reader now switches between 徵集 (*zhēng jí*, muster), 派遣 (*pài qiǎn*, dispatch) and 點選 (*diǎn xuǎn*, select). The drawing group containing 登 (*dēng*), the closest match in wording, placed 579th of 828. That gap is why the printed comparison and the proposed translation appear separately.

On real carvings the new model found the expected lower component on 21 of 30 examples. Its first choice was 目 (*mù*) on H7344, H5777 and H6313. A separate check recovered only one of seven possible actors before 其翦 (*qí jiǎn*). H7025 and H7026 stay open. On H6313 a reading-order error left the sign standing alone in both earlier automatic passes.

The reader adds 23 passage drafts and 34 dictionary entries. The local and served views passed all 614 position checks. The browser export matched 17,150 rows and 509 columns. All previous ranks and source labels were preserved.

### 00:07 · Three thousand people and a sign with an eye

The H7344 drawing put 眉 (*méi*, eyebrow) and 湄 (*méi*) first and second among 828 groups from different Heji numbers. The lower part ranked 目 (*mù*, eye) second. We recorded the image and grammar results before checking [Wáng Ēntián’s reading](https://www.fdgwz.org.cn/Web/Show/2551). He proposes 湄 for this family and interprets some military uses as 派 (*pài*, send). His examples include H5777. The reading of H7344 is our comparison. None of this establishes a pronunciation.

Five local parallels with 登 (*dēng*), 人 (*rén*) and a number suggest 徵集 (*zhēngjí*, muster). The number alone cannot settle it. After excluding broken examples and the same amount, one clear parallel remained. H6409 supplies a counterexample under a different transcription. The two hands filed as 収 are better compared with 𠬞 or 廾 (*gǒng*). See [Zhāng Yǔwèi, pp. 32–34](https://www.cl.ntu.edu.tw/uploads/root/%E8%87%BA%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%B8%E5%A0%B1/%E7%AC%AC%E5%85%AB%E5%8D%81%E5%85%AB%E6%9C%9F/01%E5%BC%B5%E5%AE%87%E8%A1%9B%E5%85%88%E7%94%9F.pdf#page=32).

For 1,135 groups of four masked passages from different families, the neural model recovered 777 labels. Direct matching recovered 821. A shared scoring rule trained on development examples raised that to 933, with 57 false acceptances when the right label was removed. It missed all four small test groups for 登 and 収. We are keeping the proposed translation separate from the carved word. One text training process exited abnormally after saving its six checkpoints. All 642 comparisons on fresh CPU and GPU runs agreed on the leading label.

## 22 December 2026

### 23:21 · Is the count two or three?

One code covered four drawings. We separated a possible 𣏮 from the three closer to 束 (*shù*). The new combined model identified 1,809 of 2,331 held signs, up from 1,729 with images alone. It also made more false matches when the right character was absent. None of the four gaps cleared the threshold. After a training process exited abnormally, all three checkpoints passed independent CPU and GPU checks.

We found that H30381 has a different count in the archive and a secondary index. The earlier rubbing model already favoured 三 (*sān*, three). New models got nine of eleven comparable pairs right and favoured three, but cropping could change the answer to 二 (*èr*, two). [V5.7.3](V5-Patch-44.md) compares the stroke divisions, the proposal to perform a rite for Sī Yú, and a published harvest reading on HD371. Verified the 507 local comparisons, the 15 new passage drafts, the dictionary total of 581 and the original 17,150 ranks.

### 22:29 · A proposed word for a jade gift

The images on HD198 and HD195 suggested 琡 (*chù*) before the literature check. [V5.7.2](V5-Patch-43.md) explains where this agrees with Chén Jiàn’s earlier proposal. On HD296 a later test connected the bird form to a different jade example on H32420. Both hand forms weaken if HD490 leaves the gallery. The text model missed 22 of 30 known jade positions and was too easily swayed by a number. We left the readings provisional.

Compare 厚 (*hòu*, thick) with 玗 (*yú*, a kind of stone) in a second gift list. Checked all 427 positions in the comparison view. The release adds 13 passage drafts and 25 dictionary phrases. The 17,150 original ranks are intact.

### 21:41 · The same sign faces both ways in two hunts

The two drawings found each other before the literature check. [V5.7.1](V5-Patch-42.md) compares 所 (*suǒ*, place) with 刊 (*kān*, cut). In another forecast the image search supports 鹿 (*lù*, deer). A competing published reconstruction supplies 擒 (*qín*, capture). The count of one is uncertain. None is a confirmed new word.

A new reading order test recovered 17 more complete passages from the rubbings but split more lines. We retained the reviewed boundaries. After the language-model process stopped abnormally, a fresh GPU run reproduced all 24,708 test rows. CPU and GPU agreed on the 124 leading query choices. Checked all 362 character positions, the browser export, links and the 17,150 archived rankings.

### 20:53 · A missing verb for recovery

The rubbing of HD241 led to a drawing on HD467 labelled 瘥 (*chài*). The reverse search was much weaker. Both passages are already read with 瘳 (*chōu*) in a published edition. [V5.6.9](V5-Patch-41.md) explains the graphic comparison, the two alternatives for Qiāng and a failed join to an archery question. The reader and archive export passed checks on all 17,150 passage ranks. No new decipherment is claimed.

A wider search has now compared 3,366 positions without a settled label. Among them, 236 pairs chose each other across object families ahead of any named match using both views. Those pairs include disputed labels and unassigned boxes. The next check is whether the shapes and phrases support the same Chinese characters.

### 20:05 · A missing character in two illness questions

[V5.6.8](V5-Patch-40.md) follows 𢓊 to 延 (*yán*, continue) on HD264. The prediction agrees with a published reading. One occurrence is restored in print. The model kept the two illness matches and withheld the travel question on H32727. It still made 125 false selections in 3,576 tests with the right option removed.

Combined recognition improved from 2,906 to 3,188 correct on 3,576 held-out signs. Rubbing predictions raised whole-line order from 1,378 to 1,466 of 1,737 supplied lines. Adding drawings gave 1,537. Nine ranked cases, 20 passage drafts and 21 dictionary additions passed the reader checks. [Measurements](../results/V5-Patch-40.json).

### 19:24 · The dark horse and a disputed verb

[Read the HD191 study](V5-Patch-39.md) · [Results](../results/V5-Patch-39.json)

The six horse questions belong to one shell. Four drawings yielded a separate foot, three a hand and side stroke as well. The named search put 震 and 䟴 first. Schwartz’s 躓 (*zhì*, stumble) is an existing proposal. Substituting the common horse term made the language model predict 死 (*sǐ*, die), a result sensitive to two other records. Both order tests separated the rows on H4077. The archive order is preserved. Local and served checks covered 224 comparison positions and the export matched all 17,150 passage rows.

### 18:38 · Rain after the last box

Published [V5.6.6](V5-Patch-38.md). The scan recovered 雨 (*yǔ*, rain) below 日 (*rì*, day) on HD180. A published reading confirms it. The hand above a stand on HD243 and HD142 suggests 祐 (*yòu*), with 侑 (*yòu*, present an offering) still under review. Three crossed figures stay open.

The local reader adds 27 passage drafts and 20 dictionary entries. Checked 195 comparison positions across six studies and preserved all 17,150 passage ranks. [Measurements](../results/V5-Patch-38.json)

### 18:03 · Tracking Lord Jin across ten bones

[The V5.6.5 comparison](V5-Patch-37.md) distinguishes 金 (*Jīn*) in the name from 今 (*jīn*) in “today” on HD218. Twelve more positions join the two earlier millet requests. The broad search favors 金 on 13 of the 14 positions. HD419 remains tentative. Every labelled drawing comes from one series, and nearby titles also precede known verbs.

Checked 20 drafts, 15 new phrases and 154 comparison positions across the reader. All 17,150 passage ranks stayed fixed. The next comparison concerns a crossed figure before 祝 (*zhù*, pray) and the difference between a date and a title.

### 17:12 · V5.6.4 tests the same offering against different drawings

[The new study](V5-Patch-36.md) follows three ancestors on H35749. A new interactive view pairs each action with its recipient. A candidate reading for H19909 is excluded from the ancestor list because the cross might count cattle.

V5.3.1 already proposed 𩛥 (*zài*) on H22698. With the earlier three drawings per label, the new model placed it 22nd. With a larger collection it placed first. Choosing three drawings per label from the larger collection put it first in only 31 of 200 comparisons on the same target. Removing other editions of the test bones reduced the number of fully correct two-rite lines from two to one of seven. The proposal remains open.

All 119 character comparisons worked locally and on the test server. The reader export matched 17,150 passages across 347 columns, with 22 revised drafts and no rank changes. [Aggregate tests](../results/V5-Patch-36.json) include the controls and source exclusions.

### 16:40 · Two ancestors in a line of three rites

On H35749.3, the drawing and rubbing together matched the marks before two separate 甲 (*jiǎ*) signs to 𬪹 on H35767 and 戔 (*jiān*) on H35636. Both matches held over five crop offsets. The offsets reuse one image. A blind search on known controls recovered just two of seven 戔 and none of three 𬪹. Reading each 甲 as a separate second character matters here.

[Peng’s transcription of H35749](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7) and [Su’s comparison of the rabbit over a mouth](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/24_03.pdf#page=5) support 陽甲 (*Yáng Jiǎ*) and 戔甲 (*Jiān Jiǎ*). These recover names from the literature. The catalogue character 𬪹 is a visual comparison. The reading 陽 applies to this ancestor.

The same line also distinguishes 祭 (*jì*) from another sign before 羌甲 (*Qiāng Jiǎ*). That second sign occurs at H22698. [CUHK’s dictionary](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%F0%A9%9B%A5) gives 𩛥 (*zài*) for setting out food in an offering. The next test checks how often the two rites appear together.

### 15:58 · V5.6.3 compares two signs after 學

[The dance study](V5-Patch-35.md) separates the possible character 娻 (*dōng* or *dòng*) from an extra stroke resembling a foot. The second sign favors 𭑈 on the drawing and 並 (*bìng*) on the rubbing when both have equal representation. HD293 restores part of the drawing over a damaged surface. Three positions remain open. Two other gaps have the documented reading 羌 (*Qiāng*).

The release tests compared all 17,150 rows and 329 fields against the exported reader. Local files and the local server both passed the 87-position image review. All 69 release links and their 207 search aliases worked. The [measurements](../results/V5-Patch-35.json) include the two errors made by the 羌 image test and the ten false matches from counts of people.

### 15:39 · Two readings of 羌 and the linked figures on HD280

All four image models chose 羌 (*Qiāng*) at HD473 and H22566. On held-out controls they recovered 67 of 72 羌 and called two other signs 羌. [HD473.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=381) records 學羌 (*xué Qiāng*). The lord might teach Qiang or rehearse a performance of that name. [H22566.1](https://eoracle.asia/authority_text_parts/33.js) has 羌五人 (*Qiāng wǔ rén*, five Qiang people). The rubbing alone placed 羌 seventeenth there. A grammar rule based only on counting people gave eighteen false matches in twenty-four tests. Both readings already appear in transcriptions. Two possible place names sharing the catalogue code stay on hold.

On HD280 the first sign has a likely 女 (*nǚ*) component and a possible 止 (*zhǐ*). Whether to compare the upper shape with 東 (*dōng*) or 橐 (*tuó*) depends on one disputed reference. HD293’s drawing extends 62 pixels above its box. Damage obscures that area in the rubbing.

For the second sign, comparing each of the two 𭑈 examples with each of 23 並 (*bìng*) examples gave 46 choices. The drawing favored 𭑈 in 44. The rubbing favored 並 in 38. These comparisons reuse the same target. [Paired dance](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=31) remains an earlier proposal with no secure spelling.

### 14:45 · Prayers, dates and a ritual sign

[V5.6.2](V5-Patch-34.md) adds 25 local translation drafts and 12 dictionary phrases. The candidate on H14874 has a clear written comparison, 𠦪, read 禱 (*dǎo*, pray). The charge addresses nine royal ancestors. In a separate campaign question, H6869 ends with the probable name 缶 (*Fǒu*).

Removing every 王賓□亡尤 frame from training left six matches to 𫩀 across five linked sources. Seven known examples of this form and eight of 祭 (*jì*) were reserved. All fifteen were separated. The spelling 𠭥 and the possible ritual name 柰 (*nài*) remain under review. On H22698 a model missing a plausible answer from its vocabulary voted six to four for 祭 over 鼓 (*gǔ*). That is insufficient to revise its reading.

The next question is how to write the two marks after 學 (*xué*) on HD280. The final mark kept 並 (*bìng*) first when the nearest example was removed. For the first, the two known 娕 comparisons missed each other. We will test the strokes separately before giving a name or a dance title.

### 13:53 · Written matches and a held-out prayer

[Character comparisons](V5-Patch-33.md) now separate a proposed glyph from the word that might fit the sentence. A written match for 𰒮 on H575 makes H1448 worth comparing. The reader shows 41 positions, with 21 squares retained. On 518 known signs, adding context corrected 19 first choices and lost five. The same release also documents the [preceding date and count study](V5-Patch-32.md). Checked all 17,150 exported rows and 67 release links.

A follow-up training run held out the four target occurrences, seven known parallels and every example of the 九示 (*jiǔ shì*) formula. All ten paired image models favored 禱 (*dǎo*, pray) on H14874, H30319 and H31969. H32154 behaves differently. The image models recovered 138 of 148 known examples and assigned the sign to 11 of 440 outside controls. [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%B1%AE) uses 𠦪 with the reading 禱 on a different bone. This looks like a catalogue recovery. The character next to the proposal on H30319 needs an independent check.

### 13:17 · H575 gives us a way to write two missing signs

**The paired proposals on H575 now have a written candidate, 𰒮 (U+304AE), and a likely recipient, 黃奭 (*Huáng Shì*).** In English the surviving contrast is “On the coming Wùxū day, should they perform [this rite] for Huáng Shì?” and the corresponding proposal to refrain. We still do not know how the action was pronounced or performed.

1. **Images first.** A new component model separated six of the seven images in this family into a 戌-like form and an 東-like form, once in reverse. The model had no 束 among its 198 choices. On real held-out pairs it recovered both components first in 146 of 321 cases and both within five in 268, accepting either order. It incorrectly split 21 of 667 single signs.
2. **Trace the character.** The [UK submission, entry UK-01374](https://www.babelstone.co.uk/CJK/IRGN2107R2.pdf#page=12) points to [figure 61 of the evidence file](https://www.unicode.org/irg/docs/n2107r2-UK_2015_sub_evidence.pdf#page=23). Lines 075.1 and 075.2 in the 1985 concordance have the same day and contrasting proposals as H575. The printed form is conventionally encoded with 戍 (*shù*) and 束 (*shù*). The electronic component description alone would have missed it.
3. **Check the second gap separately.** The oracle-script reference search placed 黃 (*huáng*) first in both positions before 奭 (*shì*). The local single-character set lacks 黃. [Lin Hongming’s comparison of H2580](https://chinese.nccu.edu.tw/upload/35/doc/3602/%E5%8D%9C%E8%BE%AD%E9%BB%83%E5%B0%B9%E5%8D%B3%E4%BC%8A%E5%B0%B9%E8%A3%9C%E8%AD%89.pdf) attests 黃奭 as a recipient. This does not establish who that person was.

Both proposals are on one object. The correspondence supports a written transcription on H575. Transferring it to H1448 remains a separate inference. The graph already exists in print, and the project makes no claim of a new decipherment.

### 12:53 · A name in a military divination, and a harder rain question

**H33114 gives us a check on the exact character.** We tested the unlabelled position after 亞 (*yà*, a title). All ten image models chose 畢 (*Bì*) for the catalogue gap. We then checked [Zhang Yuwei, p. 181, example 141](https://ccsndb.ncl.edu.tw/nclccs/pdf/01_040_003_01_05.pdf#page=15), who prints 亞畢 in that very passage. [A study of the written forms, p. 6](https://www.ritsumei.ac.jp/file.jsp?research%2Fshirakawa%2Ffile%2Fno15_01.pdf=#page=6) discusses a person figure added above a handled net to mark a name. This recovers a published reading for one position. It doesn't establish that every similar sign names one person.

* **Known signs first.** On 438 held-out positions with the answer in an 817-entry reference set, the first choice was right 318 times from shape alone and 337 times with transcribed neighbors. Grammar fixed 33 errors and introduced 14. On the 387 positions with unseen masked wording the counts were 282 and 299.
* **Where the models disagree.** In a separate comparison with 27 choices, the combined model favored 畢 in 32 of 36 groups of related records. That is a count of predictions. On H33115 all ten image models preferred 鬯 (*chàng*, ritual wine). Adding context reversed their answer. On known examples, the image models found 76 of 82 畢, and also called eight of 859 signs outside the shortlist 畢.
* **A less secure match on H12665.** Five gaps before 雨 (*yǔ*, rain) resemble a vessel above a dish, written 𪾏. An [NTU account of 卣雨 (*yǒu yǔ*)](https://case.ntu.edu.tw/blog/?p=42796) gives the sense “continuing rain.” One hand-picked comparison on H15460 moved 𪾏 from 41st to first across the five images. None cleared the threshold individually. We keep the shape and the possible reading separate.

### 10:57 · One catalogue label can hide a date, a number or a rite

**H177 has two signs catalogued as 御 (*yù*) in one passage.** Looking at the images alone, two GPU-trained models preferred 午 (*wǔ*) for the first and 御 for the second. The first completes the day 甲午 (*jiǎwǔ*). The second precedes a burning rite. We then checked [Lin Xiao’an, p. 38](https://upload.wikimedia.org/wikipedia/commons/e/e2/%E8%80%83%E5%8F%A4%E5%92%8C%E5%8E%86%E5%8F%B2%E8%AF%AD%E8%A8%80%E5%AD%A3%E5%88%8AVol._3.pdf#page=38), who prints 甲午 and 禦 in those positions. The person’s name remains disputed.

* **Known signs first.** With 61 choices, the models got 3,017 of 3,188 held-out signs right. Requiring agreement across views and models plus a minimum score gap left 2,545 calls, 2,514 correct.
* **42 openings across 41 records.** The combined image score preferred 午 in all 42 occurrences of 御 immediately before 卜 (*bǔ*, divine) in the opening transcription. Of those, 38 cleared the visual threshold and 32 also had the right stem and consecutive source positions. Four passages give a further check through a later date, though two share related wording. We left five missing stems blank.
* **Why review one position at a time?** On H22305 a date is already complete. The same model still picked 午 where the [concordance](https://eoracle.asia/) gives 禦 (record 63297). On H31137 and H32051 a different form under the same label looks like 十 (*shí*, ten) before [牢 (*láo*, sacrificial animals)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%89%A2).

**How much did grammar help?** On the same 3,188 known positions, giving the model the surrounding transcription raised the number of correct first choices from 3,017 to 3,098 with both images and from 2,629 to 2,884 with the rubbing alone. With both views, 89 errors were fixed and eight correct answers were lost. On 2,760 contexts absent from training the net gain was 77. These are masked-sign comparisons with transcribed neighbors.

**Why keep suggestions separate?** A stricter filter kept 1,770 answers on known signs, 1,769 correct. None of the 89 fixes cleared it. Of 1,000 examples whose answer was missing from the list, 16 still got through. On [HD292, compare Schwartz 292.4](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=294), the drawing supports 歲 (*suì*, sacrifice). Adding context pushed 十 to the top instead. We’ll test that failure directly.

**H1448 remains open.** A visual match to 𩱫 led on seven of seven crops with 30 choices. With 89 choices it led only once. No crop cleared the wider threshold. We kept the proposed ritual role and withheld a specific word.

**Rubbing order.** A stricter direction rule recovered five links and lost none across three historical test sets. It still reversed a shared-source passage on HD2, costing two links in a separate check. The current reader order stays in place. [Schwartz, HYZ 2.1–2.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=87) gives both openings as 戊子 (*wùzǐ*), a useful clue for the next test.

### 09:57 · Four marks on HD391 and a missing comparison on H1448

**[V5.5.3](V5-Patch-31.md)** follows four marks on HD391 and compares them with related inscriptions. The reader now ranks 14 cases across 24 passages and brings the dictionary to 353 entries. All 17,150 rows in the browser download matched the saved table. We checked 21,739 box positions on 2,299 rubbings.

#### H1448

One part of this disputed sign resembles 戌 (*xū*). The other looks like 東 (*dōng*) in six of seven paired images, but the initial list of 154 alternatives omitted 束 (*shù*). We repeated the comparison with both choices available.

* The focused model separated four known examples of 束 and 23 of 東. It also picked 束 on H1450, a separate passage with the same recipient, 大甲 (*Dà Jiǎ*).
* On the disputed sign, only three of five objects had an example that consistently favored 東 across views and small crop shifts. We required four. [CUHK describes a shared origin for the two forms](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E6%9D%9F).
* On real two-word regions, training with neighboring strokes improved recovery of both labels from 124 to 134 of 455. That leaves too many errors to infer a compound reading.

**What does the grammar add?** On H1448 and H575, the closest comparison was 㞢, which can mark an offering. Adding a damaged cattle passage changed the leading comparison to [尞 (*liào*), a burning rite](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%B0%9E). The [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=26373&la=0) gives the fourth tone for the ritual name. The model recovered the correct word in 186 of 274 groups with varied contexts, but only eight of 28 in the specific pattern 勿□于 (*wù □ yú*). We can defend a proposed ritual action more readily than a specific procedure. **No new word was assigned.**

### 08:57 · Finding a repeated shape on HD391

**HD391 has four examples of the same disputed shape.** The whole-rubbing detector found three. A separate image search put those three first, second and third among 85 boxes. The ordinary reader had suggested three different spellings. The fourth sits beside 不 (*bù*, no).

| Test | Result |
| --- | --- |
| Find a named shape on a rubbing | 4,751 of 5,872 searches correct at rank one, up from 4,503 using image similarity alone |
| Find this disputed shape using examples from other bones | First on 19 of 23 records, in the first five on 22 |
| Infer a hidden word’s broad role from several passages | 232 of 372 groups correct across 133 known words, below our 70% target |

The search counted missed detections. It failed the separate test for accepting a spelling when the right one might be absent. The grammar model even treated 亦 (*yì*, also) as an action. **We can locate useful parallels. The word remains open.**

**Searching beside the boxes** put all four HD391 marks in the first five results when shifted windows had the same weight as original boxes. On known words that recovered 66 of 666 missing targets in the top five, but displaced 628 correct first choices and gained only 56. We kept these wider searches for manual review.

**Reading order.** Reversing two short lines on HD39 recovered their order. [Schwartz’s HD39.8–9](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=129) distinguishes a cattle choice from a sheep offering. The same rule spoiled an ordered sequence on H10677. We kept the previous default.

With order fixed, selectively rereading individual crops raised fully correct, gap-free lines from 179 to 186 of 463, 152 to 163 of 461, and 22 to 28 of 148 on three earlier panels. Only two further objects passed our screen for independent full-page tests. Their known signs improved from 24 to 43 of 77. None of their three eligible lines was fully correct.

### 07:57 · Two ways to read a crescent and a new test on HD475

**[V5.5.2](V5-Patch-30.md)** adds 14 ranked comparisons. On H12507, a small 二 (*èr*, two) turns a likely evening into **今二月** (*jīn èr yuè*, this second month). Given a box for the preceding sign, the model read 19 of 20 difficult numbers in paired images. The reader now links 26 dictionary entries to reviewed examples.

**Reader checks.** All 17,150 exported rows matched the saved rankings across 239 columns. We tested the reader offline and through the local server. All 3,038 images opened at the expected dimensions. Per-bone records reproduced all six sets of rubbing scores.

**New work on HD475.** A mark beside 亦 (*yì*, also) resembles it. Both reference sets separated this pair. On 14 HD examples of the open form, one set got ten right and the other got 14. The grammar model missed all eight held-out examples of 亦. It also lacked enough examples to offer 燕 (*yàn*).

After saving those predictions we checked [Sun Yabing’s examples 10–17 and 46](https://www.aisixiang.com/data/190945.html) and [Zhang Guo’an’s discussion of H5250 and H5280](https://tsla.ecnu.edu.cn/CN/article/downloadArticleFile.do?attachType=PDF&id=366#page=9). The readings under discussion include a group of people, a rite to stop rain and a banquet.

A second comparison included 燕 among 133 spellings. Adding grammar raised first choices from 3,292 to 3,440 correct out of 4,280. With the answer removed it accepted 101 wrong matches, above our 2% limit.

**H5257, H5280 and H5281** each have the open mark early and a separate sign labelled 燕 after 吉 (*jí*, auspicious). The model ranked 燕 first at all four labelled positions and none of the three earlier ones. Even the four labelled examples fell below the confidence threshold. **All 53 open positions remain unresolved.**

### 06:57 · When a better score changes tonight to this month

**H12202.** The newer reader gets credit for changing 今夕 (*jīn xī*, tonight) to 今月 (*jīn yuè*, this month). Yet [the second catalogue, entry 30188](https://eoracle.asia/), reads 夕. The charge is probably asking whether it will stay dry tonight. [Early forms of both words share a crescent](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%9C%88&sub=1). [Chen Mengjia’s grammar](https://www.ritsumei.ac.jp/file.jsp?research%2Fshirakawa%2Ffile%2F8-11.pdf=#page=10) distinguishes 今夕 from 今 followed by a numbered month.

We hid the word before the crescent and asked whether it was 今 or a numeral. Where another sign followed, context recovered 88 of 91 held-out cues, the image alone 65. The combined model got both cues on 11 of 11 paired bones. A simple line-ending rule got nine pairs. With 今 **and** a number together, the model got only 10 of 20. [The concordance](https://eoracle.asia/) supports both readings on nine paired bones, including H12538 (39546) and H12560 (30352). H20802 and H29933 lack one counterpart there. The test measures the cue, and the source readings remain intact.

**Rubbings.** On 555 objects held out of whole-page model development, changing the recognizer alone recovered 293 labels and lost 59. Exact matches to the scored sequences rose from 31 to 39 of 959. Some sequences skip gaps. Requiring every catalogue position gave 16 to 22 matches among 148 complete, orderable lines within the vocabulary. We kept the same boxes and order for this comparison.

A second pass on 40 pages with at least 25 predicted boxes found 43 more signs overall and removed 51 extra boxes. It gained 16 correct links, added five splits and produced no further fully correct sequences. On 964 previously screened rubbings the new label trial gained 12 exact sequences over [V5.4.5](V5-Patch-27.md). We kept the current order.

**Follow-up.** Keeping competing boxes through the crop check and using them on dense pages gave 101 more matches and 60 fewer extra boxes than the original detector on the same 555 rubbings. On 748 reserve objects, 12 more matches cost 13 extra boxes. The change stays experimental.

**Unresolved name.** On H3206 and H3207 the model still favored a person when we hid 子 (*zǐ*). [Wei-Chieh Chang, pp. 720–721](https://www1.ihp.sinica.edu.tw/storage/w2_file/2818edwNiXV.pdf#page=43), lists the forms together. That supports the role. The spelling and the person’s identity remain open.

### 05:57 · How a familiar name can hide an unfamiliar mark

[V5.5.1](V5-Patch-29.md) follows up on H2483. On H16769, a sixth-month charge and a twelfth-month charge have different marks in the same name position. The model could distinguish 46 of 48 known names. Yet it chose 古 (*Gǔ*) for 21 of the 22 open positions when restricted to its list. All 22 were closer to peers on other bones. We retained the diviner role and left the spelling open. The reader also compares disputed numerals and a command that loses its subject in shorter versions.

**Rubbing order.** The new model recovered 21 correct links and lost five on 748 reserve objects. The uncertainty interval still includes no improvement. On the 964-object comparison it split 14 more passages than the reader. We kept the current order.

**Detector trial.** Training on overlapping image crops reduced extra boxes by 442 across two panels. It also lost 218 correct localizations, including 79 faint signs. Overall F1 rose on both panels, but that cost failed the adoption rule. Of the 318 lost matches, 280 fell below the cutoff and 38 moved too far. The trial picked up 100 other matches. An independent crop verifier is training to recheck borderline decisions.

### 04:57 · A missing label and five separate readings on one shell

[V5.4.6](V5-Patch-28.md) follows 同 (*tóng*) from a possible rain rite to a meeting, a proposed name and a fragment. Both models ranked it first for H32296. [Wang Ziyang’s example 49](https://fdgwz.org.cn/Web/Show/1588) confirms the reading appeared in print. The local reader now compares ten cases and lets readers trace five sequences on HD467. The [overlap check](V5-Patch-28.md#what-changes-when-passages-repeat) revisits the earlier rubbing benchmark after we noticed the unusually similar layouts of H32277 and H32278.

**In progress.** Words with just two or three examples got worse in the patch study. We trained a model to adjust how it combines the drawing, rubbing and neighboring words. On two new test sets it ranked 206 of 320 sparse examples correctly, compared with 166 for a fixed mix and 193 for a learned image-only score. Only 16 of those 320 cleared its confidence rule, 15 correctly. Removing both sides of every pair that shared at least three distinct three-sign sequences still left a gain of 260 over the fixed mix across 9,776 reference-supported positions.

**Open signs.** None of the 137 repeated groups earned a shared label. The model made one confident suggestion among 455 individual positions. On H2483 it chose 古 (*gǔ*) between the cracking and testing verbs. [Tianyitang, entry 09572](https://eoracle.asia/), gives the same spelling. This is another possible catalogue recovery. The reading cannot be assigned to the rest of the group.

### 03:57 · A hunting rite and a warning about shared drawings

[V5.4.5](V5-Patch-27.md) lets readers inspect 964 whole rubbings and compare 13 ranked cases. The word model recovered 254 catalogue labels and changed 75 that were already right. Holding the order fixed gave 35 more complete passages overall. The experimental order added 44 splits and removed 27. Of those 44, 35 involved a previously missed or ignored sign. The new order stays optional.

**H35903.** Five comparable inscriptions put four different words after Ancestor Jiǎ. A rite involving game remains plausible and already has published precedents. The model’s choice between a rite and a capture beat the majority answer by only nine in 377 tests. We left the sign open.

**Catalogue correction.** Fifty-seven picture references appeared under more than one archive code. The reader keeps all 121 affected groups separate and links them for comparison. A shared drawing alone cannot establish identity.

**Next test.** H32296 has a short line ending with 焚同 (*fén tóng*) and another with 焚 followed by an unlabelled sign. We are comparing this shape with 27 other objects. A separate screen will test 137 unreviewed recurring groups after two known panels. Both tests include a check in which the correct answer is removed.

### 02:57 · More complete readings on whole rubbings

[V5.4.4](V5-Patch-26.md) adds ten ranked comparisons, four interactive passage endings and 30 revised English interpretations to the local reader. The study distinguishes six published readings from open questions about a rain rite and a possible kinship title.

The next experiment starts from the whole rubbing. We froze the rules on 801 calibration objects, then scored the 994-page historical benchmark. A stricter comparison retained 964 objects after checking for shared fragments and links to training material.

| Measure on 964 objects | Existing reader | Revise words only | Revise boxes, words and order |
| --- | ---: | ---: | ---: |
| Correct character labels | 6,096 | 6,275 | 6,302 |
| Correct neighbor links | 4,892 | 4,892 | 4,960 |
| Unnecessary splits | 228 | 228 | 245 |
| Cross-passage links | 96 | 96 | 92 |
| Entire passages with every label and link right | 303 | 338 | 342 |

The word-only comparison recovered 48 whole passages and lost 13. That is a net gain of 35 out of 1,509 scored passages. The larger change recovered 24 more faint signs but introduced 17 extra splits. It failed the adoption rule, so the reader keeps its existing order. A separate training run is testing a stricter way of separating neighboring passages.

One repeated error matters for translation. In the scored words, changing **夕** (*xī*, evening) to **月** (*yuè*, month) repaired three readings and spoiled nine. On H24831 it changes the time span of a rain question. We will keep both options available for inspection.

### 01:57 · Testing a number against a ritual title

On H32033 and H32086, the same sign precedes 示 (*shì*, a ritual power). The grammar model favored a numeral. Across these two inscriptions and H18214, all twelve image comparisons ranked every familiar numeral below twentieth place. In a separate test, the model recognized only one of 26 known numbers when we withheld this construction from training. We cannot assign a number to the sign. [Tsai Che-mao](https://wxs.swu.edu.cn/info/1024/1380.htm) proposes a kinship title in related contexts. That interpretation remains separate from our results.

- **Context.** Three passages raised broad category accuracy from 39.2% for an average single line to 52.5% across 221 trials. Substituting unrelated contexts dropped it to 23.5%.
- **Published readings.** Three positions with 各 (*gè*, to arrive) and three with 登 (*dēng*, to present an offering) have readings in [Schwartz’s edition](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=279). We are checking how the reader presents these catalogue gaps.
- **Passage endings.** Grammar and layout together matched 1,160 of 1,174 known placements across 530 screened objects, seven more than layout alone. This trial supplied the boxes and two possible endings. The new comparison view will preserve both readings where the catalogue and an edition disagree.

### 00:57 · One missing name and a misleading negative

[V5.4.3](V5-Patch-25.md) compares two ways to fill a catalogue gap. On HD226, two neighboring lines supply **妣丁** (*Bǐ Dīng*, Ancestress Dīng). The published edition agrees. On H30528, the model copied a questionable negative from the next passage. We rejected it and kept the royal action open.

- **Known signs.** Among 7,019 hidden signs, 2,810 had a matching word in a different passage on the same bone. The model tried 2,070 and got 2,035 right. It supplied a wrong answer 33 times when no match existed.
- **Dates.** The calendar and two runs of a separate recognition model support **庚午** (*gēngwǔ*) and **乙巳** (*yǐsì*) in two pairs of overlapping records.
- **Reader.** Fifteen ranked comparisons show the evidence for each reading. Thirty interpretations changed. The browser’s export matched all 17,150 rows of the local table.
- **Shape experiment.** The component model recovered both parts and detected the join in 159 of 188 familiar combinations, but only 116 of 495 combinations withheld from training. On H30073, H30065 and H30444 all three drawings suggest a rain-like upper part. Only one rubbing agrees on its own. The entire sign remains open.

## 21 December 2026

### 23:57 · When two catalogue numbers show one fragment

Two sign matches appear to repeat fragments under different catalogue numbers. On H15829 and H5291 even the break across the fragment matches. The date is transcribed differently. H17973 and H5644 also appear to repeat one fragment. Treating related images and repeated questions conservatively leaves **55 of the original 59 catalogue groups** with a visual match in different contexts. These groups include known readings and catalogue gaps.

- **Independence.** An image search across 10,077 pages followed by visual inspection flagged 30 possible overlaps. The [Tianyitang index](https://eoracle.asia/) lists 21 of those pairs together, including H13014 and H26048 in entry 30495. Those pages had been assigned to calibration and training. We excluded suspected overlaps from the new comparisons. The archive retains every original.
- **Do images still help?** On 4,602 known positions after the broader exclusions, adding shape to grammar corrected 140 category errors and introduced 59 new ones. The net gain was 81, down from 83 in [V5.4.2](V5-Patch-24.md). These are the same models rescored on fewer examples.
- **Lookalikes.** In sets of three known signs, the model picked out 1,280 of 2,074 randomly substituted signs. Against the closest visual substitute it made only 42 choices in 2,081 tests, with 29 errors. It also flagged 92 of 1,960 consistent sets. Those flags can guide inspection, never a reassignment.
- **Two competing readings.** H22345 gives 舞 (*wǔ*, dance) where H9993 gives 黍 (*shǔ*, millet) in a harvest question. Training on other bones covers 243 labels, including both words. Both versions of each disputed example are excluded from fitting.
- **Whole rubbings.** The first new detector proposed 225 extra boxes at a trial setting on 801 calibration pages. Only 66 recovered a missed sign, including 14 faint ones. We kept the current reader’s detections. The next test will check whether the neighboring signs help reject the extra boxes.

### 22:57 · Why a common ritual guess can mislead

[V5.4.2](V5-Patch-24.md) adds eleven ranked comparisons with published readings and seven reading-order reviews. The image model linked two catalogue gaps on HD124 and HD446. Both resemble 丙 (*bǐng*), a day stem in [Schwartz’s edition](V5-Patch-24.md#two-bones-two-different-questions). The reader credits the published interpretation.

- **A check on H1448.** Before 于 (*yú*), the model guessed 㞢 101 times and got 29 right. With 勿 (*wù*) also preceding the gap it made that guess in all eight examples, only four correctly. A rite remains plausible. The word is open.
- **Reader.** Sixteen revised interpretations. All 17,150 exported rows matched the local report across 141 columns.
- **Whole rubbings.** Three designs passed initial GPU checks. Training began on 6,157 pages, with 486 development pages, 818 for calibration and two separate evaluation groups of 994 and 775 pages. The models learn to locate signs and follow the passages together.
- **Why look for missed signs?** Of 1,336 missed links on the calibration pages, 972 involved at least one sign without a matching detection. Even perfect reordering of the current boxes could only recover the other 364.

### 22:31 · What the images add when the word is unfamiliar

**Timing gap.** The session clock advanced from 17:42 to 22:30 during a test run. Five hourly posts were missed. This entry records the available results at the time of the check.

- **Unseen words.** Hiding whole words from the grammar model cut correct broad categories from 2,869 to 1,340 out of 4,735 positions. Among the 4,719 positions with usable paired images, adding shape improved the count from 1,335 to 1,418. The gain was positive in both panels. Negatives, numbers and time expressions accounted for 74 of the 83 additional correct decisions.
- **An ancestral rite.** The H1448 and H575 shapes matched across bones. A separate grammar model preferred the conventional label 㞢 in the parallel questions. The same model also confuses other actions with that label. The cattle example on H8132 lacked a strong visual link. The specific rite remains open.
- **Reading order.** Four of seven proposed changes have supporting evidence. A neighboring inscription and [Schwartz’s edition](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=182) support the stored order on HD132. Two other cases remain unresolved. Applying the reordering model directly to automatically detected signs gained 41 links and lost 129, so the existing automatic order stays in use.
- **Reader checks.** The order comparison passed tests on 58 sign positions. The exported 17,150 passages matched all 134 columns of the local report. A training process returned an error after saving the six grammar models. File integrity checks and a fresh test process verified all six.

### 16:57 · A missing grain name and a test of reading order

The reader now separates a published interpretation from the model’s own proposals on five lines. On three bones, the visual evidence suggested grain while the grammar model favored an action. [Schwartz’s edition](V5-Patch-23.md#the-missing-grain) reads **黍 (*shǔ*, millet)**. Removing the tested words from training dropped the cereal score from 21 to 1 correct out of 39.

- **Released in [V5.4.1](../CHANGELOG.md).** Added the millet comparison, a reconstruction of H16876 and a viewer for 1,510 shuffled pages. The 17,150 exported passages matched the local report in all 126 columns.
- **Kept out of the reader.** A detector experiment cut crossings from 105 to 75 but increased unnecessary splits from 232 to 1,108.
- **In progress.** With passage boundaries supplied and order hidden, a new model recovered 2,004 of 2,184 complete sequences, up from 1,986 with the same constraint. In both test sets the uncertainty interval for the gain includes zero. Seven possible changes survived screening. [HD132](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=182) already shows why each needs inspection. A second line and the edition support keeping its original order.

### 16:00 · Continuing the investigation

Two questions carry over from the previous session.

- **Unknown signs.** HD218 and HD379 share a recurring sign in a request. HD416 has two more occurrences under the same catalogue code. Do the shapes and sentence patterns support treating them alike?
- **Reading order.** An experimental model joined too many separate passages when it used automatically detected signs. The current reader kept its earlier order. The next comparison will test the models trained on real detection errors.

The [latest published study](V5-Patch-22.md) and [benchmark results](../results/README.md) remain available for comparison.
