# Full patch guide

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Archive run IDs](releases.md)

**127 releases across seven phases** · From V1.1.1 through V7.12

V7 begins the comparison across sources. V7.1 records the first set of findings about the parts of a sign. Research runs do not receive release numbers. Older labels retain the phase, series and patch format. Find a previous label in the [release index](releases.md).

A **position** is one occurrence of a sign. A **reading** is a proposed way to interpret it. One reading can apply to many positions. Pinyin gives the modern Mandarin pronunciation. A plausible role in a sentence can still leave the exact character unknown.

- [V1 · Building the first reader](patch-guide.md#v1) · 8 patches
- [V2 · Putting passages in order](patch-guide.md#v2) · 11 patches
- [V3 · Predicting what a sign means](patch-guide.md#v3) · 7 patches
- [V4 · Checking the evidence](patch-guide.md#v4) · 8 patches
- [V5 · Shang grammar and image evidence](patch-guide.md#v5) · 79 patches
- [V6 · Character discovery](patch-guide.md#v6) · 1 milestone
- [V7 · Reading across sources](patch-guide.md#v7) · 13 milestones

## V1

### Building the first reader

*Can we start with a picture of a whole bone and read its signs in context?*

| Patch | What changed and why it matters |
| --- | --- |
| **V1.1.1** | **Building a traceable archive.** We collected images, labels and research sources, recorded their origins and permissions, and checked for broken files and duplicates. This gave us a way to trace a reading back to its source. |
| **V1.1.2** | **Reading whole inscriptions.** We made 30,385 picture copies easy to browse and connected the viewer to whole inscriptions. Readers could select a sign and see its place in the passage, including paired drawings and rubbings for 10,077 records. |
| **V1.1.3** | **Finding and recognizing signs.** The first visual model located signs and suggested readings. It found and correctly identified 70.7% of the tested signs in drawings and 49.4% in rubbings. Faint strokes were a major obstacle. |
| **V1.1.4** | **Following a reading path.** The reader began numbering signs and tracing separate passages automatically. A classifier compared 758 sign classes. Readers could inspect its top three choices, spot weak connections and correct the sequence on a new scan. |
| **V1.1.5** | **Using drawings to read rubbings.** We aligned drawings with rubbings to recover faint strokes. On H1979 the assisted reading followed seven signs where the earlier pass found two. The reader also added Traditional Chinese explanations, Mandarin pinyin and English interpretations. |
| **V1.1.6** | **Testing TongGu on known inscriptions.** We tested TongGu-7B on known text and added selected paraphrases. For missing signs, we checked whether the model made the same suggestion when we reversed the order of the comparison passages. |
| **V1.1.7** | **Learning Shang wording.** We trained a language model on oracle-bone inscriptions and hid known signs to test it. It recovered the exact sign first on 43.4% of 8,398 trials. In one case it predicted a different word that also expressed negation. |
| **V1.1.8** | **Combining shape and context.** We combined images, surrounding words and historical context to rank possible readings. Of 2,449 positions without a usable catalogue reading, 186 passed the first review rules. We kept the original labels and alternative readings visible. |

> **What counts as a correct reading?**
>
> On H11 the source has 弗 (fú). The model chose 不 (bù). Both can express negation, but the exact character prediction was wrong. That distinction shaped how later patches measured success.

## V2

### Putting passages in order

*Which signs belong together when several divinations share one surface?*

#### V2.1 · Separating divination passages

| Patch | What changed and why it matters |
| --- | --- |
| **V2.1.1** | **Comparing other bones.** We improved the detector for rubbings and linked the 186 proposals to similar phrases on other bones. Readers could inspect agreements and competing readings side by side. |
| **V2.1.2** | **Separating nearby passages.** The model learned to distinguish faint writing from surface marks and mark where one passage ends. Readers could trace each proposed path separately on a crowded rubbing. |
| **V2.1.3** | **Learning divination formulas.** We used recurring openings and other formulas to guide joins. Unnecessary splits fell from 376 to 304, but links between different passages rose from 104 to 109. |
| **V2.1.4** | **Knowing when to use grammar.** The model learned how much weight to give wording at each join. Applying grammar everywhere produced 380 unnecessary splits. Selective use brought that down to 301. |
| **V2.1.5** | **Rechecking boundaries and simplifying the reader.** We revisited readings that had worsened and added a boundary check. The reader put the original, predicted path, word definition and bilingual interpretation together. |

#### V2.2 · Calendar clues and rubbing order

| Patch | What changed and why it matters |
| --- | --- |
| **V2.2.1** | **Recognizing calendar patterns.** We added a source-backed calendar guide and tested 癸 (guǐ) in day names. We also compared other passages on the same bone. The number of proposals passing review rose from 186 to 196. |
| **V2.2.2** | **Ranking translations.** We ranked 196 uncertain positions separately from the full list of 17,150 passages. Readers could follow a proposed reading to similar wording on the same bone and on other objects. |
| **V2.2.3** | **Recovering faint signs.** We trained the model to find overlooked strokes and order multiple passages together. It recovered 雨 (yǔ, rain) on H12968. Correct neighboring links rose from 4,605 to 4,690. |
| **V2.2.4** | **Filtering surface damage.** We screened out likely cracks and background marks. Detections without a reference match fell from 1,599 to 1,438. The filter also left more broken passages, raising unnecessary splits to 318. |
| **V2.2.5** | **Reconnecting fragments.** We reconsidered where short paths should join. Splits fell from 318 to 291. Links crossing between passages rose from 103 to 105. |
| **V2.2.6** | **Protecting nearby links.** The model checked neighboring connections before moving a boundary. Splits fell to 269 and crossings to 93. It still lost 21 previously correct links, which became a focus of V3. |

> **How we count order errors**
>
> A split separates signs that should follow each other. A crossing joins signs from different passages. The order comparisons here use 994 archive rubbings.

## V3

### Predicting what a sign means

*Can we infer a role or meaning before we know the exact written sign?*

| Patch | What changed and why it matters |
| --- | --- |
| **V3.1.1** | **Finding similar shapes and restoring links.** We compared uncertain signs with labelled shapes from other bones and opened all 2,449 unresolved positions for inspection. The order model recovered 11 of the 21 correct links lost in V2.2.6. |
| **V3.1.2** | **Predicting broad meanings.** We hid the target sign and used the surrounding passage to suggest a category such as harm, weather or livestock. The model proposed categories for 515 positions and left 1,934 open. |
| **V3.1.3** | **Narrowing the possibilities.** We tested 61 groups of more specific meanings. The reader displayed 357 narrower leads, including 79 possible calendar uses, 77 possible animal uses and 201 comparisons with familiar wording. |
| **V3.1.4** | **Testing recurring forms and adding a dictionary.** We checked 12 recurring forms at 246 positions on 131 objects. Two looked promising as offering terms. We also added a searchable dictionary of 236 phrases with pinyin and English explanations. |
| **V3.1.5** | **Distinguishing offering terms.** For two forms, we tested whether each named an animal, its sex, a counting unit or a ritual. The evidence favored animal terms that may encode sex. The model could not reliably distinguish male from female. |
| **V3.1.6** | **Rechecking the white animal.** HD142 and HD267 shared a catalogue grouping with other animals. Comparing the drawings and rubbings suggested that HD142 might be a boar. HD267 remained disputed. The original grouping stayed available for review. |
| **V3.1.7** | **Comparing pigs and sheep.** We compared four lines on HD267 alongside examples from other bones. The model favored a pig on line 10 and sheep on lines 4 to 6. A published reading of a white ewe on line 10 remained plausible. |

> **One phrase, one useful clue**
>
> The dictionary explains 來癸亥 (lái guǐ hài) as “on the coming Guǐhài day.” A familiar date can help locate the start of a passage even when the next sign is hard to read.

## V4

### Checking the evidence

*How do we tell a missing translation from a genuine gap in our knowledge?*

| Patch | What changed and why it matters |
| --- | --- |
| **V4.1.1** | **Grading individual claims.** We introduced five levels, from a possible meaning to scholarly confirmation. On HD267.10, level 3 applied to the pig hypothesis. It did not settle the animal’s sex, the exact graph or its ancient pronunciation. |
| **V4.1.2** | **Checking independent evidence.** We reviewed 37 level 3 positions on 21 objects. Some publications agreed, but the review could not establish independent confirmation. All 37 stayed at level 3. The order model restored three lost links and added one more. |
| **V4.1.3** | **Separating shape from grammar.** We tested images and grammar separately and together. The combined model matched all 46 known examples in a pig versus sheep or goat test. A closer crop improved reading order on the development set but made no difference on 40 other scans. |
| **V4.1.4** | **Testing sow versus boar.** We built an index of 80 animal positions. The pig-only test matched 11 of 16 references. It leaned toward a sow on HD267 if the animal was a pig, but the two views disagreed and the test excluded sheep. |
| **V4.1.5** | **Finding missing catalogue readings.** We separated catalogue omissions from genuinely uncertain signs and tested recognition of signs outside the model’s vocabulary. On HD170.1, the model proposed two readings that matched the edition. The edition supplied two more. |
| **V4.1.6** | **Checking 66 suggestions.** We checked 66 proposed readings against indexed inscription lines. The sources supported 33, partly supported 24, offered alternatives for three and left six unresolved. The 24 partial and six unresolved cases became the next study. |
| **V4.1.7** | **Testing Shang grammar on 28 bones.** We excluded all 28 target bones from training. Of the 30 positions, four had stronger grammatical leads, four had tentative leads and 22 lacked a reliable role. H16708 likely names a diviner, but several names fit. |
| **V4.1.8** | **Recovering context and grouping predictions.** The models proposed nine neighboring signs around four of 16 targets. We revised four provisional passage summaries and grouped 207 AI proposals under 62 candidate readings. All 16 targets remain unverified. |

> **Where translation stood at V4.1.8**
>
> Of 17,150 ranked passages, 6,037 have a catalogue reading for every listed sign. Of those, 1,998 still have only one of two generic notes. The grammar and full translations remain unfinished.

## V5

### Shang grammar and image evidence

*How do the words around a sign change what we can infer from its shape?*

#### V5.1 · Shang grammar and image matching

| Patch | What changed and what we learned |
|---|---|
| **V5.1.1** | Reviewed 1,998 passages with catalogue readings but generic interpretations. The reader separates phrase-level clues from whole-clause readings. |
| **V5.1.2** | Revisited 622 difficult passages and proposed 94 revisions. The 23 blind comparisons showed no gain in translation accuracy. |
| **V5.1.3** | Tightened the distinction between a catalogue gap and a genuinely unresolved sign. Examined the linked figures on HD280 in context. |
| **V5.1.4** | Tested a paired-dance proposal and ranked five meaning leads separately. Four forms passed the evidence screen for unresolved status. |
| **V5.1.5** | Compared action and object hypotheses across bones. Added 35 joined views and two further scans. An earlier guess about summoning people remains uncertain. |
| **V5.1.6** | Added 717 historical plates and 11 photographs. Consolidated byte-identical image copies while preserving catalogue paths. |
| **V5.1.7** | Matched 622 regions to existing imagery. The order model gained 11 net correct links on held-out regions. Five passage drafts changed. [Full milestone](V5-Patch-7.md) |

#### V5.2 · Names, places and offerings

| Patch | What changed and why it matters |
| --- | --- |
| **V5.2.1** | **Place or recipient?** The grammar test favored a recipient on H33348 but missed seven of eight ritual places. We added a comparison of 306 occurrences, three leads and an optional paired-scan overlay with two gains and two errors. [Study and evidence](V5-Patch-8.md) |
| **V5.2.2** | **A campaign target.** Comparing contexts recovered the meaning group for 21 of 40 unseen sign types. H33042 and H33043 likely name a group under attack. Nine drafts changed. The optional paired order added one fewer error overall. [Study and tests](V5-Patch-9.md) |
| **V5.2.3** | **Comparing shape and grammar.** The model recognized 1,031 of 1,158 familiar words and tied grammar alone on unseen types. We ranked 15 leads and revised 13 drafts. H31983 has a published reading of Bì. [Study and tests](V5-Patch-10.md) |
| **V5.2.4** | **Comparing individual strokes.** We tested a possible personal name on H9055 and found weaker evidence for a libation on H22698. Eight drafts changed. The reader can compare separate areas of the same sign. [Study and tests](V5-Patch-11.md) |
| **V5.2.5** | **Comparing forms across bones.** H9055 looks related to 行 (xíng) and may write a name. H22698 may refer to 祭 (jì). Both remain open. The reader sets possible place names aside and flags disputed links for inspection. [Study and tests](V5-Patch-12.md) |
| **V5.2.6** | **Testing handwriting and grouping images.** The H9055 form remained distinct after a handwriting adjustment. H9051 and H9037 share two grammatical patterns. H22698 now has a four-example comparison set. No new reading was confirmed. [Study and tests](V5-Patch-13.md) |
| **V5.2.7** | **Testing shared names and competing ritual readings.** H9051 and H9037 may share a grammatical role. The identity is unresolved. One of four forked signs emerged as a candidate for 祭 (jì). The optional order comparison gained two correct links. [Study and tests](V5-Patch-14.md) |
| **V5.2.8** | **Retesting five lookalikes.** H25246 no longer triggered a false reading when its sign type was hidden. H22818 still did. The evidence favors an ancestral rite on H22698, with the precise word open. [Study and daily recap](V5-Patch-15.md) |

#### V5.3 · Ritual language, dates and damaged passages

| Patch | What changed and why it matters |
| --- | --- |
| **V5.3.1** | **A food offering and a compact name.** A calendar pattern suggests 𩛥 (*zài*) on H22698. Five possible ancestor names were reconsidered. Neither finding establishes a new word. [Calendar and image checks](V5-Patch-16.md) |
| **V5.3.2** | **The lord and the date.** Four parallel contexts distinguish a title from a day sign. Two open signs on HD280 failed the tests for an exact reading. Added 20 illustrated translations and 13 dictionary entries. [HD280 and its parallels](V5-Patch-17.md) |
| **V5.3.3** | **Whole rubbings.** More faint signs and 54 more complete paths overall. Crossings increased, so a separate visual ranking lets readers check the trial against the earlier order. [Evidence and limits](V5-Patch-18.md) |
| **V5.3.4** | **A month or an evening?** Nine likely month readings and two uses on H12538. An alternative ending on H33348 has support, but the recipient remains uncertain. [Matched charges and tests](V5-Patch-19.md) |
| **V5.3.5** | **Where does the question end?** A loose mark likely belongs to HD454, a negative on H30528 needs review, and 14 separately indexed crack notes clarify a recurrent formula. [Checks and alternatives](V5-Patch-20.md) |
| **V5.3.6** | **Which lines belong together?** A wider view of the signs on both sides of a break recovered ten complete paths and lost one. H14294 and H30349 illustrate both outcomes. [Results](V5-Patch-21.md) |
| **V5.3.7** | **What does the king hope to avoid?** The repeated sign probably indicates trouble in a ten-day question. A rubbing model also recovers 1,502 labels while losing 227, with order and boxes given. [Evidence and limits](V5-Patch-22.md) |

#### V5.4 · Testing readings across bones

| Patch | What changed and why it matters |
| --- | --- |
| **V5.4.1** | **When does a blank have a reading?** The edition identifies millet in five positions. A revised warning finds eight of nine exceptional endings. Drawings improve reading order when locations are supplied. [Evidence and tests](V5-Patch-23.md) |
| **V5.4.2** | **Can a drawing help with a word the AI never learned?** Paired images improve 83 decisions overall. The reader compares seven disputed sequences and eleven readings with external sources. [Evidence and tests](V5-Patch-24.md) |
| **V5.4.3** | **When is a copied sign trustworthy?** Another line restores an ancestor’s name. A second example shows how a reference can repeat a doubtful reading. Two dates pass a comparison of competing labels. [Evidence and tests](V5-Patch-25.md) |
| **V5.4.4** | **Who is expected to arrive?** Six catalogue gaps have published readings. Compare two possible endings on four bones and test the number and ritual-title hypotheses. [Evidence and tests](V5-Patch-26.md) |
| **V5.4.5** | **Could the king be offering game?** Follow one sign across 16 objects. Compare new word labels and reading orders on 964 rubbings, including the cases that got worse. [Evidence and tests](V5-Patch-27.md) |
| **V5.4.6** | Compared a missing label on H32296 with three other contexts, tested how well context helps rare words and traced five separate readings on HD467. [Evidence and tests](V5-Patch-28.md) |

#### V5.5 · Similar shapes with different meanings

| Patch | What changed and why it matters |
| --- | --- |
| **V5.5.1** | Compared the names in two questions on H16769, checked three disputed counts and traced how shortened questions can confuse a name with an action. The reader adds 11 ranked cases. [Evidence and tests](V5-Patch-29.md) |
| **V5.5.2** | Compared two time expressions on 11 bones, tested the preceding word separately and checked 1,519 rubbings. The mark beside seven pigs on H22356 stays open. [Evidence and tests](V5-Patch-30.md) |
| **V5.5.3** | Followed four occurrences on HD391, compared 53 positions across 43 records and tested new readings on 2,299 rubbings. The disputed mark and the word before a break on HD181 remain open. [Evidence and tests](V5-Patch-31.md) |
| **V5.5.4** | Distinguished a day name from a protective rite on H177. Checked 42 divination openings and the count of sacrificial animals on H31137. [Evidence and tests](V5-Patch-32.md) |

#### V5.6 · Matching signs to Chinese characters

| Patch | What changed and why it matters |
| --- | --- |
| **V5.6.1** | Put 41 signs beside proposed written forms. Found a published match for 𰒮 on H575 and tested whether the same spelling fits H1448. Added 39 draft translations and 14 dictionary phrases. [Evidence and tests](V5-Patch-33.md) |
| **V5.6.2** | Recovered the prayer 禱 (*dǎo*) and the date 丙 (*bǐng*) in context. Compared 𫩀 and 𠭥 on five linked sources. Added 25 drafts and 12 dictionary phrases. [Evidence and tests](V5-Patch-34.md) |
| **V5.6.3** | Compared 𭑈 with 並 (*bìng*) and tested the extra foot in a proposed name. Recovered 羌 (*Qiāng*) twice. Added aligned image details and 18 drafts. [Evidence and tests](V5-Patch-35.md) |
| **V5.6.4** | Followed 陽甲 (*Yáng Jiǎ*) through different layouts. Compared 祭 (*jì*) with 𩛥 (*zài*) on seven lines. Checked alternate catalogue numbers and revised 22 drafts. [Evidence and tests](V5-Patch-36.md) |
| **V5.6.5** | Compared 14 possible spellings of Jin with titles and commands. Added 20 drafts and 15 dictionary entries. Kept HD419 tentative. [Evidence and tests](V5-Patch-37.md) |
| **V5.6.6** | Recovered a weather question on HD180 and compared two hand signs before ale. Added 27 drafts and 20 dictionary entries. [Evidence and tests](V5-Patch-38.md) |
| **V5.6.7** | Compared the six horse questions on HD191 and separated two fragments on H4077. Added 17 drafts and 16 dictionary entries. [Evidence and tests](V5-Patch-39.md) |
| **V5.6.8** | Matched 𢓊 to 延 (*yán*, continue) on HD264. Added 20 drafts and 21 dictionary entries. Tested orders with and without the drawings. [Evidence and tests](V5-Patch-40.md) |
| **V5.6.9** | Matched the unlabelled sign on HD241 to 瘥 (*chài*) and compared the published 瘳 (*chōu*). Tested order without supplying passage boundaries. [Evidence and tests](V5-Patch-41.md) |

#### V5.7 · Disputed readings across inscriptions

| Patch | What changed and why it matters |
| --- | --- |
| **V5.7.1** | Matched two mirrored signs. Compare 昔所 (*xī suǒ*, the earlier spot) and a proposed cutting action 刊 (*kān*). Added 10 passage drafts and 22 dictionary entries. [Evidence and tests](V5-Patch-42.md) |
| **V5.7.2** | Recovered the proposed word 琡 (*chù*) in two archive gaps. Compared a third form with a bird and two readings for a disc. Added 13 drafts and 25 dictionary phrases. [Evidence and tests](V5-Patch-43.md) |
| **V5.7.3** | Separated a proposed 束 (*shù*) from a raised-sided form. Tested two or three ancestral powers on H30381. Added 15 drafts and 30 phrase entries. [Evidence and tests](V5-Patch-44.md) |
| **V5.7.4** | Tested whether the eye-shaped sign on H7344 could describe mustering people. Kept 湄 (*méi*) as a written comparison. Added 23 translations and 34 phrases. [Evidence and tests](V5-Patch-45.md) |
| **V5.7.5** | Recovered 王亥 (*Wáng Hài*) on H30447 and checked whether four animals on H32088 are pigs or dogs. Added 19 translations and 35 phrases. [Evidence and tests](V5-Patch-46.md) |
| **V5.7.6** | The five missing forms of 登 (*dēng*) match published readings. Compare three shells, two word divisions and a simpler vessel shape. Added 20 translations and 35 phrases. [Evidence and tests](V5-Patch-47.md) |
| **V5.7.7** | The centre of the sign in H2954 and H2955 resembles 求 (*qiú*). The words 瘳 (*chōu*, recover) and 咎 (*jiù*, suffer harm) have published support. Compare the questions about illness, 21 passage drafts and 31 phrases. [Evidence and tests](V5-Patch-48.md) |
| **V5.7.8** | Compare the compound on H35436 and H35438 with 磔 (*zhé*, divide a sacrificial victim). The evidence favours a joint ceremony. The reader includes 17 renewed translations and 32 phrase entries. [Evidence and tests](V5-Patch-49.md) |
| **V5.7.9** | HD142 has three related signs. Compare **升** (*shēng*, ascend) with **礿** (*yuè*, a rite). Switch the order of the columns on H32199 and inspect where grammar helped or hurt. [Evidence and tests](V5-Patch-50.md) |
| **V5.8.1** | Try **豰** (*bó*, young animal) on H1742 and **吳** (*Wú*, a proposed name) on H33237. Compare three verbs for royal service. [Evidence and tests](V5-Patch-51.md) |
| **V5.8.2** | Compare **求** (*qiú*) with 亦 (*yì*) before two animals. A prayer on H30391 gives two different readings for 佑 (*yòu*). [Evidence and tests](V5-Patch-52.md) |
| **V5.8.3** | Follow **戔甲** (*Jiān Jiǎ*) through five dated pairs. Compare a whole name in one box, an overlapping source and a disputed ancestor sign. [Evidence and tests](V5-Patch-53.md) |
| **V5.8.4** | Compare **壴** (*zhù*) and **疒** (*nè*) in a single image on H17391. Changing the cut tests a possible illness reading. A separate mark occurs before dogs and in recovery questions. [Evidence and tests](V5-Patch-54.md) |
| **V5.8.5** | Test **妻** (*qī*, wife) and **敏** (*mǐn*) after the king’s dream. A harvest question supports a separate reading **霋** (*qī*, the rain clears). [Evidence and tests](V5-Patch-55.md) |
| **V5.8.6** | Compare **狀** (*zhuàng*, appearance) and the recovery interpretation of **彗** (*huì*) in a dream. Restore **目** (*mù*, eye) on H13422. Retest the two recovery forms. [Evidence and tests](V5-Patch-56.md) |
| **V5.8.7** | Compare **兔** (*tù*, hare) with **擭** (*huò*, trap) in the dream. Separate **兕** (*sì*) after capture, trace **㭉** (*huá*) and test compact forms of **陽甲** (*Yáng Jiǎ*). [Evidence and tests](V5-Patch-57.md) |
| **V5.8.8** | Read **往〔網〕豕** (*wǎng [wǎng] shǐ*) as a possible pig hunt. Separate the visual label **䍡** (*lù*) from the deer-net word **罞** (*méng*) and test a warning against a second pig. [Evidence and tests](V5-Patch-58.md) |
| **V5.9.1** | Check that the drawing and the rubbing show the same occurrence. Test substituted crops, unclear images and families with repeated examples. [Evidence and tests](V5-Patch-59.md) |
| **V5.10.1** | Train on longer passages, hide known signs and compare 372 test passages. Context recovered 18 more positions among words withheld from training when labeled references were available. [Evidence and tests](V5-Patch-60.md) |
| **V5.10.2** | Compare the enclosed sign on H471 with a known **牢** (*láo*) on the same plate. Give word candidates their own ranking, simplify the reader and publish four research notebooks. [Evidence and tests](V5-Patch-61.md) |
| **V5.10.3** | Inspect three original sources for a proposed reading. Check how much repeated wording and the center of an enclosed sign contribute. Add a fifth worked notebook. [Evidence and tests](V5-Patch-62.md) |
| **V5.10.4** | Test a word against a known mistake and adjacent signs. Show the competing images with the model graphs and add a worked notebook on H32397. [Evidence and tests](V5-Patch-63.md) |
| **V5.10.5** | Count each target family once. Test an eight-family minimum on known forms and widen the comparison galleries. Add sign order, passage context and source filters to the reader. [Evidence and tests](V5-Patch-64.md) |
| **V5.10.6** | Compare two forms beside 王 (*wáng*, king). Show the evidence for each separately, restore hidden neighbors in a controlled test and link additional photographs to the relevant plates. [Evidence and tests](V5-Patch-65.md) |
| **V5.10.7** | Hide the neighboring sign and count how many guesses for 夢 (*mèng*, dream) survive. Test 60 unfamiliar written forms and inspect original source photographs. [Evidence and tests](V5-Patch-66.md) |
| **V5.10.8** | Inspect the column change on H35703, see how 22 numbered plates yield six votes and check 29 speaker positions. Search 1,196 additional plate numbers in the local Reader. [Evidence and tests](V5-Patch-67.md) |
| **V5.10.9** | Recover a word next to a compound sign, inspect a false match across fifteen families and compare photographs with two archive editions. [Evidence and tests](V5-Patch-68.md) |
| **V5.11.1** | Compare how drawings, rubbings and grammar influence each guess. Recover one more of 60 withheld forms overall, lose one ordinary word and trace a false match on 31 families. [Evidence and tests](V5-Patch-69.md) |
| **V5.11.2** | Add 141 choices, recover 52 of 67 previously unavailable answers and keep the earlier ranking on the original test. Trace eight wrong matches and 32 provisional reading steps. [Evidence and tests](V5-Patch-70.md) |
| **V5.11.3** | Add an explicit blank, recover 45 of 60 unfamiliar forms and check 22 unassigned forms on eight or more families. Show high-scoring mistakes beside the original sign. [Evidence and tests](V5-Patch-71.md) |
| **V5.11.4** | Keep the plate beside the translation, compare a 1917 drawing with its closest matches and inspect where the two neighbors change a role prediction. The possible offering has five high scores in one formula. [Evidence and tests](V5-Patch-72.md) |
| **V5.11.5** | Compare the rite 宜 (*yí*) and the ancestral use of 且 (*zǔ*). Inspect every high error from training without the right word, printed sheets and photographs under different lighting. [Evidence and tests](V5-Patch-73.md) |
| **V5.11.6** | Trace the detached stroke on H32508 and H32113. Test clipped characters, wrong drawings and a misleading match to 八 (*bā*). [Evidence and tests](V5-Patch-74.md) |
| **V5.11.7** | Inspect the lower box on H32742 and two possible joins. Learn how often the rubbing alone locates the same part and why the reading stays open. [Study](V5-Patch-75.md) |
| **V5.11.8** | Review six passages against comparison plates. Removing examples with the same spelling left 753 correct matches out of 1,305 known cases. |
| **V5.11.9** | Compare three related offering proposals on H32090. Inspect 140 occurrences and the difference between a detached stroke and a damaged surface. |

### Recognizing real compounds across inscriptions

| Release | Research and reader changes |
| --- | --- |
| **V5.12.1** | Find both parts of 83 out of 273 known signs. Review the crossed vessel on H3140 and a missing time expression on H12215. |
| **V5.12.2** | Recover both parts on 94 examples and match 101 modern spellings in a separate test. Review 21 lines and inspect the extra knot on H30431. |

## V6

### Character discovery

[Later V6 evidence review](reading-review.md) · H32090 moved into earlier readings. [Notebook 20](../notebooks/20-testing-a-reading.ipynb) explains the change and the limits of the H3140 comparison.

| Release | Research and reader changes |
| --- | --- |
| **V6** | Test a word for division, separate the top and base on H35903 and compare two shapes on H17248. Inspect 35 reviewed readings and the 109 modern matches on known signs. [Study](V6.md) · [Notebook](../notebooks/19-distinguishing-strokes.ipynb) |

## V7

### Reading across sources

| Release | Research and reader changes |
| --- | --- |
| **V7** | We checked 122 additional bronze texts, 16 oracle plates in a 1937 print, and five bronze comparisons. Training with bronze shapes improved the image test from 153 to 167 correct out of 747. Forcing a bronze vote into the final choice made familiar words harder to recover. The new review of H4493 separates a possible offering from its exact name. [Study](bronze.md) · [Notebook](../notebooks/62-bronze.ipynb) |
| **V7.1** | Moving the cut in a joined sign recovered 118 of 701 unfamiliar pairs, up from 81. Drawings alone gave 181. We checked a ten-day sign against two earlier proposals and a disputed ritual against a bronze date. The reader separates published parallels from open priorities and reviews 29 passages. [Study](marks.md) · [Notebook](../notebooks/63-marks.ipynb) |
| **V7.2** | Eight contexts recovered 32 of 48 known spellings. With no correct answer available, the image check still made eight false matches. A date on H17314 was corrected. Two distinct forms on H35530 keep the royal rite open. [Study](checks.md) · [Notebook](../notebooks/64-checks.ipynb) |
| **V7.3** | Eight groups helped identify 53 of 97 known roles. Even after the right answer disappeared, 35 wrong choices remained stable. Wine and cattle examples show the consequences. [Study](roles.md) · [Notebook](../notebooks/65-roles.ipynb) |
| **V7.4** | On H32673 the oracle drawing suggests a burnt offering. The context favors a different rite. Testing actual two-sign crops shows why the lower mark matters. [Study](lower-marks.md) · [Notebook](../notebooks/66-lower-marks.ipynb) |
| **V7.5** | The old impression behind two matches before 王 belongs to a known join. The new order reduces crossings and still misses both turns in that passage. [Study](print-order.md) · [Notebook 67](../notebooks/67-print-order.ipynb) |
| **V7.6** | Seven source locations clarify which sign a published comparison actually describes. Eight objects help recover bronze spellings, but a lower mark keeps H32673 open. [Study](folios.md) · [Notebook 68](../notebooks/68-folios.ipynb) |
| **V7.7** | Extra references can displace a correct answer that they do not list. Four tests examine that effect. Sixty-five passages have source comparisons. No new reading passed. [Study](shared-sources.md) · [Notebook 69](../notebooks/69-shared-sources.ipynb) |
| **V7.8** | Compare three adjacent signs and rerun the search with the first source group removed. The reader adds 20 comparisons and an index of 1,168 Anyang rubbings. [Guide](neighbours.md) · [Checks](../tools/neighbours.py) |
| **V7.9** | Adding nearby text gained 428 known first choices. Compare 381 labels, remove the nearest object and inspect the effect of a shorter list on six related positions. [Study](context-holdout.md) · [Notebook 75](../notebooks/75-context-holdout.ipynb) |
| **V7.10** | A shared word on nine objects weakens when the closest examples leave. The ink filter corrects 186 known cases and loses 28. [Study](shared-vote.md) · [Notebook 76](../notebooks/76-shared-vote.ipynb) |
| **V7.11** | Test 467 possible readings with one visual source removed per word. Wider crops weaken the prayer comparison. The reader separates 58 local matches from 96 catalogue clues. [Study](source-removal.md) · [Notebook 77](../notebooks/77-source-removal.ipynb) |
| **V7.12** | Withdraw the matching form on 7,977 known signs. Inspect stroke connections and compare longer wording on five surviving cases. No group qualifies for a new translation. [Study](form-transfer.md) · [Notebook 78](../notebooks/78-form-transfer.ipynb) |

## Further reading

[Patch Notes](../CHANGELOG.md) · [Results by study](../results/README.md) · [Evaluation](evaluation.md)

- [Archive sources and rights](sources.md)
- [Reading-order results](../results/reading-order.csv)
- [Phrase dictionary](dictionary.md) and [recurring signs](V3-Patch-4.md)
- [Offering terms](V3-Patch-5.md) and [the two white animals](animal-review.md)
- [How a catalogue gap can hide a known sign](V4-Patch-5.md)

This guide summarizes the archive’s research reports through V7. The project keeps full inscriptions, images, models and the working reader in the local research archive.
