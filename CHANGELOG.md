# Patch Notes

[Home](README.md) · [Notebooks](notebooks/README.md) · **Patch Notes** · [Research](docs/README.md) · [Results](results/README.md)

Major findings and reader improvements appear here, newest first. The [research log](docs/research-log.md) covers work in progress.

**Release names** &nbsp; V7 opens a research phase. V7.1 marks a substantial result within it. Routine training runs, checks and reader fixes share the next substantial update. Older releases keep their original names.

[Earlier updates](#earlier-updates) · [Full release guide](docs/patch-guide.md) · [Look up an old label](docs/releases.md)

## V7.12 · Recognizing unfamiliar written forms

[Study notes](docs/form-transfer.md) · [Notebook 78](notebooks/78-form-transfer.ipynb) · [Chart](results/form-transfer.svg) · [Measurements](results/form-transfer.json)

- **New words.** The images on H30765 favour 擒 (*qín*, capture). Its rank from wording alone falls from 34 to 88 as other passages enter. On H32673, 尞 (*liáo*, burn an offering) drops from second to 57th when its closest form leaves. Neither reading is confirmed.
- **Recognition.** On 7,977 known signs, removing the matching form costs 1,342 more correct first choices than removing the same number of references at random. Counting each form once gives 49.52% accuracy even with all references, against 79.48% per position.
- **Grammar.** A longer line helps slightly on its own. Adding the neighbouring passages erases that gain. Both experimental models stay out of the active ranking.
- **Reader.** Compare five surviving local matches and inspect stroke connections on paired drawings and rubbings. None of the twelve groups passes the cross-bone criteria. Existing translations and passage order stand.

## V7.11 · Testing a word without its closest example

[Study notes](docs/source-removal.md) · [Notebook 77](notebooks/77-source-removal.ipynb) · [Chart](results/source-removal.svg) · [Measurements](results/source-removal.json)

- **New words.** 禱 (*dǎo*, pray) ranks in the first five on three matched plates. A wider margin leaves one, and none meets the grammar requirement. On H4493, 祼 (*guàn*, pour a libation) falls from 14 to 109 when H30941 leaves. No translation was added.
- **Recognition.** Expanding from 381 to 467 possible answers recovers 161 positions and displaces 37 correct answers on 22,476 screened examples. Rare signs slip from 263 to 261 correct out of 529.
- **Checks.** Even with every directly listed alternative hidden, 753 positions pass the strict local test with a wrong word. The reader shows the two views, candidate-specific source removal and wording separately.
- **Reader.** Search by plate, word, pinyin or meaning. Each position opens its own passage. The 58 local matches and 96 catalogue clues have separate lists. No passage order or translation rank changed.

## V7.10 · Checking one word across nine plates

[Study notes](docs/shared-vote.md) · [Notebook 76](notebooks/76-shared-vote.ipynb) · [Chart](results/shared-vote.svg) · [Data](results/shared-vote.json)

- **Tested a proposed reading for H32673.** 禱 (*dǎo*, pray) reached the top five on seven of nine objects. Once the 14 closest reference objects left both the picture library and language training, it remained on just one. The lower box is still unexplained.
- **Reproduced a convincing mistake.** With 雨 (*yǔ*, rain) hidden, 牢 (*láo*) appeared in the top five on all three initial objects and all six additional ones. The notebook checks how often a wrong answer survives the same test.
- **Improved recognition near stray strokes.** Blending the original and filtered scores corrected 186 known examples and lost 28 of 4,892 flagged positions. The local reader shows each gain and loss, compares the paired images and separates cross-object ranks from single-plate ranks. No new translation or passage order was adopted.

## V7.9 · Comparing 381 readings with the surrounding text

[Study notes](docs/context-holdout.md) · [Notebook 75](notebooks/75-context-holdout.ipynb) · [Outcomes](results/context-holdout.json) · [Checks](tools/context_holdout.py)

- **Read both sides of the hidden sign.** The model recovered 7,274 of 7,955 known positions, up from 6,846 with images. The gain shrank to two on a separate test of 287 rare signs.
- **Remove the closest comparison.** On H32673 the leading catalogue form fell to fifth without H740. 燎 (*liáo*) remained second when we removed its own closest source instead.
- **Look beyond the shortlist.** 禱 (*dǎo*) led four times among 20 words and once among 381. The reader shows both rankings, the original image pairs and known mistakes. The printed-figure viewer checks 125 links. No new reading was accepted.

## V7.8 · Finding a comparable line and testing a word on another bone

[Reader guide](docs/neighbours.md) · [Counts](results/V7.8.json) · [Verification tool](tools/neighbours.py)

- [**Inspect the two marks on H32673.**](docs/mark-windows.md) Compare the drawing and rubbing on nine plates. Adding 1,097 examples raised correct first choices from 6,491 to 6,566 on 7,955 known signs. Adjusting for common forms helped rare signs at a cost to overall accuracy. [Notebook 74](notebooks/74-mark-windows.ipynb) shows the trade-off. All nine readings remain open.
- [**Let the reader leave a sign open.**](docs/open-options.md) The new model retained 169 correct answers on 429 known positions, up from 102. False matches on 2,297 positions outside the list fell from 13 to six. [Notebook 73](notebooks/73-open-options.ipynb) follows the gains and losses. The reader now ranks 23 possible words for each of eight positions. All twelve inspected signs remain unresolved.
- [**Recognize a second written form.**](docs/paired-evidence.md) When the exact form was missing, first choices improved from 57 to 72 of 179 eligible cases. A second set improved from 30 to 35 of 87. The reader compares the nine H32673-related forms and shows what changes when a source is withdrawn.
- [**Count the complete passage.**](notebooks/72-paired-evidence.ipynb) A model recovered 34 ritual positions and lost eight, but identified both roles on only 2 of 20 mixed passages. We rejected the translation change. The older review checker also distinguishes correct reviews from the two types of mistaken review.
- [**Test a missing answer.**](docs/missing-answer.md) The wider scorer improved from 4,149 to 4,343 correct readings on 5,269 positions. Rare signs declined from 263 to 245 of 421. [Notebook 71](notebooks/71-missing-answer.ipynb) shows how removing the correct answer produced seven matching mistakes. The reader now links each ranked comparison to the original plate. No new translation was accepted.
- [**Compare repeated contexts.**](docs/across-bones.md) Across eight settings per trial, the balanced model recovered 75 of 181 rare cases, up from 18. The H34622 rubbing repeats a formula from H32742. The proposed 歲 (*suì*) reading on H32673 stays open. [Notebook 70](notebooks/70-across-bones.ipynb) shows gains, losses and a separate test on 59 objects.
- **Read the sign in its line.** The passage search recovered a known sign and a neighbour in 792 of 1,356 eligible cases. Adding HUST drawings to the local model fixed 63 matches and lost 53. For rare signs alone, drawings still lead.
- **Check the source.** Removing one linked object broke 65 of 165 initial agreements across 1,913 unassigned positions. H3140 went from six matches for 叀 (*zhuān*) to one.
- [**Compare the strokes.**](docs/shape-controls.md) On 26,679 known targets, checking enclosed spaces and branches fixed 2,060 errors and lost 590 correct answers. All six apparent 早 (*zǎo*) matches among the nine disputed forms changed after one catalogue range was removed.
- **Open the images.** The local reader now has 20 annotated comparisons and 1,168 Anyang rubbings with selectable areas. H32673 remains open. The release adds no confirmed word and changes no passage score.

## V7.7 · A second look at the lower box and 65 source comparisons

[Study](docs/shared-sources.md) · [Source audit](docs/source-audit.md) · [Notebook 69](notebooks/69-shared-sources.ipynb) · [Figure](results/V7.7-comparison.svg) · [Tests](tools/test_shared_sources.py)

- **New words.** Only three of nine ritual examples support both a split and the same lower sign in each view. H32673 and H32742 remain unresolved. Two matches among 1,903 unlabelled positions survived reference removal. An extra stroke and a faint rubbing prevent confirmation.
- **Training.** We used HUST-OBC, EVOBC and OBIMD together. The retrained model gained 17 first choices on the first test and lost 16 on additional groups. The original model stays in use.
- **Missing references.** Protecting local answers that the extra index cannot represent recovered 49 choices and lost 23 on difficult passages. The result still depends on the mix of signs. The rule remains experimental.
- **Reader.** Compare 65 passages against drawings and rubbings. The reader distinguishes a located print from a page that still needs checking. Thirteen dictionary entries include later comparisons with source references.

## V7.6 · Seven locations and the mark below the sign

[Study](docs/folios.md) · [Notebook 68](notebooks/68-folios.ipynb) · [Comparison chart](results/V7.6-comparison.svg) · [Tests](tools/folios.py)

- **Image search.** The new model found the exact rubbing 1,192 times in 1,494 trials, up from 931. When the same cut was removed it lost 189 correct first choices overall. We use it to check positions and retain the earlier model for comparing different bones.
- **New words.** Eight examples recovered 21 of 54 known bronze spellings, up from 14. The leading comparison for H32673 relied heavily on one bronze image. No proposed modern reading passed. The study also corrects an attribution to the neighboring sign on H10817.
- **Reader.** Compare seven cited locations, inspect the lower mark in the ritual group and open 42 ranked passages on 40 plates. The source search covers 1,767 sheets. The progress panel shows both correct choices and errors after the right answer is removed.

## V7.5 · A verb before the king and a turn between columns

[Study](docs/print-order.md) · [Notebook 67](notebooks/67-print-order.ipynb) · [Comparison chart](results/V7.5-comparison.svg) · [Tests](tools/print_order.py)

- **Reading order.** On 706 additional test pages, links that crossed passages fell from 164 to 120. Link F1 rose from 65.73% to 66.65%. The rule lost 31 correct links on the longer subset and gained 17 on the remaining pages. The reader preserves both orders for comparison.
- **Source checks.** Two searches found the same sign before 王 (*wáng*, king). Its six-sign passage belongs to a previously joined bone. The repeat counts once. Removing a single grammar parallel drops 若 (*ruò*, favor) from first to 276th. The graph remains unresolved.
- **Reader.** Explore 1,007 historical scans, 28 selected museum photographs and 53 ranked passage reviews. Thirty-seven reviews include fresh Chinese wording, pinyin and English. A new view shows how a proposed order can jump to another column.

## V7.4 · The lower box and two rites for Father Ding

H32673 now leads the research list. A rite for Father Ding is clear enough to translate. The exact action remains open. The oracle comparison favors 燎 (*liáo*, burn in offering), while the larger grammar test favors 歲 (*suì*, a sacrificial rite).

- **Read the evidence.** Compare whole signs with their upper and lower parts. In 20 real two-sign sequences, both the whole crop and the upper region recovered the first sign. A plausible match can survive the wrong boundary.
- **Inspect the alternatives.** The reader compares 31 passages from 29 plates and revises 15 interpretations in Chinese, pinyin and English.
- **Check the model.** Grammar separated two known actions in 213 of 256 cases. With the nearby catalogue range held out, it recovered 43 of 60. A stricter image test still confused a female marker with cattle.
- **Trace the sources.** The 484 additional drawing pairs expand the comparisons. They add no new physical confirmations. No new translation met every requirement.

[Study](docs/lower-marks.md) · [Notebook 66](notebooks/66-lower-marks.ipynb) · [Comparison chart](results/V7.4-comparison.svg) · [Tests](tools/lower_marks.py)

## V7.3 · Wine measures, cattle terms and the limits of agreement

With one passage group the model recovered 32 of 97 known word roles. With eight it recovered 53. Removing the correct choice still left 35 consistent wrong answers. The new review keeps exact readings separate from guesses about a word’s role.

- **Wine measures.** A published comparison explains five vessels of aromatic wine on H30815. H15795 supplies the same construction with one vessel.
- **Cattle terms.** HD157.2 contains an instruction to wait. Two ways of interpreting the other cattle sign already appear in print. Neither passes the independent image checks.
- **Reader.** Compare the drawings, rubbings and source pages behind 76 passage notes. Twelve have revised wording. No new reading was accepted.

[Study](docs/roles.md) · [Notebook 65](notebooks/65-roles.ipynb) · [Chart](results/V7.3-roles.svg) · [Results](results/V7.3.json)

## V7.2 · Reading the same sign across bones

Combining eight uses brought the text model from **14 to 32 of 48 hidden spellings** with 24 choices. It gained 20 answers and lost two. Removing repeated wording left 30.

- H35530 places the disputed ritual sign and a clear 祭 (*jì*) in the same line. The earlier alternative 𩛥 (*zài*, present food) was outside both test lists. H22698 remains open.
- Removing the correct option exposed eight false image matches. Requiring both text splits to agree rejected all eight, but retained only 28 of 384 known examples. The rule remains experimental.
- H17314 now reads 甲辰 (*jiǎchén*) in the interpretation. The original catalogue label stays visible. The local reader compares 57 passages on 54 plates, with 22 source checks and new interactive results.

[Study](docs/checks.md) · [Notebook 64](notebooks/64-checks.ipynb) · [Chart](results/V7.2-context.svg) · [Results](results/V7.2.json)

## V7.1 · One sign or two

The drawing recovered both parts of **181 of 701 unfamiliar joins**. Adding the rubbing repaired 26 answers and lost 89. The paired images remain available side by side. The new result gives us a reason to test when each view helps.

- **Ten-day questions.** H35757 concerns safety over the coming ten days. Earlier scholarship already proposes 戾 (*lì*) and 憂 (*yōu*) for parallels. We moved this comparison out of the discovery list.
- **Ritual language.** Five of nine forms retrieved 尞丁 (*liáo dīng*) when forced into two parts. The images and sentence tests never jointly supported that split. We kept the gap.
- **Reader.** Reviewed 29 passages on 26 plates, added a dictionary comparison for 㞢求 (*yǒu qiú*) and connected 11 source views to their full sheets. The update adds no confirmed translation.

[Study](docs/marks.md) · [Notebook 63](notebooks/63-marks.ipynb) · [Chart](results/V7.1-views.svg) · [Results](results/V7.1.json)

## V7 · Reading across sources

### Bronze forms and the language of offerings

- Added 122 dated bronze inscriptions and compared 16 oracle plates across editions. Other impressions of the same object contribute no extra votes.
- Training with bronze shapes raised first-choice recognition from 153 to 167 of 747 on a known-sign test. Giving bronze evidence a separate vote cost three first choices on a different 557-case test.
- Opened the choice list to spellings suggested by the images. On the 557 cases the result moved from 304 correct with images alone to 317. A separate set of 57 objects exposed a regression against the original list.
- Put the H4493 evidence beside H8032 and the two different rites on H14552 in the local reader. The review links twenty passages, labels the source views and keeps uncertain readings separate. No new translation passed the checks.

[Study and evidence](docs/bronze.md) · [Notebook 62](notebooks/62-bronze.ipynb) · [Test results](results/V7.json)

## V6 · Character discovery

### Rejecting unsupported image matches

- Tested 747 unseen positions with the expected spelling family withheld. The stricter rule cut false choices from 146 to 4. It answered only 39 times with the normal list.
- Checked the seven surviving image matches against grammar, earlier readings and recurring positions. All stay unconfirmed.
- Registered 51 earlier impressions and added side-by-side sources for 14 revised passages in the local reader.

[Study notes](docs/rejection.md) · [Notebook 61](notebooks/61-rejection.ipynb)

### Separating a likely name from an action

- Trained on 69 commands and checked 74 other examples. The model recovered more participants, while a simple rule won overall by two.
- Set H10471 aside after checking a published personal-name reading. The comparison with 夾 (*jiā*, flank) does not establish a translation.
- Revised five local passage notes and checked 56 sheets in volume 18.

[Study notes](docs/command-roles.md) · [Notebook 60](notebooks/60-command-roles.ipynb)

### Parallel passages and a catalogue repair

- Matched an unlabelled sign on H16779 to 旬 (*xún*, ten days) in the other question on the same piece.
- Corrected 18 local image lookups by comparing the printed figures with the actual outlines. Preserved the original index.
- Added an abstention test with 271 unmatched questions and a separate trial with the correct choices removed. Each exposed a false match.

[Study](docs/parallel-passages.md) · [Notebook 59](notebooks/59-parallel-passages.ipynb)

### Animal clauses and reference conflicts

- Added an animal test on 54 unseen objects. Showing the animal to the grammar model helped in eight cases. It still missed every example of 射.
- Traced the only direct visual match for H15918 to a different word order on H30765.
- Found conflicting labels on three animal signs and measured their effect on the previous results. No reading was promoted.

[Study](docs/animal-context.md) · [Notebook 58](notebooks/58-animal-context.ipynb)

### Broader comparisons and unknown readings

- Added 98-way comparisons and a direct check on alternate written forms.
- Tested a drawing and grammar model on another 115 objects. It gained one correct first choice over drawing alone.
- Separated the catalogue gap on H31969, the disputed ritual on H5253 and the ambiguous animal on HD267 from discovery candidates.

[Study](docs/written-forms.md) · [Notebook 57](notebooks/57-written-forms.ipynb)

### One marker, two ways to measure progress

- Restored 㞢 in a controlled test of known words. First choices improved from 33 to 47 of 75.
- Repeated the comparison on four internal blocks. The frequent 于 accounted for 16 of 18 net gains. Other labels lost ground when each word counted equally.
- Kept the marker as a review aid. A separate experiment showed how agreement can hide a missing option.

[Study](docs/visible-marker.md) · [Notebook 56](notebooks/56-visible-marker.ipynb)

### Matching hidden words across independent passages

- Added a check for repeated drawings and joined fragments. This reduced the comparison groups by 124.
- Tested 507 more source groups with the model fixed. Combining text and grammar gave 27 correct first choices in 51 sets of eight. Text alone gave 19.
- Kept H22698 open. Only two of seven examples without the nearby royal formula individually favored 祭 (*jì*).

[Study](docs/eight-sources.md) · [Notebook 55](notebooks/55-eight-sources.ipynb)

### Matching drawings to Huayuanzhuang rubbings

- Flagged 31 likely shifts among 71 selected figures, including HD267 and HD142. Left the source index unchanged.
- Separated the animal forms on HD267 and reconnected the two pages of figure 63622 for inspection. Published the comparison counts without source images.
- Tested a hidden date or subject using only the following words. With comparisons from other groups, the system scored 157 of 182. It got 19 of 30 right without a match on the next word. No translation was promoted.

[Study](docs/picture-index.md) · [Notebook 54](notebooks/54-picture-index.ipynb)

### The boundary between a date and a command

- Compared known uses on 315 positions. With the immediate clue hidden the model ordered 21 of 22 pairs correctly and classified both sides correctly in 13.
- Flagged 440 image overlaps and linked potentially repeated evidence before counting support. Reused 81 of 96 requested pages.
- Added 13 reading comparisons and 11 reviews of empty labels. One false match was a broken edge. No new translation was accepted.

[Study](docs/dates-and-actions.md) · [Notebook 53](notebooks/53-dates-and-actions.ipynb)

### Unfamiliar signs and misplaced drawings

- Hid entire known spellings in 24 grammar runs. Eight uses raised correct broad categories from 15 to 30 of 97 in the combined panel. None of 19 movement, campaign and ritual spellings received the right category.
- Added a visual check for 46 Kyoto records. Eight fit a neighboring printed figure more closely. H33127 is a clear example.
- Kept the new guesses out of the translation rankings. A second print of the same object remains one source.

[Study](docs/unfamiliar-spellings.md) · [Notebook 52](notebooks/52-unfamiliar-spellings.ipynb)

### Checking a word across several inscriptions

- Added a search for other examples without supplying the sign label. The separate test rose from 208 to 346 correct first choices out of 1,079.
- Added an eight-source check that removes each source in turn. It accepted 130 queries and got the full group and word right on 113. None of the 289 rare queries passed.
- Compared the six-spoked sign with an early rubbing of H34622. Held H313 because eight images supplied only two neighboring role patterns.

[Study](docs/independent-comparisons.md) · [Notebook 51](notebooks/51-independent-comparisons.ipynb)

### Reading a sign in its sentence

- Added clause comparisons to the paired images. Recovered 280 of 509 unfamiliar known signs, up from 266. A separate test improved from 166 to 183 of 368.
- Flagged a probable boundary before 二告 (*èr gào*) on H14049. Kept the earlier reading visible and three disputed dates in the test scores.
- Replaced all comparison examples for two ritual passages. The images and grammar still disagree. The proposed translation stays open.

[Study](docs/clause-and-form.md) · [Notebook 50](notebooks/50-clause-and-form.ipynb) · [Measurements](results/V6-clause-and-form.json)

### Separating repeated names from new readings

- Withdrew “ride” on H22438. Every training example of 乘 followed 望. The reference inscriptions supply a personal name and the open mark has a different shape.
- Linked five record pairs for evaluation and withheld fifteen training positions. The updated grammar test recovered 351 of 1,259 known signs. The extra grammar cues alone accounted for a net gain of three and increased false alerts.
- Retained the earlier experiments as historical results. New word review now shows the two image views, conflicting predictions and the effect of hiding neighboring words.

[Study](docs/grammar-cues.md) · [Notebook 49](notebooks/49-grammar-cues.ipynb) · [Measurements](results/V6-grammar-cues.json)

### Checking a proposed reading on the same bone

- Flagged a visual conflict with 歲 (*suì*) on H32645. The unresolved form resembles marks on H32673 and H32742, yet the comparison with the indexed 歲 scored below all 167 known repeated pairs.
- Kept the earlier rare-word ranking policy. More training contexts raised first choices from 327 to 346 of 1,259 while reducing rare-word hits from 59 to 54 of 291.

[Study and limitations](docs/grammar-check.md) · [Notebook 48](notebooks/48-grammar-check.ipynb) · [Results](results/V6-grammar-check.json)


### Testing the words around a gap

- Added a grammar check that inserts each possible word and tests whether it helps recover nearby signs. On 291 rare known words, first choices improved from 40 to 59 correct.
- Withheld four confident guesses after removing familiar phrases. The reader now shows the images and the disagreement between models. No new translation qualified.

[Evidence and exceptions](docs/restoring-neighbors.md) · [Notebook 47](notebooks/47-restoring-neighbors.ipynb)

### A closer look at H32673

- Added surrounding images to the three leading comparisons. A broken edge on H23208 makes 暮 (*mù*, dusk) look closer to H32673 than the more complete example on H24348.
- Expanded the visual search to 972 spellings. The new review rule found 223 correct matches across 2,420 tests, up from 89. Both rules found just six correct matches in the 1,362 tests of unfamiliar forms.
- Kept the proposed translations open. The reader shows the results of hiding the correct answer alongside the ordinary recognition test.

[Research note](docs/image-rivals.md) · [Notebook 46](notebooks/46-image-rivals.ipynb)

### A reference can drive the result

- Expanded the reader to 128 comparisons. The New words list puts three unverified ordinary-word proposals first and separates earlier readings and possible names.
- Tested 374 spellings using three references each. Requiring first place after every reference removal and support from all three inputs gave 148 correct answers in 153 accepted cases. There were 918 cases with an answer available.
- Found that all three leading readings depend on one close comparison apiece. They remain open. No new translation passed verification.

[Research note](docs/combined-evidence.md) · [Notebook 45](notebooks/45-combined-evidence.ipynb)

### Rare signs and the direction of their strokes

- Added 17 comparisons and 12 revised summaries to the local reader. It now includes 114 passage checks.
- Tested three reference examples per sign on 112 withheld spellings. The paired search recovered 478 of 631 first choices. Three of four strict matches confused 佑 with 左.
- Found a weakness in reading joined signs. The learned cut improved ordinary adjacent pairs by 64 correct answers, but got only 19 of 102 labelled multi-character boxes right.
- Kept movement, hunting and animal-offering comparisons out of the verified translation count. The published interpretation on H10321 is marked as earlier work.

[Research note](docs/rare-signs.md) · [Notebook 44](notebooks/44-rare-signs.ipynb)

### A familiar numeral checks the model

- Added 24 paired comparisons across two reviews, bringing the reader to 97. H17238 now distinguishes an earlier knee-ailment proposal from suggestions made about other passages.
- Tested 29 hidden spellings. The six-model average ranked the right word first in 46 of 158 final queries. The strict rule kept just two, both correct.
- Showed that a change in the neighboring word can separate uses of 十 (*shí*, ten) even while its meaning stays the same. We kept four comparisons on hold and confirmed no new reading.

[Research note](docs/neighbor-control.md) · [Notebook 43](notebooks/43-neighbor-control.ipynb)

### Two dates on one bone

- Added a switch between the two readings of H30732. The layout supports placing 歲 (*suì*) under 丁卯 (*dīngmǎo*). The other sign remains open.
- Recovered ten assignments and lost one against a center-distance rule on 469 difficult pairs. The comparison starts with two known openings and two possible continuations.
- Kept 45 positions with earlier readings or unresolved evidence out of the discovery rankings. The active pool contains 275 positions on 247 plates. No new translation was confirmed.

[Research note](docs/two-dates.md) · [Notebook 42](notebooks/42-two-dates.ipynb)

### Reading an earlier print

- Separated finding a plate from seeing the disputed sign. Of 49 searchable known locations, 48 aligned correctly and 42 retained enough detail to inspect.
- Added eight historical views to the reader and reviewed 13 uses. Four already had published interpretations, two have competing readings and seven remain on hold. The next search starts with 320 positions on 285 plates. No new translation was confirmed.

[Research note](docs/earlier-prints.md) · [Notebook 41](notebooks/41-earlier-prints.ipynb)

### When the answer is missing

- Trained new text models without individual spellings and checked the substitutions against paired images. The first-choice rule recovered 81 of 432 known positions on the revised test. On 959 other positions it recovered 194 and left 765 open.
- Preserved the H15942 false match, added the earlier ram interpretation on H784 and separated two date and quantity readings from 御 (*yù*). The research list now covers 333 positions on 298 plates. No new translation was confirmed.

[Research note](docs/missing-answers.md) · [Notebook 40](notebooks/40-missing-answers.ipynb)

### When the outline matches

- Retrained the 宜 (*yí*) image check using its earlier errors. Across the same test panels, false matches fell from 93 to 7 out of 13,528 alternatives. Known examples recovered fell from 37 to 36 out of 47.
- Reduced false matches when the correct reference was missing from 14 to 2 on 905 additional examples. Kept the remaining errors in the results.
- Added 15 passage checks and separated two possible names from ordinary vocabulary. No new reading was confirmed. [Study](docs/when-outlines-match.md) · [Notebook 39](notebooks/39-when-outlines-match.ipynb)

### Independent examples

- Separated 50 positions on 35 plates from discovery review. The older pig hypothesis on HD267 now carries a reference to an earlier ewe reading.
- Tested when another passage helps the model. On 513 long lines without a repeated answer, adding another passage dropped correct first choices from 164 to 152.
- Repeated the rare-sign experiment across two new folds. Stress testing the balanced model cut false passes from 17 to 3 of 112 when the answer was removed. It also reduced correct acceptances from 34 to 15.
- Withheld the H5280 suggestion after testing all 165 sets of eight sources. [Study](docs/independent-examples.md) · [Notebook 38](notebooks/38-independent-examples.ipynb)

### The words around a gap

- Added an outward prediction test for the words on either side of a missing sign. Combining it with the original model recovered 494 more of 12,188 held-out positions. Balancing the fit across labels recovered 32 more of 841 rare signs.
- Tested repeated answers across eight source groups. The model could still select an incorrect substitute when the right spelling was missing.
- Separated the established weather use on H13132 from H35361. The reader now shows 26 comparison passages with 65 image pairs. No new translation was confirmed.

[Study](docs/words-around.md) · [Notebook 37](notebooks/37-words-around.ipynb) · [Counts](results/V6-words-around.json)

### Identical wording, different signs

- Preserved full neighboring labels and brought 406 gaps into review, up from 377. The new reader compares 19 passages and 42 image pairs.
- Recovered 434 of 475 known signs with competing answers in identical wording. Paired images alone gave 395.
- Traced two unstable results to one damaged reference. With the correct family unavailable, 58 false matches persisted across four runs. All three new agreements remain unconfirmed.

[Study](docs/same-words.md) · [Notebook 36](notebooks/36-same-words.ipynb) · [Counts](results/V6-same-words.json)

### A missing word before prayer

- Cut persistent false matches from 21 to 9 on 680 signs with the correct family removed. The new method retained 205 stable correct choices with the answer present, up from 182.
- Traced the nine remaining mistakes to 大 (*dà*) and 亦 (*yì*). The follow-up withheld 29 of 171 cases and still missed one accepted sign.
- Added 15 passage comparisons and five earlier prints to the local reader. H1439 remains open. The nearest image and the closest sentence disagree.

[Study](docs/prayer-check.md) · [Notebook 35](notebooks/35-prayer-check.ipynb) · [Counts](results/V6-prayer-check.json)

### Rain, dance and false splits

- Reduced false splits from 45 to 2 on 1,000 single signs. Requiring layout agreement kept 234 of the 293 correctly read pairs.
- Tested unfamiliar sound families on 948 known positions. Images and text together recovered 82 of the 168 positions with scarce test spellings. Context alone did better overall.
- Added 16 local passage comparisons. No rain-and-dance mark passed both checks. The reader separates the existing interpretation of H30031 from the image results.

[Study](docs/rain-check.md) · [Notebook 34](notebooks/34-rain-check.ipynb) · [Counts](results/V6-rain-check.json)

### Sound clues and earlier readings

- Tested context on 1,479 known spellings from held-out sources. With a sound family supplied, the primary model chose 1,385 correctly, compared with 1,278 for frequency. On 80 rare examples it reached 37.
- Withheld eight apparent 召 (*zhào*) matches after the images failed. Documented the earlier proposal of 麂 (*jǐ*, muntjac) on H10307 and added 13 local reader comparisons.
- [Study](docs/sound-clues.md) · [Notebook 33](notebooks/33-sound-clues.ipynb) · [Counts](results/V6-sound-clues.json)

### Keeping single signs intact

- Cut false splits from 70 to 2 on 5,214 additional single signs. The extra check also dropped four correct pairs among 342 double spellings.
- Added 12 local reader comparisons. H30940 is missing context, while H32673 has conflicting upper shapes. Neither supplies a new translation.
- [Study notes](docs/written-units.md) · [Notebook 32](notebooks/32-written-units.ipynb) · [Counts](results/V6-written-units.json)

### Testing an offering list against earlier prints

- Compared ten plates in the local reader. Both columns add up on H32090. A repeated pair on H32087 shows why numbers alone cannot identify an action.
- Located the two quantity lines and the command on H32107 in separate early figures. The reader now shows the corresponding positions.
- Kept all translation scores after the extra context reduced correct classifications from 855 to 850 out of 2,209.

[Study](docs/offering-lists.md) · [Notebook 31](notebooks/31-offering-lists.ipynb) · [Measurements](results/V6-offering-lists.json)

### Checking the source behind a reading

- Separated image evidence from text evidence. H32742 keeps its lookalike warning. Five image pairs remain in the group, with only one usable two-sided passage.
- Matched 866 of 896 drawings to the recorded rubbing in a three-way test. The strict cutoff still accepted 64 same-sign substitutions on those trials.
- Compared every four-source selection for 90 known signs. The result changed with the selection for 29 signs. The reader now identifies exclusions and distinguishes earlier readings from open proposals.

[Study notes](docs/source-coverage.md) · [Notebook 30](notebooks/30-source-coverage.ipynb) · [Measurements](results/V6-source-coverage.json)

### Replacing the closest image source

- Tested 11,480 known positions. Replacing the best image source left 474 correct joint matches from 42 sign groups. None of 363 rare positions passed.
- Traced the failures to individual sources. H32300 changed from 焚 to 赤. On H32718 the views disagreed on a second example of 門.
- Added nine comparisons to the reader. H32241 matches the same ritual group after replacement. Its Chinese equivalent remains open.
- Revised the earlier action comparison for 𠬝 and separated published readings from new proposals.

[Study notes](docs/source-agreement.md) · [Notebook 29](notebooks/29-source-agreement.ipynb) · [Measurements](results/V6-source-agreement.json)

### Form and context in unfamiliar signs

- Measured how a missing side mark affects a reading. The model identified 14 of 16 complete cattle signs and only one after cropping. The reader now compares both windows for H32318.
- Compared 531 held-out signs against 873 spellings. Adding the sentence gained 28 correct matches and lost 14. H32742 and H4493 now show ranks for each image and for the sentence.
- Corrected the missing-answer interpretation. Five of nine repeated alternatives were listed in the catalogue. Four remained after excluding them.
- Found that one ritual term still passed the grammar test when the right answer was absent. No new translation passed review.

[Study notes](docs/form-and-context.md) · [Notebook 28](notebooks/28-form-and-context.ipynb) · [Measurements](results/V6-form-and-context.json)

### When the correct reading is missing

- Tested 73 known spellings on 1,086 additional positions. After removing the correct labels, nine spellings still produced the same alternative in both images on eight or more source groups.
- Found that the strict score cutoff also blocked most good comparisons. Only one spelling still reached eight correct votes. The reader now shows how often each rule gives an answer alongside its accuracy.
- Added six revised passage translations, nine ranked examples with sources and a dictionary distinction between a published reading and an analogy. No new translation was confirmed.

[Study notes](docs/missing-labels.md) · [Notebook 27](notebooks/27-missing-labels.ipynb) · [Measurements](results/V6-missing-labels.json)

### Reading two characters in one sign

- Tested the model on 1,950 pairs of known neighbors and 252 joined entries. It recovered both labels in order for 1,547 neighboring pairs and 66 joined entries.
- Excluded a classifier that mistook 14 high-scoring livestock examples for joined writing. The new checks keep the count of visible parts separate from the proposed meaning.
- Identified prior work on H36003 and narrowed the H35903 comparison to three source groups with strong two-part matches. Neither case qualifies as a new translation.

[Study notes](docs/joined-signs.md) · [Notebook 26](notebooks/26-joined-signs.ipynb) · [Measurements](results/V6-joined-signs.json)

### Rare signs in passages with real gaps

- Added a separate test of 8,171 known positions from lines with unresolved signs. The joint model recovered 7,500. One extra rare answer came with 12 more incorrect rare guesses.
- Found that H35459 and H35536 repeat one sentence. Updating the comparison rule removed two apparent successes. H4493 remains unresolved between 宜 (*yí*), 燎 (*liáo*) and other possibilities.
- Reorganized the local reader around two research priorities, with a plate ranking for each proposed reading, paired images, context checks and documented findspots where available.

[Study notes](docs/rare-readings.md) · [Notebook 25](notebooks/25-rare-readings.ipynb) · [Measurements](results/V6-rare-readings.json)

### A year count mistaken for a ritual

- Revised 18 passage explanations, including the reading of 祀 (*sì*) on H35368 and the ending of the hunt on HD259. The local reader now shows the proposed parts of 19 images and adds warnings on 93 passages near uncertain edges.
- Tested how one ambiguous training label influenced the grammar model. The original model agreed with the editor on only nine of 39 known uses. A separate image test found 418 unanimous errors when the true response was missing.
- Checked the strongest recurring forecast against its sources. Twenty matching roles on 12 plates reduce to three groups. No new translation was accepted.

[Study notes](docs/meaning-checks.md) · [Notebook 24](notebooks/24-meaning-checks.ipynb) · [Results](results/V6-meaning-checks.json)

### Repeated references and unreliable training labels

- Changing which references were compared produced an exact-label mismatch in 199 of 256 allocations. On review, 292 of 325 mismatches involved 月 (*yuè*) and 夕 (*xī*), which the catalogue lists together. The number of actual errors in meaning is unknown.
- Retested 589 positions after excluding possible spelling overlaps. In a separate grammar test, removing training families with repeated wording reduced stable support for one ritual interpretation from 14 of 19 families to one.
- Separated likely dates and diviner positions from ritual and action labels. The new comparison on H9055 did not establish the meaning 前往 (*qiánwǎng*, to go).
- Added sign-level comparisons to the reader. Sixteen paraphrases now distinguish proposed readings from unresolved names and dates. No new translation was accepted.

[Study notes](docs/repeated-references.md) · [Notebook 23](notebooks/23-repeated-references.ipynb) · [Results](results/V6-repeated-references.json) · [Catalogue controls](results/V6-catalogue-controls.json)

### Evidence for a modern translation

- The reader distinguishes formula summaries and general notes from more specific interpretations. It keeps the original passage ranks and shows differing source numbers.
- The rare-label test now separates full signs from parts of a compound transcription. The grammar models recovered 4 of 975 rare whole signs. A frequency lookup recovered 14.
- With only different written forms available, image recovery dropped from 30 to 12 of the same 36 known labels on drawings, and from 25 to 4 on rubbings. The audit established no new translation.

[Research note](docs/reading-audit.md) · [Notebook 22](notebooks/22-reading-audit.ipynb) · [Results](results/V6-reading-audit.json)

### Eight bones per word

- Combined images and sentences placed 22 of 24 difficult known words first, up from 15 with images alone. Two passed every agreement check.
- The leading open group matched 畢 (*Bì*), a name already published on H33114. It stays out of the ordinary-word shortlist.
- The reader now includes 338 reviewed passages. It compares repeated dates, different recipients of the same command and a missing vessel label on H32216.
- A separate test found 46 mixed groups among 88 high-scoring image groupings. Suggested relatives still require a manual check.

[Research note](docs/eight-bones.md) · [Notebook 21](notebooks/21-eight-bones.ipynb) · [Per-word results](results/V6-eight-bones.json)

### A published reading changes the shortlist

- H32090 moved to earlier readings. A printed transcription uses 升 (*shēng*) in the corresponding passage. The ritual sense is still open.
- Eight frequent sign groups received a source review. None qualifies as a new ordinary word. The crossed vessel on H3140 remains an open comparison.
- Two more pairs of scans in the recent search count together. The 1,398 scans represent at most 1,306 source groups.
- The reader shows the extra line in the crossing alongside known signs and a broken edge that can fool the detector.

[Evidence and page references](docs/reading-review.md) · [Notebook 20](notebooks/20-testing-a-reading.ipynb) · [Measurements](results/V6-reading-review.json)

### Testing a possible word for division

- The original **New words** comparison tested two side strokes of 分 (*fēn*, divide) on H32090. The later source review above supersedes its discovery status.
- **Reader and rankings** add 14 passage reviews for a total of 35. Compare H32670 with HD480 to see the difference between one count and several explicit shares.
- **Known signs** give 109 correct modern spellings out of 273, up from 101. The uncertainty interval includes no change. On a separate test, only four of 19 matches repeated across six source families were correct.
- **Further comparisons** show where the upper strokes on H35903 differ from 寧 (*níng*) and why two signs on H17248 should stay separate.

[Study](docs/V6.md) · [Notebook 19](notebooks/19-distinguishing-strokes.ipynb) · [Measurements](results/V6.json)

The [full guide](docs/patch-guide.md#v5) includes the last four V5 updates on source checks, offering lists, compound recognition and the knot on H30431.

## V5.11 · Testing the evidence for each sign

### V5.11.7 · A six-rayed mark above a box

- **New words** compares H32742 with H30937 and H30981. On the latter two, the catalogue treats the parts separately. Each comparison keeps the original reading visible.
- **Reader** locates nine lower boxes in eleven examples. The whole shape suggests 暮 (*mù*, dusk). The context suggests an offering. The modern word stays open.
- **Rankings** compares 1,293 known passages. Adding grammar improved recognition on 137 and worsened it on 35. The main translation scores stay unchanged.
- **Progress** shows the 109 additional correct first choices on 6,436 known signs. Rare signs lost four. On the separate test of 41 words excluded from training, the combined search ranked 25 first.

[Notebook 18](notebooks/18-lower-enclosures.ipynb) · [Study](docs/V5-Patch-75.md) · [Results](results/V5-Patch-75.json)

### V5.11.6 · Reading a detached stroke

- **New words** compares H32508 with H32113. The same extra stroke appears in both rubbings. 八 (*bā*, eight) was the nearest candidate, but it also led in 3,041 comparisons where the right answer was missing. The word stays open.
- **Reader** shows the original detector box, the drawing-guided crop and the catalogue position. A dedicated rubbing model picked the correct repeat in 954 of 1,024 same-plate comparisons.
- **Rankings** adds 703 known passages scored by recognition and 66 with a supported component. The translation scores stay intact.
- **Progress** shows 378 more correct first choices on 26,111 known signs, including a loss of seven on unfamiliar forms. The last adjustment added eight over the intermediate model.

[Notebook 17](notebooks/17-rubbing-components.ipynb) · [Study](docs/V5-Patch-74.md) · [Results](results/V5-Patch-74.json)

### V5.11.5 · Learning without the right word

- **New words** shows how many families agree on an answer across drawings, rubbings and text at the decision cutoff. Five was the highest count in this trial. The minimum remains eight.
- **Reader** adds 89 source comparisons. Search JH-04 for a photograph and drawing that disagree on orientation. Search SMB-140641 to compare standard and ultraviolet light.
- **Rankings and Dictionary** link 162 errors to the original signs in 154 passages. Nine entries explain ritual expressions and ancestral names. All 17,150 passages retain their previous ranks.
- **Progress** compares two ways of withholding known words. The trial made 58 more high-scoring mistakes when words disappeared from training. No new word or translation passed.

[Notebook 16](notebooks/16-missing-words.ipynb) · [Study](docs/V5-Patch-73.md) · [Results](results/V5-Patch-73.json)

### V5.11.4 · Checking whole signs and the role of a missing word

- **Reader** puts the word meaning and bilingual translation before the study notes. On wide screens the rubbing and drawing stay in view. Search MEN412 to inspect the outline match that failed and the match supported by the interior marks.
- **New words** shows five high scores for an offering on five families. Their shared formula supplies only one kind of context. The sign remains outside the confirmed list.
- **Rankings and Dictionary** link selected positions to lookalikes, additional source photographs and day-pair tests. Translation ranks remain unchanged.
- **Progress** shows more correct first choices alongside more confident errors. The order trial recovered 18 links on 883 plates. A separate test of the rubbing-only model favored the previous system.

[Notebook 15](notebooks/15-whole-signs.ipynb) · [Study](docs/V5-Patch-72.md) · [Results](results/V5-Patch-72.json)

### V5.11.3 · Recovering known words and leaving unknowns open

- **New words** shows a blank when the candidate list offers little support. Compare 18 selected pairs of drawings and rubbings from the wider search.
- **Reader** adds 343 catalogue entries and more lines on 264 others. Compare a rubbing and photograph of Kyoto B0824, or inspect a conflicting caption on sheet 249.
- **Rankings and Dictionary** trace confident errors back to individual positions. A month and evening example shows how 29 families can favor the wrong word.
- **Progress** separates first-place recovery from the decision to select a word. On 60 unfamiliar forms, first place rose from 41 to 45 and top-three recovery fell from 52 to 51. No new reading passed the full test.

[Notebook 14](notebooks/14-missing-answers.ipynb) · [Study](docs/V5-Patch-71.md) · [Results](results/V5-Patch-71.json)

### V5.11.2 · Testing a wider vocabulary

- **New words** shows a candidate’s place on the shortlist and among the 219 model choices. Open the 360-choice comparison to see which readings moved. No proposed word reached eight independent confirmations.
- **Reader and Rankings** now link eight wrong sign matches, ten corrected positions and 32 proposed passage-end links to the exact signs. Matching neighbors are highlighted. The existing translation scores and automatic paths stay in place.
- **Dictionary** adds 868 paired examples across 141 extra labels. Each label shows one example per source family. Six labels still lack a verified modern pronunciation.
- **Progress** shows a tradeoff. The larger model recovered 52 of 67 answers the previous inventory lacked. On 60 unfamiliar forms it scored 41, against the previous 44.

[Notebook 13](notebooks/13-wider-vocabulary.ipynb) · [Study](docs/V5-Patch-70.md) · [Results](results/V5-Patch-70.json)

### V5.11.1 · Weighing the evidence for each sign

- **Reader.** Inspect the exact rubbing and drawing for a selected sign. Search within a plate, follow a mistaken jump between passages and trace 1,218 earlier notes to their original positions.
- **New words.** Compare the evidence for a candidate on every family, including failures. The three larger tests span 12, 9 and 8 families. The enclosed form has only two. No reading advanced to confirmed status.
- **Models.** Letting the image weights vary recovered 44 of 60 unfamiliar forms, up from 43. The ordinary word subset fell from 10 to 9. A separate check exposed a confident false match across 31 families.
- **Sources.** Inspect 100 additional photographs in 48 museum groups. Repeated views count together. The originals stay local.

[Notebook 12](notebooks/12-weighing-evidence.ipynb) · [Study](docs/V5-Patch-69.md) · [Results](results/V5-Patch-69.json)

## V5.10 · Searching for modern words in longer inscriptions

### V5.10.9 · Context clues and missing answers

**Reader** adds a side-by-side view of a museum photograph, a drawing and a rubbing where all three exist. Fifteen archive plates have comparisons. Search covers all 695 Cambridge catalogue records, with 120 marked as small previews only.

**New words** shows conflicts between broader image and language tests. None of 21 open forms passed. The four existing comparisons remain provisional.

**Progress** traces an apparent gain to two common words. The marker model recovered 64 of 227 hidden neighbors, up from 49. Excluding those two words, it lost two first choices. A separate check exposed a false match across 15 families when the right answer was missing.

[Notebook 11](notebooks/11-context-controls.ipynb) · [Study](docs/V5-Patch-68.md) · [Results](results/V5-Patch-68.json)

### V5.10.8 · Repeated signs and independent sources

**New words** shows the effect of grouping repeated language. For the forecast sign, 32 usable positions on 22 numbered plates give six comparison groups. H35703 now has a side-by-side view of the column change, with three examples that challenge a simple boundary rule.

**Reader and Dictionary** add 1,196 catalogue search keys and compare the label before 占曰 (*zhān yuē*) on 20 plates. The reader distinguishes the archive label from an edited reading. No sign was automatically relabeled.

**Progress** shows a transcription conflict at 51 positions. Notebook 10 reproduces the grouping counts and the check on vertical movement. Four word comparisons remain open.

[Worked notebook](notebooks/10-source-dependence.ipynb) · [Study](docs/V5-Patch-67.md) · [Results](results/V5-Patch-67.json)

### V5.10.7 · A misleading neighbor

**New words** follows all 54 catalogue marks in the group beside 王 (*wáng*, king). Twelve examples repeat one short sequence. They reduce to ten family groups, and two of the new images remain too faint for shape evidence.

**Reader** adds a searchable Cambridge photo collection, close-ups of reviewed writing and a historical rubbing atlas. Source images stay separate from the counts used to support a word.

**Progress** shows the cost of trusting a familiar phrase. The grammar model guessed 夢 (*mèng*, dream) 54 times after 王 on known signs. It was wrong 52 times. In a separate test, the combined model named 42 of 60 unfamiliar written forms correctly. Its strict rule accepted none.

[Worked notebook](notebooks/09-neighbor-transfer.ipynb) · [Study](docs/V5-Patch-66.md) · [Results](results/V5-Patch-66.json)

### V5.10.6 · Two forms beside the king

**New words** lets you compare the forms together, separately or with a disputed plate removed. Nine instances of 王◇叀吉 (*wáng ◇ huì jí*) reduce to seven independent family groups. Neither form has a confirmed reading.

**Reader** links selected signs to full photographs, alternate rubbings and a reconstruction joining two plate records. A new source view of the same object adds no extra vote.

**Progress** separates two tests. On 68 additional known forms, the model placed 58 labels first. It also proposed 12 pairs of matching forms, of which two were wrong. The follow-up holds the images fixed and restores neighboring words.

[Worked notebook](notebooks/08-variant-pairs.ipynb) · [Study](docs/V5-Patch-65.md) · [Pair tests](results/V5-Patch-65.json) · [Context tests](results/V5-Patch-65-context.json)

### V5.10.5 · A higher bar for new readings

**New words** now shows which families support each candidate by shape, by context and by both together. The strongest overlap belongs to 至 (*zhì*, reach) on three of five families. We require at least eight usable families. No new word passed.

**Reader** adds numbered signs in catalogue order and a guide to neighboring passages. **Rankings** can isolate longer passages and multi-passage bones. **Dictionary** links definitions to examples with pinyin. **Progress** compares four gallery sizes and shows the error that persisted on nine families.

[Worked notebook](notebooks/07-independent-evidence.ipynb) · [Study](docs/V5-Patch-64.md) · [Measurements](results/V5-Patch-64.json)

### V5.10.4 · A known mistake helps rule out a tempting guess

**Six of seven** comparison families favored 歲 (*suì*) for a gap on H32397. The same six votes produced a wrong answer on H32378. On 15 other families, the disputed form stands immediately before 歲. We kept the gaps open.

**Progress** shows the image pairs behind the check. **New words** lists the leading Chinese comparison with pinyin and explains why each reading remains open. A link to an expanded comparison now reopens the selected candidate.

[Worked notebook](notebooks/06-testing-a-reading.ipynb) · [Study](docs/V5-Patch-63.md) · [Measurements](results/V5-Patch-63.json)

### V5.10.3 · Testing a proposed reading on other bones

**New words** now shows the rubbings and drawings behind each comparison. Choose a candidate to inspect three other bone families. **Reader** links directly to the passage’s place in **Rankings**. **Progress** shows the limits of the new comparison.

On 621 eligible known signs written in unfamiliar forms, adding context raised correct first choices from **372 to 444**. Set aside three influential labels and the count fell from **139 to 135**. On H471 the leading match changed when the model could no longer see 其 (*qí*). The enclosed sign remains open.

[Worked notebook](notebooks/05-comparing-characters.ipynb) · [Study](docs/V5-Patch-62.md) · [Measurements](results/V5-Patch-62.json)

### V5.10.2 · Ranked candidates and a simpler reader

**New words** opens directly on a sign, its two images and the ranked Chinese candidates. Search plates in **Reader**, compare whole passages in **Rankings** and look up phrases in **Dictionary**. **Progress** shows the test counts behind the graphs. **Patch notes** keeps the history in one place.

On H471, the whole sign resembles **牢** (*láo*, a livestock offering). The same bone also contains a familiar form of 牢 with a different center. Only one of three independent rubbings supports the proposed inner shape. The reading stays open. [Case study](docs/V5-Patch-61.md) · [Four Jupyter notebooks](notebooks/README.md)

### V5.10.1 · Longer passages and hidden words

With labeled references at lookup, shape and context recovered **163 of 202** withheld-word positions, compared with 145 for shape alone. On ordinary words in held-out long passages, the short model led 399 to 398. Four passage ranks received a penalty for potentially detached notes. [Study](docs/V5-Patch-60.md) · [Measurements](results/V5-Patch-60.json)

## V5.9 · Testing word readings against the original images

### V5.9.1 · Matching each rubbing to its drawing

Swapping a rubbing for a different occurrence of the same character exposed misleading image pairs. The strict test answered **363 of 34,658** known positions correctly and left the rest open. [Study](docs/V5-Patch-59.md) · [Measurements](results/V5-Patch-59.json)

## V5.8 · Chinese readings for recurring signs

### V5.8.8 · Did the king predict pigs or trouble?

**“Go net pigs?”** A proposed join puts the same woven sign on both sides of a pig. Without the other hunting verbs the grammar model recovered 逐 (*zhú*, pursue) on three comparison bones. Hiding the pig dropped that to zero. The first net may name the action. The second may start another phrase.

The forecast is still open. Compare “there will be pigs” with “there will be trouble” on H10730. Switch between the joined strip and the original fragment, hide words and inspect 60 passages and 26 new phrase entries. Search results now open the edition they describe. [Read the study](docs/V5-Patch-58.md) · [Check the measurements](results/V5-Patch-58.json)

### V5.8.7 · Did the king dream of killing ten hares or setting ten traps?

One archive code points to different characters in a dream and in a hunt. The drawing on H17391 resembles **兔** (*tù*, hare), but the king may have dreamed of setting ten traps. Both views of the sign after capture on H20732 favor **兕** (*sì*). The number taken remains open.

An independent set of numbered images supports a possible graphic transcription **㭉** (*huá*) at six of seven positions. Its word is still uncertain. The reader adds 41 passage drafts and 19 dictionary entries. The new image model recovers 1,022 more known positions on the same test. [Read the study](docs/V5-Patch-57.md) · [Check the measurements](results/V5-Patch-57.json)

### V5.8.6 · Did the prince dream of his own image or of recovery?

Three copies on one bone give a clearer picture of a disputed sign. On HD124 the upper strokes resemble one branch of **彗** (*huì*) in two drawings. The rubbings disagree. The reader lets you compare this proposal with **狀** (*zhuàng*, appearance) or leave that part of the dream open.

A separate, published restoration of **目** (*mù*, eye) survives changes to the crop. The 32 passage drafts and 28 new phrases bring the local dictionary to 1,001 entries. The full collection search finds 54 leads with labelled counterparts. [Read the study](docs/V5-Patch-56.md) · [Check the measurements](results/V5-Patch-56.json)

### V5.8.5 · Whom did the king dream of? Testing 妻 and 敏 on H17382

The king dreamed of … whom? A likely copy made **妻** (*qī*, wife) look more certain than it is on H17382. Compare the alternative **敏** (*mǐn*) and a weather use of the same wife-shaped graph on H10145. The reader lets you remove the copy and change the words visible to the model.

With all labels hidden, grammar improved exact readings from 334 to 381 of 576 known passages. The reader adds 50 drafts and 35 phrases. The last word on H17382 is still missing. [Read the study](docs/V5-Patch-55.md) · [Check the measurements](results/V5-Patch-55.json)

### V5.8.4 · A drum beside a sickness sign. What happened to Fu Hao?

A wide mark above 延 (*yán*) may refer to **疾** (*jí*, illness) on H17391. The picture has two recognizable parts. The exact word is unresolved. Compare an earlier scholarly proposal with the model’s first guess of 艱 (*jiān*, hardship) and try all seven ways of dividing the image.

The reader adds 43 passages and 28 phrases. Checking how each candidate explains its neighbors improved first choices from 149 to 158 of 341 recurring known signs. An attempted reading of 三 (*sān*, three) before dogs failed a separate check. [Read the study](docs/V5-Patch-54.md) · [Check the measurements](results/V5-Patch-54.json)

### V5.8.3 · One name in three forms. Who comes before 羌甲?

On H35589 a likely reading is **甲午彡戔甲** (*Jiǎ wǔ shān Jiān Jiǎ*), a rite for Jian Jia on Jiawu. A different name, 羌甲 (*Qiāng Jiǎ*), follows ten days later. The calendar supports the same sequence on H35656 and H35657. This recovers a known name.

The reader adds 41 passage translations, 38 phrases, an image alignment slider and a half-turn comparison. A new detector found **102 of 129** names ending in 甲 (*jiǎ*). The complete name was correct in 95. Two apparent witnesses overlapped. Removing one from grammar training moved 戔 from first to fourth on the other image. [Read the study](docs/V5-Patch-53.md) · [Check the measurements](results/V5-Patch-53.json)

### V5.8.2 · A prayer for rain and two offerings. Does the curved sign match 求?

The model matched two curves on H14358 with **求** (*qiú*). A published plate shows the same reading. Whether the sign refers to an individual, a group or an action remains open.

H30391 has a clearer translation. **禱侑于帝五臣，有大雨？** (*Dǎo yòu yú Dì wǔ chén, yǒu dà yǔ?*) asks if prayers and offerings to Di’s five ministers will bring heavy rain. The broken opening stays blank.

Combining both images with grammar recovered **3,593 of 3,851** known positions with 56 choices. When the true label was missing, 51 of 740 predictions still crossed the high-score threshold. There are 43 passage drafts and 45 new phrases. [Read the study](docs/V5-Patch-52.md) · [Check the measurements](results/V5-Patch-52.json)

### V5.8.1 · Who served the king, and what did they bring?

H1742 may ask about burning three young animals on the coming Guǐhài day. Compare **豰** (*bó*) with 南 (*nán*), and **吳** (*Wú*) with the named shapes closest to a recurring participant. The reader also shows three verbs for the king’s business.

On two specific pairs of characters, adding language to the images raised the score from 2,199 to **2,348 of 2,608**. The reader adds 51 passage drafts and 40 phrases. The species and the name remain open. [Read the study](docs/V5-Patch-51.md) · [Check the measurements](results/V5-Patch-51.json)

## V5.7 · Disputed readings across inscriptions

### V5.7.9 · What comes before the offering?

Three prayer clauses on HD142 repeat a sign before the offering to Ancestor Yi. Try **升** (*shēng*) for an ascent or **礿** (*yuè*) for a separate rite. The word remains disputed.

The image and context model got **863 of 944** known signs right. In a separate check, it matched 20 unlabelled positions to one catalogue group. The reader adds 42 passage drafts and 39 phrases, with two possible column orders on H32199. [Read the study](docs/V5-Patch-50.md) · [Check the measurements](results/V5-Patch-50.json)

### V5.7.8 · A possible word for a royal offering

A comparison between H35438 and H22622 suggests a word to test, **磔** (*zhé*, divide a sacrificial victim). The two images and the reference sources disagree about the right side of the sign. The exact action stays open.

The reader now separates that proposal from the name **武乙** (*Wǔ Yǐ*) recovered on H35440 and the interpretation of **衣** (*yī*) as a collective rite. Switch the position of the disputed sign and the grammar model changes its answer. [Read the study](docs/V5-Patch-49.md) · [Check the measurements](results/V5-Patch-49.json)

### V5.7.7 · Will Zi Shang recover?

The drawing model found a shape like 求 (*qiú*) inside a sign in two closely related questions about Zi Shang. Three more records place that form beside the word for illness. The reader lets you compare **瘳** (*chōu*, recover) with **咎** (*jiù*, suffer harm) or leave the sign blank.

A test of paired questions found one exception in 18 close comparisons. A competing transcription affects the key example on H6016. The 21 new passage readings keep the disagreement visible. [Read the study](docs/V5-Patch-48.md) · [Check the measurements](results/V5-Patch-48.json)

### V5.7.6 · A raised dish and the grain from Ding

**What did Ding supply?** The proposed reading 登自丁黍 (*dēng zì Dīng shǔ*) on HD416 means “present millet from Ding.” Five drawings on three shells led the component search. The proposed character matches an existing published reading.

The local reader shows what happens if you read the two boxes on H30988 as a single sign. A new comparison reveals which strokes the visual model finds on the rubbing, alongside the original. Removing just two reference drawings changed all four first-place character matches. [Read the study](docs/V5-Patch-47.md) · [Check the measurements](results/V5-Patch-47.json)

### V5.7.5 · A name recovered and four animals in dispute

**A name under a bird.** The reading 王亥 (*Wáng Hài*) for H30447 matched a published transcription. Try the three-cattle proposal beside a separate five-cattle line. Compare the full name with a damaged example on H32088.

The reader now lets you switch between four pigs and four dogs on that fragment. All six models chose 豕 (*shǐ*, pig), but a harder test confused many dogs with pigs. The original 犬 (*quǎn*, dog) remains available. [Read the study](docs/V5-Patch-46.md) · [Check the measurements](results/V5-Patch-46.json)

### V5.7.4 · Who would muster three thousand people?

**One word, three translations.** Try mustering, dispatching or selecting 3,000 people on H7344. An image comparison favours 眉 (*méi*) and 湄 (*méi*), while the closest sentence uses 登 (*dēng*). A similar sign after 多 (*duō*) may name a group. Compare 奄 (*Yǎn*) with 湄 (*Méi*).

The reader now connects 614 positions in 112 cases to 615 dictionary entries. A separate test found the expected lower part in 21 of 30 known characters. The proposed readings remain open. [Read the study](docs/V5-Patch-45.md) · [Check the measurements](results/V5-Patch-45.json)

### V5.7.3 · A rite for Sī Yú and a harvest question

**How many ancestors?** A single stroke changes 二示 (*èr shì*, two ancestral powers) to 三示 (*sān shì*, three). The new comparison favours three on H30381 but changes with the crop. The reader lets you try both readings on the original images.

The signs before the count and before 司魚 (*Sī Yú*) resemble 束 (*shù*). The name of the rite remains open. Compare a different form with a proposed harvest announcement on HD371. The reader now covers 507 positions and 581 dictionary phrases. [Read the study](docs/V5-Patch-44.md) · [Check the measurements](results/V5-Patch-44.json)

### V5.7.2 · Jade gifts and the sign beside a hand

**What would they give Dīng?** A hand next to a small grid on HD198 matched another gift to Lady Hao. The model suggested 琡 (*chù*), a kind of ceremonial jade, before we checked the editions. Chén Jiàn had already linked these forms. The word remains a proposal.

Try 厚 (*hòu*, thick) and 玗 (*yú*, a kind of stone) in the same sentence. The reader now compares 427 positions and includes 551 dictionary entries. [Read the study](docs/V5-Patch-43.md) · [Check the measurements](results/V5-Patch-43.json)

### V5.7.1 · Two readings for a sign in the deer hunts

**Where did the hunt begin, or what did the hunters cut?** The drawings of two unnamed signs found each other before we consulted the published readings. Switch between 所 (*suǒ*, place) and 刊 (*kān*, cut) in the reader. In another sentence, the image suggests 鹿 (*lù*, deer) where one transcription supplies 擒 (*qín*, capture).

On the same 816 multi-passage records, using the rubbing alone recovered 17 additional complete passages. The model crossed between questions 63 fewer times but introduced 85 extra splits. The reader keeps the reviewed boundaries. [Read the study](docs/V5-Patch-42.md) · [Check the measurements](results/V5-Patch-42.json)

## V5.6 · Matching signs to Chinese characters

### V5.6.9 · Two ways to write recovery on HD241 and HD467

**If Qiāng recovers, it will be today.** An image search linked an empty catalogue entry on HD241 to 瘥 (*chài*) in a shoulder question. A published edition reads 瘳 (*chōu*). Both suggest recovery. The reader lets you switch spellings and see the original gap.

Added 16 passage drafts and 20 dictionary entries. On 818 multi-passage records, using drawings with the rubbings recovered 81 more complete passages. The model still joined the shoulder question to archery by mistake. [Read the study](docs/V5-Patch-41.md) · [Check the measurements](results/V5-Patch-41.json)

### V5.6.8 · How a foot beside a road gives 延 on HD264

**Will the illness last?** The model matched the two parts of a sign on HD264 to 延 (*yán*, continue). Compare the surviving form, a restored parallel and the harder travel question on H32727.

The reader now includes 20 more passage drafts and 484 dictionary entries. Supplying both images helped recover 1,537 complete sequences from 1,737 held-out lines with known boundaries. [Read the study](docs/V5-Patch-40.md) · [Check the measurements](results/V5-Patch-40.json)

### V5.6.7 · The dark horse and a disputed verb on HD191

**Will the dark horse stumble?** Six questions on one shell share the same final sign. Three drawings clearly separate a foot, a hand and a side stroke. The comparison now shows why Schwartz proposed 躓 (*zhì*, stumble) and why the model also considered 震 and 䟴 (*zhèn*).

The reader separates two rows on H4077, adds 17 passage drafts and brings the phrase dictionary to 463 entries. The ancient word remains uncertain. [Read the study](docs/V5-Patch-39.md) · [Check the measurements](results/V5-Patch-39.json)

### V5.6.6 · A missing rain sign and the hand above the stand

**What comes after “day”?** The image search found 雨 (*yǔ*, rain) below 日 (*rì*) on HD180. A published reading confirms the weather question. The other two rain suggestions outside the catalogue boxes look like surface damage.

**Two catalogue labels are under review.** The signs before aromatic ale on HD243 and HD142 both resemble 祐 (*yòu*). The verb 侑 (*yòu*, present an offering) is one possibility. The reader adds 27 drafts and keeps three uncertain prayer subjects open. [Read the study](docs/V5-Patch-38.md) · [Check the measurements](results/V5-Patch-38.json)

### V5.6.5 · Tracking Lord Jin across ten bones

**A request for millet contains two different signs pronounced *jīn*.** The name 子金 (*Zǐ Jīn*, Lord Jin) and 今日 (*jīn rì*, today) occur in one question. Compare the extra lower element of the name with the simpler 今.

**HD419 stays open.** 金 ranks first on 13 of 14 candidates across ten objects. All eight labelled drawings come from one series. HD419 falls from second to 130th when five close drawings are removed. The reader adds 20 drafts and separates reviewed phrases from exact catalogue matches. [Read the study](docs/V5-Patch-37.md) · [Check the measurements](results/V5-Patch-37.json)

### V5.6.4 · Three ancestors and a food offering

**H35749 names three recipients.** A reading of the third inscription pairs 祭 (*jì*) with 陽甲 (*Yáng Jiǎ*), a food offering with 羌甲 (*Qiāng Jiǎ*) and 協 (*xié*) with 戔甲 (*Jiān Jiǎ*). The reader now shows how a cross can complete a name inside one box or in the next box.

**The H22698 test depends on the reference drawings.** The large index puts the proposed 𩛥 (*zài*) first. It falls to 39th when only explicitly numbered drawings remain. The update adds 22 passage drafts, 12 phrases and a check for duplicate references. [Read the study](docs/V5-Patch-36.md) · [Check the measurements](results/V5-Patch-36.json)

### V5.6.3 · Dance titles, linked figures and two readings of 羌

**HD280 has two different puzzles.** The first sign resembles 娻 (*dōng* or *dòng*) with an extra foot. The second resembles 𭑈 on the drawing and 並 (*bìng*) on the rubbing. A broken line on HD293 may ask which dance should come first. The drawing reconstructs part of the sign.

**Two gaps now read 羌 (*Qiāng*).** One counts five people. The other could name a student or a performance. The reader adds aligned views, 18 revised drafts and ten phrases. [Read the study](docs/V5-Patch-35.md) · [Check the measurements](results/V5-Patch-35.json)

### V5.6.2 · A prayer, a date and a disputed ritual

**H14874 now has a readable question.** 禱于九示 (*dǎo yú jiǔ shì*) asks about praying to nine royal ancestors. On HD446, 丙 (*bǐng*) dates an invitation. These are recoveries of known words.

**A test of the ritual name.** With the repeated formula removed from training, the image specialists still chose 𫩀 at six gaps on five linked sources. Another reference collection favors 𠭥. The sound and the procedure remain open.

**In the reader** compare the new drafts with 25 earlier passages, look up 12 additional phrases and inspect 67 sign positions. [Read the study](docs/V5-Patch-34.md) · [Check the measurements](results/V5-Patch-34.json)

### V5.6.1 · Which character fits?

**A written form for the rite on H575.** A concordance preserves 𰒮 in paired proposals for 黃奭 (*Huáng Shì*). A similar form appears before 大甲 (*Dà Jiǎ*) on H1448. The rite’s name and pronunciation remain open.

**In the local reader** you can compare 41 positions on 36 objects. Each entry pairs a rubbing and drawing with the closest written form, competing readings and a translation. The ranking separates documented examples from proposals and open questions.

**On known signs** the first choice improved from 346 to 360 out of 518 after adding context. The method fixed 19 readings and lost five. None of the 41 reviewed positions cleared the general automatic threshold.

[Read the study](docs/V5-Patch-33.md) · [Measurements](results/V5-Patch-33.json)

## V5.5 · Similar shapes with different meanings

### V5.5.4 · A date and a rite on the same line

H177 has two similar signs with different roles. The first completes a day name. The second concerns a protective rite. A separate comparison on H31137 favors ten animals beside a proposal for three.

The local reader adds 23 comparisons and 64 draft translations. A proposed direction change lost two readings on a separate panel, so the order stays the same.

[Read the study](docs/V5-Patch-32.md) · [Measurements](results/V5-Patch-32.json)

### V5.5.3 · A feast or a group of people?

On HD391 the model found three examples of one disputed sign among 85 boxes. A wider search put the missing fourth in fifth place. The sign could name an occasion or a group of people. Its meaning is still open.

- **Follow the mark across bones.** Compare 53 positions on 43 records and inspect the words on either side. The reader groups related records and sets aside one isolated mark.
- **Check a close call on HD181.** The model distinguished “new” from “millet” in 38 of 39 known examples. On the disputed image, changing the reference set could reverse the result.
- **Inspect reading order on 2,299 rubbings.** A reversal helped on HD39 and spoiled a sequence on H10677. The original order stays available. The dictionary reaches 353 entries.

[Read the study](docs/V5-Patch-31.md) · [Measurements](results/V5-Patch-31.json)

### V5.5.2 · Tonight or this month?

On H12538, a rain question contains two crescent marks. The first means “tonight” with 今 (*jīn*). The second follows three and dates the question to the third month.

- **Compare two signs on one bone.** Select either crescent on 11 bones. Nine have both readings in the comparison source. Two have a gap.
- **See where a number changes the translation.** On 20 difficult examples the model inferred the right kind of preceding word only ten times. With the preceding image supplied, it read 19 numbers correctly.
- **Inspect 1,519 rubbings.** On 555 held-out pages the new labels recovered nine exact sequences and lost one. A separate order trial introduced five extra splits. We kept the existing order.
- **Look up 345 phrases.** Sixteen new expressions and ten revised entries link to the images and show the difference between a catalogue match and a reviewed reading.
- **Review 14 ranked cases.** The reader includes Traditional Chinese, pinyin and English for 28 passages. The mark after seven pigs on H22356 remains open.

[Full study](docs/V5-Patch-30.md) · [Data](results/V5-Patch-30.json) · *Published 22 December 2026*

### V5.5.1 · A familiar name in an unfamiliar hand

On H16769 two passages ask about the coming ten days. They use the same formula, but the marks in the name position look different. The reader now shows why we left one name open.

- **Compare names across bones.** All 22 marks in the complete formula resembled their own group more closely than the best of twelve known names. A shared spelling remains unconfirmed.
- **Check a count.** Three uprights support thirty in three disputed records. Compare the readings, the earlier translations and an example where a fragment edge fooled the counter.
- **Read shortened questions.** The model recognized the action in both long questions and missed all four short endings.
- **Review 11 cases.** Open 26 passage notes with images, Traditional Chinese, pinyin and English. The revised model recovered 347 more first choices on known signs. Whole-rubbing order stays unchanged.

[Full study](docs/V5-Patch-29.md) · [Data](results/V5-Patch-29.json) · *Published 22 December 2026*

## Earlier updates

Expand a group to see its milestones, or jump to each patch in the detailed guide.

[V5](docs/patch-guide.md#v5) · [V4](docs/patch-guide.md#v4) · [V3](docs/patch-guide.md#v3) · [V2](docs/patch-guide.md#v2) · [V1](docs/patch-guide.md#v1)

<details>
<summary><strong>V5.4 · Testing readings across bones</strong></summary>

### V5.4.6 · One shape, four different questions

Both models ranked 同 (*tóng*) first for the gap after “burn” on H32296. A published reading of the same bone supports the match. What the word refers to remains open.

- **Compare four contexts.** A burning rite, a gathering, a possible personal name and a fragment show why similar shapes can call for different translations.
- **Trace five readings on HD467.** Switch between the rubbing and drawing to see how one short negative changes the decision recorded by the diviner.
- **Inspect ten ranked cases.** Fifteen translations now include the earlier draft and evidence. Two disagreements with the catalogue match a published edition.
- **Check the weak spot.** Context added 457 correct first choices overall but lost 15 for the sparsest spellings. Both methods missed the standard for automatic transfer.

[Full study](docs/V5-Patch-28.md) · [Data](results/V5-Patch-28.json) · *Published 22 December 2026*

### V5.4.5 · A possible hunting rite and 964 whole rubbings

What could the king offer to Ancestor Jiǎ? Five parallel questions narrow the role of a recurring sign. They leave room for several different rites.

- **Compare whole rubbings.** The local reader shows each original, the predicted signs and the reading order. Revising words alone raised fully matched passages from 303 to 338. You can inspect the 48 gains and the 13 losses.
- **Follow one sign across 16 objects.** A possible rite involving game has published precedents. The reader keeps the sign open and explains where the hunting interpretation breaks down.
- **Compare 13 ranked cases.** On one rubbing, a change from “this evening” to “this month” matches the catalogue but conflicts with a second transcription.

[Full study](docs/V5-Patch-27.md) · [Data](results/V5-Patch-27.json) · *Published 22 December 2026*

### V5.4.4 · Arrival, offerings and disputed endings

A visitor may arrive late. A ritual may bring an ancestress into someone’s presence. The same verb, 各 (*gè*, to arrive), connects those questions.

- **Six readings clarified.** A published edition supplies three instances of 各 and three of 登 (*dēng*, to present an offering). The reader keeps them separate from undeciphered signs.
- **Four endings to compare.** Switch between adjacent passages to see how a single sign changes the recipient, date or offering.
- **A number in doubt.** Context suggests a number before 示 (*shì*, a ritual power). The images give little support for any familiar numeral. A proposed title remains open.

[Full study](docs/V5-Patch-26.md) · [Data](results/V5-Patch-26.json) · *Published 22 December 2026*

### V5.4.3 · What can a second passage tell us?

On HD226, the model restored a missing ancestor’s name. On H30528, the same method copied a questionable label. Putting the two results side by side shows why even a strong visual match needs another check.

- **Name restored.** Two nearby lines and a published edition support 妣丁 (*Bǐ Dīng*, Ancestress Dīng).
- **Two dates clarified.** The models and the calendar favor 庚午 (*gēngwǔ*) and 乙巳 (*yǐsì*) in conflicting records.
- **Evidence checked.** Thirty overlapping image pairs now stay together in the new tests. The reader shows 15 ranked comparisons and 30 revised interpretations.

[Full study](docs/V5-Patch-25.md) · [Data](results/V5-Patch-25.json) · *Published 22 December 2026*

### V5.4.2 · Can images help with a word the model has never seen?

Adding drawings and rubbings to grammar improved the broad meaning category on both held-out panels. Of the 83 extra correct predictions, 74 concerned negatives, numbers or time expressions.

- **A published reading recovered.** Two bones link a question about sheep with one about inviting Dīng. The missing sign in both can name a day, 丙 (*bǐng*).
- **A ritual still in question.** H1448 and H575 share a form. The model overuses one familiar substitute, so the ritual remains unnamed.
- **Reader.** Compare seven disputed sequences and eleven source checks. Sixteen passages have new or revised interpretations. The original 17,150 ranks remain available.
- **Rejected change.** Reordering automatic detections gained 41 links but lost 129. The existing automatic paths stay in place.

[Full study](docs/V5-Patch-24.md) · [Data](results/V5-Patch-24.json) · *Published 21 December 2026*

### V5.4.1 · When a blank already has a reading

A sign on three bones resembled grain, while the grammar model predicted an action. Adam Schwartz’s edition supplies the word **黍 (*shǔ*, millet)** in all five passages. The reader now credits the edition and keeps the original catalogue blanks visible.

- **Unknown signs.** H1448 and H30073 join HD280 for review. A new warning caught eight of nine unusual endings in the ten-day questions. The final word in those questions remains unresolved.
- **Reading order.** With locations given, adding drawings to rubbings raised complete passages from 1,870 to 1,920. With automatic detection, a correction on H23284 recovered one complete passage.
- **Reader.** Compare 202 ranked readings, 329 dictionary entries and 1,510 pages with the sign order hidden. Place candidates stay on hold.

[Full study](docs/V5-Patch-23.md) · [Data](results/V5-Patch-23.json) · *Published 21 December 2026*

</details>

<details>
<summary><strong>V5.3 · Ritual language, dates and damaged passages</strong></summary>

### V5.3.7 · What did the king hope to avoid?

On **H35589**, the king asked whether the next ten days would pass safely. He judged the omen favorable. We don’t know what actually happened.

- **Interpretation.** The surrounding words support “trouble” in 73 of 76 questions. The model missed all nine exceptional spellings in a separate test. The last sign remains unidentified.
- **Recognition.** Using nearby signs predicted from the rubbing raised correct labels from 11,368 to 12,643 out of 14,462. The test supplied locations and order. The model recovered 1,502 labels and lost 227.
- **Reader.** Added 77 reviewed readings, 1,363 position notes and six dictionary phrases. Ranks stayed the same. Place names stayed on hold. HD280 and H33348 remain open.
- **Dates.** On H35530, the image and calendar favor Guǐsì. On H35748 and H35749, the paired views disagree about a possible month marker.

[Full study](docs/V5-Patch-22.md) · [Data](results/V5-Patch-22.json) · *Published 21 December 2026*

### V5.3.6 · Separating neighboring passages

On **H14294**, removing two mistaken joins restored three divinations about winds and directions. On **H30349** the model mistakenly split an expression about receiving help.

- **Reading order.** On 994 rubbings, complete paths rose from 655 to 664. Ten paths returned and one was lost. Unnecessary splits fell from 235 to 232 and links across passages fell from 110 to 105.
- **Links.** The comparison recovered eight correct links and lost four. The local reader shows all four losses and keeps the new order optional.
- **Reader.** Updated 27 passage results, the 1,569-entry visual ranking, six interpretations and four dictionary phrases. The number of passages with both order and labels correct rose from 308 to 311. Translation ranks and verification levels stayed the same.

[Full study](docs/V5-Patch-21.md) · [Data](results/V5-Patch-21.json) · *Published 21 December 2026*

### V5.3.5 · Where does the question end?

A loose mark on **HD454** probably completes the second summons. A possible negative on **H30528** remains open because the image and language models disagree about the order.

- **Line endings.** The placement model restored 238 of 242 known endings. Choosing the nearest position restored 230.
- **Crack notes.** Fourteen further examples on different objects may describe the divination crack. The middle word remains unresolved.
- **Reader.** Added 52 reviewed interpretations, 438 position notes and 19 dictionary entries. Existing ranks and verification levels stayed the same.

[Full study](docs/V5-Patch-20.md) · [Data](results/V5-Patch-20.json) · *Published 21 December 2026*

### V5.3.4 · Distinguishing a month from an evening

- Compared two likely roles of the crescent on H12538 and annotated nine proposed month readings. Preserved the original spelling in every case.
- Tested an alternative month reading on H33348 with all 58 seventh-month examples withheld. A check for the numeral did not confirm it. Three matching ritual openings support a possible recipient without identifying the word.
- Added a reversible comparison of the last two signs on H33348. The neural and simple direction rules tied on similar endings.
- Added 32 ranked working interpretations, 291 position notes and 20 dictionary entries. The two active unknowns remain open.

[Full study](docs/V5-Patch-19.md) · [Data](results/V5-Patch-19.json) · *Published 21 December 2026*

### V5.3.3 · Whole rubbings and the cost of crossing passages

- Improved detection F1 from 83.56% to 86.80% on 994 held archive images. The detector found 37 more faint signs and produced 347 fewer unmatched boxes overall.
- Recovered 405 correct links and lost 81. The trial created 11 more splits and 18 more crossings, so the earlier order stays active by default.
- Added an optional side-by-side view and a visual ranking of 1,569 passages. The first 308 match both the complete path and every label. Interpretation grades stay independent.
- Tested detection separately on 315 screened images from a second collection and documented one invalid annotation.

[Full study](docs/V5-Patch-18.md) · [Data](results/V5-Patch-18.json) · *Published 21 December 2026*

### V5.3.2 · Two roles for a similar shape

- Compared four parallel contexts for 巳 (*sì*) and 子 (*zǐ*). On HD239 the first completes a date and the other position appears to refer to the lord.
- Tested a proposed paired dance on HD280. The visual ranking changed with the choice of comparisons. The grammar model missed all 13 known dances in the second slot. Both positions stay open.
- Added 20 illustrated readings with notes on 179 positions and 13 dictionary entries. Existing rankings and verification grades are intact.

[Full study](docs/V5-Patch-17.md) · [Data](results/V5-Patch-17.json) · *Published 21 December 2026*

### V5.3.1 · A food offering and an ancestor’s name

- Revisited H22698 using seven date transitions on four bones. The proposed reading 𩛥 (*zài*) remains provisional.
- Tested compact names against 548 separated pairs. The method recovered 538 of 990 known names and made more errors on single signs. Five previous suggestions of 羌甲 (*Qiāng Jiǎ*) now merit a comparison with 戔甲 (*Jiān Jiǎ*).
- Revised 18 interpretations and added seven dictionary entries. Kept the original readings, grades and passage ranks.
- Added an optional whole-rubbing comparison. It gained 21 correct links and lost eight across 994 rubbings. Links between unrelated passages increased by one, so the default paths stay in place.

[Full study](docs/V5-Patch-16.md) · [Data](results/V5-Patch-16.json) · *Published 20 December 2026*

</details>

<details>
<summary><strong>V5.2 · Names, places and offerings</strong></summary>

### V5.2.8 · Five lookalikes and an open reading

- Reduced strong false calls for 祭 (jì) from five to one on 1,016 examples of withheld sign types. H22818 remains a challenge.
- Retested H22698 and moved it to fourth on the research list. Only one of five runs accepted the exact word.
- Removed two unsupported links from the optional rubbing layer. It retained 238 correct links on the comparison regions, but also dropped three correct additions in calibration.

[Full study](docs/V5-Patch-15.md) · [Data](results/V5-Patch-15.json) · *Published 20 December 2026*

### V5.2.7 · Shared names and competing ritual readings

- Compared H9051 and H9037 after removing their shared formula. The person’s identity remains open.
- Tested the four forked signs separately. H22698 is the strongest candidate for 祭 (jì). The other three readings are withheld.
- Revised eight drafts. The optional rubbing layer gained two correct links without losing a correct one. Two additions lack reference support.

[Full study](docs/V5-Patch-14.md) · [Data](results/V5-Patch-14.json) · *Published 20 December 2026*

### V5.2.6 · Handwriting and ritual sign groups

- Compared H9055 with ordinary 行 (xíng) after matching surrounding handwriting. Found paired constructions on H9051 and H9037.
- Separated 39 ritual examples into 4 with a right fork, 31 stacked shapes and 4 unassigned examples. Kept both readings provisional.
- Revised five passage drafts and added a reading order comparison for H2537 and H22663. The held-out results stayed unchanged.

[Full study](docs/V5-Patch-13.md) · [Data](results/V5-Patch-13.json) · *Published 20 December 2026*

### V5.2.5 · Comparing forms across bones

- Added a visual test that can decline every candidate. It accepted 1,369 of 1,800 masked known signs, including 1,269 correct matches.
- Compared H9055 with 行 (xíng) and H22698 with 祭 (jì). Revised three drafts while leaving both readings provisional.
- Set 19 potential geographic forms aside. Kept the earlier rubbing paths after a boundary test lost two correct links.

[Full study](docs/V5-Patch-12.md) · [Data](results/V5-Patch-12.json) · *Published 20 December 2026*

### V5.2.4 · Comparing parts of a sign

- Compared 64 carvings against 20 withheld sign types. Regional scoring recovered 1,601 of 1,800 known labels, three more than whole-sign scoring.
- Kept a possible name on H9055 and lowered the libation hypothesis on H22698. Eight provisional passages changed. Neither case is a new decipherment.
- Added an optional order layer that preserved the V5.2.3 links and recovered two more on H20208 and H542. We introduced the rule after seeing a mistaken connection on H4087. A fresh test is still needed.

[Full study](docs/V5-Patch-11.md) · [Data](results/V5-Patch-11.json) · *Published 20 December 2026*

### V5.2.3 · Sign shape and grammar

- Compared 160 occurrences of 15 recurring forms. A published reading supports the model’s choice of Bì on H31983. A published weather reading corrects its guess on H13359.
- Revised 13 bilingual drafts. The reader shows the original rubbing, drawing, nearest visual example and separate model choices. No new sign entered the strict list.
- Added a conservative two-scan overlay. It kept the gain on H4087 and avoided the error on H10194, but missed the earlier gain on H8154. Both comparisons remain available.

[Full study](docs/V5-Patch-10.md) · [Data](results/V5-Patch-10.json) · *Published 20 December 2026*

### V5.2.2 · Testing specific meanings across bones

- Moved H33042 and H33043 to first in the research rankings. A focused grammar test distinguished campaign targets from sacrificial counts or victims in 57 of 59 known examples. The group’s name remains unresolved.
- Added a comparison of 153 recurring labels, with 15 consistent leads and four detailed catalogue checks. Nine draft translations changed. No new sign was verified.
- Added a paired-scan reading path for H4087. The new comparison matches 235 reference links with one fewer false link overall. H6661 still benefits from the previous overlay.

[Full study](docs/V5-Patch-9.md) · [Data](results/V5-Patch-9.json) · *Published 20 December 2026*

### V5.2.1 · Ritual recipients and new leads

- Tested the role of a missing expression on 469 known examples. H33348 now favors an offering recipient, with a warning about seven misclassified ritual places. The stopping-place hypothesis on H32277 and H32278 moves to first in the research list.
- Added a comparison of 306 occurrences and three new catalogue checks. A possible destination on H8246 and H8249 leads the checks. Eleven bilingual drafts changed. No new word was verified.
- Added an optional paired-scan overlay. It recovered two links without losing any earlier links. Two additional proposals disagreed with the projected order.

[Full study](docs/V5-Patch-8.md) · [Data](results/V5-Patch-8.json) · *Published 20 December 2026*

</details>

<details>
<summary><strong>V5.1 · Shang grammar and image matching</strong></summary>

### V5.1.1–V5.1.7 · Grammar, image matching and reading order

**Added**

- Ranked grammar notes for 1,998 passages and a separate review list for four unresolved forms.
- A gallery of 728 new images. It shows proposed signs, matched scans and earlier and new reading paths.
- A direct comparison of how shape, surrounding grammar and both together classify a gap.

**Changed**

- The new order model recovered 13 correct links and lost two across 46 held-out rubbing regions. Link F1 increased from 71.5% to 77.5% against projected catalogue order.
- Five passage drafts changed. V5.1.7 gave priority to a possible place of offering on H33348. A recipient remains possible.
- A repeated scan counts as an additional view of the same object. Shared images now use a single stored copy.

**Still open**

The combined model got the category right for 11 of 34 withheld sign types, matching grammar alone. The reader preserves the original verification levels.

[Full study](docs/V5-Patch-7.md) · [Data](results/V5-Patch-7.json) · *Published 20 December 2026*

</details>

<details>
<summary><strong>V4 · Checking the evidence</strong></summary>

### V4.1.6–V4.1.8 · Reading around a gap

**Added**

- A character browser that groups 207 AI proposals under 62 possible readings. Readers can compare occurrences by bone, pinyin or meaning.
- A coverage check for 17,150 passages. In 6,037, every listed sign has a catalogue reading. Of these, 1,998 still have only one of two generic notes.

**Tested**

- We checked 66 proposals against indexed lines. We found support for 33, partial support for 24, competing readings for three and no secure match for six.
- We held the 28 bones containing the 30 partial or unmatched positions out of grammar training. Four positions had stronger leads about grammatical function, four had tentative leads and 22 stayed open.
- The image models proposed nine neighboring signs around four of the 16 targets with no readable local words. We revised four provisional summaries. All 16 target signs still need verification.

**Reading order**

- The optional rubbing trials gained one correct link overall on the same 40 additional scans, from 96 to 97 of 194. The automatic setting stayed unchanged.

[Read each patch and its limits](docs/patch-guide.md#v4)

### V4.1.5 · Catalogue gaps and uncertain readings

**Added**

- Separate lists for published readings, conflicts, tentative AI matches and positions needing a closer look.
- A comparison of published animal names and their sign images. A missing code is no longer treated as proof of an undeciphered sign.
- A test on 923 examples with explicit reading status. Appearance alone was too unreliable to assign scholarly status.

**Corrected**

- Four gaps in HD170.1 now have an edition-based comparison. The model suggested two of the readings before the comparison.
- The HD267 family hypothesis stays provisional. The sow and ewe interpretations remain visible.
- The optional contrast pass recovered four adjacent pairs during development. Held-out order stayed unchanged, so the default is preserved.

[Full study](docs/V4-Patch-5.md) · [Data](results/V4-Patch-5.json)

</details>

<details>
<summary><strong>V3 · Predicting the meaning of a sign</strong></summary>

### V3.1.6 · The white animal · 19 December 2026

**Working readings**

- **HD142** may record a boar. The reader now flags a possible grouping error and keeps the original label visible.
- **HD267** looks more like a pig than a ewe. Published readings disagree, so both interpretations remain available.

**Added**

- Side-by-side comparisons of each disputed sign with the closest known drawings and rubbings.
- A pig-only test using eight published boar examples and eight sow examples. The paired model matched 13 of 16 held-out readings.
- A rankings filter for the two disputed inscriptions.

**Fixed**

- Reconnected a passage on H30359 while preserving the neighboring passages on H23705.
- Corrected three links that looked consecutive in the image data but crossed an unreadable catalogue position. The reader marks these gaps and withholds ranking credit.
- Kept a misleading sex prediction out of the rankings. The general classifier learned from female cattle but lacked female pig examples.

**Still open**

- The drawing and rubbing disagree on the sex of the animal at HD267. The pig-only test cannot settle the species.

[Full study](docs/animal-review.md) · [Data](results/animal-review.json)

### V3.1.4 and V3.1.5 · Reading across bones

- Added a searchable dictionary of 236 phrases with pinyin and English explanations.
- Compared 12 recurring forms across 131 objects. Two offering signs became candidates for more specific interpretations.
- Preserved earlier readings when the published parallels disagreed with model predictions.

[Dictionary](docs/dictionary.md) · [Recurring signs](docs/V3-Patch-4.md) · [Offering study](docs/V3-Patch-5.md)

</details>

<details>
<summary><strong>V2 · Putting passages in order</strong></summary>

### V2 · From broken lines to passages

- Used paired drawings to help read faint rubbings and distinguish neighboring divinations.
- Added reading-order comparisons and a way to inspect disputed links.
- Combined character shape, nearby words and repeated formulas to suggest meanings for unresolved signs.
- Introduced separate rankings for passages and uncertain signs in V2.2.2.

[How the reader is evaluated](docs/evaluation.md)

</details>

<details>
<summary><strong>V1 · Building the first reader</strong></summary>

### V1 · The first reader

- Brought whole inscriptions, predicted sign locations and translations into one view.
- Added English interpretations, traditional Chinese and pinyin.

[Earlier development history](docs/research-archive.md)

</details>

[Full patch guide](docs/patch-guide.md) · [Early research archive](docs/research-archive.md) · [Back to the overview](README.md)
