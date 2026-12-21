# V5 Patch 20 · A missing ending, a suspect negative and a separate crack note

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-20.json)

**What changed.** The reader now proposes where a loose mark on HD454 belongs. It also flags one apparent extra “not” on H30528 and separates a recurrent notation from some divination questions. These are improvements to the reading of particular records. **No previously undeciphered word is claimed.**

## Where a mark belongs

The indexed second sentence on HD454 ends at 臣 (chén, retainer). A mark in the uncertain layer fits immediately after it. The leading reading asks whether to refrain from summoning a group of retainers. An extra word probably completes the proposal. The positive charge on HD454 and a similar charge on HD34 have the same intervening mark. The day after Jǐyǒu in the traditional cycle is Gēngxū, the day named on HD454. Day names repeat, so the parallel cannot establish one historical event.

The four layout fits and the nearest-endpoint rule all choose the second line. The mark is about 79 image pixels from that endpoint, over 900 from its closest rival. It clears the separate-mark cutoff. Both [Schwartz, HD454.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=373) and [Sun Yabing, example 11b](https://www.aisixiang.com/data/190945.html) print a sign in that position. Their readings were visible when this specific placement was tested. It is a directed check against a pre-existing proposal.

| Supplied task | Held examples | Learned | Simple comparison |
|---|---:|---:|---:|
| Return a hidden final sign to a line | 242 | 238 | 230 nearest |
| Same task, household subset | 26 | 26 | 26 nearest |
| Match two dated headers to their charges | 39 | 39 | 39 nearest |

The learned placement recovered nine and lost one relative to the nearest rule. A stricter acceptance rule retained 205 endings, 202 correctly placed, and attached one of 75 separate marks in error. The 95th percentile threshold came from 73 isolated marks on calibration objects. H30732 illustrates a limit. Distances and the four scores agree with the indexed pairings. [Sun, examples 33a and 33b](https://www.aisixiang.com/data/190945.html), gives the opposite pairings. Month ownership was outside this test.

## What may have been mislabeled

On H30528 line 4, the first of two 不 (bù, “not”) labels looks like the recurring graph on neighboring lines. Across 1,323 usable positions of 1,330 labelled bù, the difference in favor of that family over ordinary bù was largest here in the drawing, the rubbing and the joint view. The other five negatives on H30528 favored their original class. Four positions elsewhere also raised flags. Some include clipped or difficult images. They remain unchanged.

The views share source images. The comparison included 401 bù positions on fitting groups, where the model had learned **other** words. The full inventory is descriptive. No bù target entered optimization and H30528 was wholly reserved. Training, development, reference, calibration and control groups were separated. The same group was excluded from its own shape references. The targeted comparison was motivated by inspection and published parallels. [Sun’s H30528 discussion](https://www.aisixiang.com/data/190945.html) also recognizes the repeated act and calls attention to difficult placement.

Known forced choices produced 406 agreements and 401 correct among 434 comparisons on 226 positions. The same positions could appear in several comparisons. That score cannot estimate precision for rare catalogue errors. The disputed mark does **not** clear the stricter word-identification threshold.

## Layout and grammar disagree

The phrase 不冓雨 (bù gòu yǔ) concerns not encountering rain. The [CUHK entry for 冓](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%86%93) supports the encounter reading. Avoiding rain during a royal action need not imply making it stop. There are 38 matching strings in the indexed text, 34 at the end of their entry. The reader counts 37 uninterrupted sequences because H30531 skips a position before rain.

Six networks trained in both directions on 9,852 ordered passages with H30528 set aside. They scored supplied endings against alternatives that exchanged the final two three-sign blocks. We held out complete groups and excluded duplicated test charges and exact six-sign endings in either direction. A second evaluation hides one sign in the same cases. Five geometric models used only coordinates and box sizes.

| Correct out of 174 | Intact | One word hidden |
|---|---:|---:|
| Two-sign frequencies | 156 | 154 |
| Neural grammar | 169 | 165 |
| Positions alone | 174 | 174 |
| Sum of grammar and positions | 173 | 174 |

The obscured test retained the same sign boxes. These are two-choice tasks on supplied passages, with no estimate of whole-image performance. The default order engine stays unchanged. On H30528 line 3, all six language models put the rain phrase last. All five layout models retain the index order. Both remain visible. On line 4, five of six language models prefer the proposed label correction. Adjusting for how often each sign occurs raises this to six. On known comparisons, this adjustment helped rarer words (511 to 860 correct out of 959) but hurt true negatives (157 down to 134 of 157).

## The sign after the king

The indexed family has 53 sentence positions on 43 registered groups. HD454 adds an unplaced example on an already counted object. H30528’s apparent label error and HD372’s disputed mark remain separate comparisons.

The first context models treated all 16 positions immediately after “king” as an activity. They got only 39 of 99 broad categories right in that slot on known words. Overall, they got 1,873 of 4,109 broad and 1,502 narrow categories right. They recovered only one of 23 known performance words in the narrow category. This is weak evidence for any precise activity.

On HD391, four disputed marks differ from two ordinary 舞 (wǔ, dance) marks. All eight cross-group comparisons were less similar than all seven within-group comparisons by drawing and paired features. The separation is small in the paired view. A known-word test chose the same sign over a nearby different one in 816 of 873 drawing comparisons. A distinct graph could still refer to a ritual performance.

[Schwartz on HD391](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=339) proposes banquet preparation. [Sun](https://www.aisixiang.com/data/190945.html) proposes lodging people and discusses a royal dance rite associated with stopping rain. On [HD262](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=269), both allow selection of people in a libation context. This is a possible participant role. The specific people, sound and word remain unresolved. The separate bird sign after the auspiciousness formula on H5280 also supplies a new contextual month comparison with H5281.

## Separating a question from a crack note

A negative formula occurs at 17 indexed positions on 16 objects. Searching outside the sentence index located 14 additional instances on 14 other groups, including H9055. All 14 are in the archive’s outcome layer. Thirteen preserve the three-mark pattern. Two occur after another short notation. Among sentence entries 15 are complete. All 28 complete groups run horizontally in one direction or the other.

That distribution helps explain H12222. The main question is whether it will stay dry on Jǐsì evening. The second negative probably begins a comment about the divination. It need not reverse the weather question. Compare the positive rain question on H12006 and the burning rite for the River on H14570.

The [dataset description](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128845/) distinguishes ancillary notes and sentence text. The catalogue suggested this hypothesis and supplies its labels. A mark classified as an outcome need not describe what subsequently happened. [NTU’s overview](https://case.ntu.edu.tw/blog/?p=43990) includes a short formula written 不啎黽. The archive gives the final spelling 鼄 (zhū). [Modern spelling evidence](https://dict.variants.moe.edu.tw/dictView.jsp?ID=115157&powerMode=2) does not justify translating an animal into this divination note. The proposed parallel and the resemblance of some upper components to 午 (wǔ) do not establish the disputed word.

A spacing classifier trained on pairs flagged 8 of 9 known three-sign outcomes and 35 of 788 ordinary endings, including 1 of 29 beginning with a negative. On the target family it flagged 11 of 15 complete sentence groups but only 3 of the 13 classified as outcomes. The layout signal often fails on this kind of annotation.

## Visual controls and scope

The first visual and grammar tests preceded the external comparisons. After finding the extra annotation records and the published parallel, we trained three new encoders on 10,065 paired signs from 253 labels. We reserved all 30 groups of the negative pattern, both studied families and the comparison objects. Thirteen comparator classes including 午 and 至 were excluded as training targets. We stopped an earlier setup that had mistakenly excluded empty labels as well. Its partial weights and split contributed no results.

In a 537-label gallery, unseen training labels had separate, labelled references. First place was correct on 1,579 of 2,198 drawings, 839 rubbings and 1,431 paired views. The strict drawing cutoff accepted 90, of which 87 were right. It accepted one of 433 labels absent from the gallery. Adding two provisional families put the royal family first on 15 household drawings including the loose mark. The short-note family matched 12 of 14 additional note drawings, 2 rubbings and 8 paired views. No studied word earned automatic acceptance.

The local reader adds 52 interpretations on 39 objects, 438 position notes, 89 comparisons and 19 phrases for a total of 295. Its evidence ranking is editorial. All 17,150 historical passage ranks, 196 verification records and place holds are preserved. Modern Mandarin pinyin is a reading aid. Unassigned sounds remain blank. HD280 and H33348 remain the only active unknown-sign entries. The public release includes aggregate checks. Source images, full transcriptions and model files stay local.

[← V5 Patch 19](V5-Patch-19.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 21 →](V5-Patch-21.md)
