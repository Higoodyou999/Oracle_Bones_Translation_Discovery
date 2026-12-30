# V7.3 · Wine measures, cattle terms and the limits of agreement

[Research guide](README.md) · [Notebook 65](../notebooks/65-roles.ipynb) · [Counts](../results/V7.3.json) · [Verifier](../tools/roles.py) · [Patch notes](../CHANGELOG.md)

**30 December 2026 UTC · No new decipherment.** Eight passage groups recovered the right broad category for 53 of 97 known spellings. One group recovered 32. That gain came with a warning. After the right category was removed, 35 spellings still received a consistent wrong answer. In one real passage, all three language methods picked an animal where a published parallel identifies a wine vessel.

## Two passages that change the analysis

### H30815 · A measure of wine

The reading 鬯五卣 (*chàng wǔ yǒu*) means **five vessels of aromatic wine**. The comparison is particularly useful because the archive already has 卣 (*yǒu*, a vessel) on H15795 in 鬯一卣 (*chàng yī yǒu*). A different number fits the same construction. The new review explains why this reading makes sense. The earlier reader already rendered the five vessels.

The [Chinese University of Hong Kong entry](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/searchExplain.php?andor=and&explain=%E5%81%87%E5%80%9F&h=&page=11) gives H30815 and a bronze parallel. The [National Museum of China](https://www.chnmuseum.cn/portals/0/web/zt/202106dayuding/) documents the Great Yu ding. Three Western Zhou texts in the dated reference set preserve the relevant wording. Those repetitions belong to a later formula. They add no new Shang objects.

The published example prompted the test. Its agreement with the model therefore has **no standing as a blind discovery**. The two bronze-trained image ensembles agreed after combining the two views. A rubbing-only comparison differed. H30910 and H35355 supply additional textual leads with insufficient image agreement. The reader preserves each occurrence separately.

### HD157.2 · An instruction

The catalogue combines the first graph with 牛 (*niú*, cattle). [Schwartz, *The Oracle Bone Inscriptions from Huayuanzhuang East*, HYZ 157.2, p. 186](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=196) gives 戠弜告 and reads it as 待勿告 (*dài wù gào*), **wait and withhold the report**. The preceding passage considers reporting to a superior. An instruction to wait fits that alternative. This is an editorial correction with a published source. The new note preserves the written graphs and leaves every unrelated 戠 (*zhí*) open.

These examples illustrate two risks. The class list can omit a word that fits the sentence. A single catalogue entry can also join more than one sign. Both errors can survive a high model score.

## What changed in the reader

The local rankings include **76 reviewed passages on 59 plates in 51 linked groups**. Twelve have revised wording. Twenty source views are available for comparison. The status of a passage, its position in a review list and the evidence for a new character are separate fields.

| Lead | Evidence gained | Reason for leaving it open |
|---|---|---|
| H4493 | Two grammar methods favor a rite in the individual passage. | Four groups in total. Pooled scores across them favor speech. Neither 宜 (*yí*) nor 燎 (*liáo*) wins the exact comparison. |
| H32673 and H32742 | Nine groups share an archive identifier. Seven provide usable text. | Two methods favor a rite, one a participant. Seven usable groups fall short of eight. Sharing a catalogue identifier does not establish visual identity. |
| H22698 | The role remains a rite across 26 usable groups. | The [earlier comparison](checks.md) distinguishes two ritual forms on one line. A role alone cannot select 祭 (*jì*, sacrifice). |
| H36002 | A wider window exposes a separate 牛 below the indexed position. | Both automatic checks missed the lower form. The wider view is a manual comparison, with no change to line order. |

A new translation requires an attested, clearly drawn usage that still lacks a defensible modern reading. The minimum screen is eight independently checked objects in at least three distinct contexts. Related fragments, drawings, rubbings, duplicate editions and copied formulas cannot be counted as separate discoveries. A catalogue gap, a person's name, a place or a published reading goes to a different review. The candidate must withstand the loss of strong examples and plausible competing words. Passing a count alone never qualifies a discovery.

## 1. Testing the language model

The text model predicts ten **proxy categories** derived from conventional archive readings. They cover animals, rites, other actions, numbers, time, modality, linking words, participants, phenomena and speech. An editor's conventional reading can have other uses. The target classes are a diagnostic vocabulary, with no separate manual grammatical annotation for each occurrence.

The center and every repeated instance of the target spelling are hidden. Related objects remain in one group. A local network embeds the visible positions on either side of the gap. A second network adds a gated representation of up to two nearby passages on the same face. It reads the passages separately. It never connects the end of one inscription to the start of another.

### Single contexts

The first model fit uses 17,991 known positions. Thirty-two held spellings give 1,067 tests on 679 linked groups. The strictest model also hides all held spellings from the neighboring vocabulary. The other conditions permit a held spelling as a known neighbor of a different target. No model sees it as a supervised answer in its own test.

| Input | First choice correct | Correct among selected |
|---|---:|---:|
| All held spellings hidden from the vocabulary | 338 / 1,067 | 212 / 499 |
| Local words | 359 / 1,067 | 261 / 610 |
| Local and nearby passages | 364 / 1,067 | 276 / 607 |
| Same network with passages from another object | 362 / 1,067 | 274 / 596 |
| Same network with other passages removed | 367 / 1,067 | 279 / 621 |

Thresholds were chosen on familiar vocabulary in separate tuning groups. Only 276 of 607 selected answers on unfamiliar vocabulary were right. Removing the other passages improved the total by three. The apparent benefit of adding nearby text to a different model is weak.

Three further rotations covered **100 other spellings and 5,219 positions**. Each target was scored in the rotation that withheld it. Local words recovered 1,757, local categories recovered 1,653 and the combination recovered 1,789. Mixing words with categories helped on 434 positions and hurt on 402. The net gain was 0.61 percentage points. Paired 95% intervals span zero both by linked group (−0.51 to +1.78 points) and by spelling (−0.85 to +2.59). The first 32 informed the experiment and are excluded from these 100.

### Repeated contexts

A reserve of 7,348 known positions from 1,052 linked groups lay outside training, tuning, the preceding slot tests and the active research list. This reserve includes bones with unresolved material elsewhere. Each spelling is scored by models that withheld it. Within a group, line completeness and visible context determine the representative. A fixed ordering breaks ties without seeing the prediction. Different visible left and right frames come first.

![A single group compared with eight groups and a missing role](../results/V7.3-roles.svg)

| Eligible cohort | One group | Three | Five | Eight | All available | Right among stable |
|---|---:|---:|---:|---:|---:|---:|
| 97 spellings | 32 | 40 | 51 | 53 | 59 | 35 / 46 |
| 52 with enough fully legible lines | 18 | 23 | 28 | 30 | 31 | 20 / 25 |

The same spellings appear in all columns of a row. Requiring complete lines leaves 2,514 positions before the eight-group minimum. The second row overlaps the first. Each spelling contributes one vote. In the full comparison, eight groups recover 28 lost by the one-group test and lose seven that it got right. The net gain is 21.65 points with a paired spelling interval of +10.31 to +32.99 points. The equivalent gain on the clearer set is 12 spellings. Differences of order, period and preservation still matter.

### A missing choice

A stable call requires three visible frames and agreement between all three methods. The same choice must win after dropping **each linked group** and **each whole frame** in turn. Even before removing a choice, eleven of 46 stable calls were wrong. One error assigned the animal role to 羌 (*Qiāng*). A component that resembles a sheep does not resolve the grammatical role.

| Choices available | Stable | Right | Wrong |
|---|---:|---:|---:|
| Original ten | 46 | 35 | 11 |
| Delete a deterministic unrelated choice | 48 | 37 | 11 |
| Delete the right choice | 35 | 0 | 35 |

This diagnostic removes one category from the stored scores of every method, renormalizes within each occurrence and repeats the stability check. It does not refit a model. Of 35 originally correct stable calls, **15 became stably wrong**. In the family containing the wine measure, all three methods select an animal across eleven usable groups. The menu has no vessel role. This is a plausible source of error. Other occurrences may genuinely have different uses.

## 2. Character shape and bronze training

The [paired OBIMD archive](https://huggingface.co/datasets/KLOBIP/OBIMD) supplies the visual control cases. The [EVOBC collection](https://huggingface.co/datasets/HaisuGuan/EVOBC) supplies only its bronze script subset here. Pixel checks and ambiguous headings reduce 41,475 screened images to a working inventory. The pipeline corrected 9,544 background polarity cases. After the remaining restrictions, the first fit used 12,119 paired oracle examples covering 352 supervised labels. The bronze condition included 4,729 extra eligible drawings. A separate family-removal experiment reduced those counts to 11,676 paired examples, 346 labels and 4,685 bronze samples.

The encoder uses residual convolutions on 64 × 64 inputs. Training rewards the right class and agreement between views. Each condition uses three seeds. The drawing and rubbing query the same reference gallery. A held label can have a gallery entry even though it supplies no supervised targets. This distinction is essential to interpreting recognition of an unfamiliar sign.

| First test on withheld labels | Oracle training | Added bronze | Gained | Lost |
|---|---:|---:|---:|---:|
| Local gallery, 291 choices | 501 / 719 | 494 / 719 | 35 | 42 |
| Bronze gallery, 3,224 choices | 55 / 721 | 89 / 721 | 53 | 19 |
| Two signs written together, both parts recovered | 17 / 136 | 20 / 136 | 4 | 1 |
| Two adjacent boxes, both parts recovered | 308 / 474 | 298 / 474 | 20 | 30 |

The next reserve contains 13,692 singletons on 1,898 new linked groups relative to this image experiment, with at most one occurrence per spelling in each group. Results below use only withheld labels represented in the respective gallery. The galleries differ in membership. The same sealed encoders were compared on identical eligible examples within each row.

| Additional test | Oracle training | Added bronze | Change in points | Group interval |
|---|---:|---:|---:|---:|
| Local, 27 labels | 1,537 / 2,118 | 1,567 / 2,118 | +1.42 | +0.19 to +2.65 |
| Nearest local reference removed | 1,451 / 2,118 | 1,491 / 2,118 | +1.89 | +0.62 to +3.15 |
| Bronze, 30 labels | 194 / 2,115 | 342 / 2,115 | +7.00 | +5.71 to +8.31 |

Bronze training helps the search against bronze references in both tests. Its effect on the local gallery changes sign. Even the improved larger-gallery result is only 16.2%. A first choice from that gallery cannot establish an identification on its own.

### The lower component and the animal reading

With an expected second part supplied, a window selector widened 900 of 1,593 adjacent examples. It also widened one of 160 already complete examples and nine of 1,593 trials with a deliberately wrong hint. These controls test placement. The two real misses on H36002 show why the original box and the surrounding photograph both matter.

A separate probe searched for 牛 (*niú*, cattle) and 羊 (*yáng*, sheep or goat). Across the original and family-withheld encoders it recovered 57 of 103 target examples with two false calls among 13,589 other signs. Both false calls involved 祥 (*xiáng*) in related language, a warning about shared components.

The disputed animal spelling occurs 36 times in 18 linked groups. The broad paired and bronze tests agree at four sites in three groups. Requiring separate local views, nearest-reference removal and a paired bronze match leaves two sites in two groups. Separate bronze views leave **none**. Results that change with inference precision or batch size do not count.

A [published red-cattle interpretation](https://m.fx361.com/news/2017/0703/16006701.html) and a [white-cattle interpretation](https://agri-history.ihns.ac.cn/scholars/weisi/weisi7.htm) already exist. The latter discussion describes an example with sheep and cattle components. [Luó Zhènyù’s earlier work](https://commons.wikimedia.org/wiki/File:SSID-13362499_%E5%A2%9E%E8%A8%82%E6%AE%B7%E5%A2%9F%E6%9B%B8%E5%A5%91%E8%80%83%E9%87%8B_%E4%B8%8A.pdf) gives a further historical check on pages 110–111 of the scan. Later color associations cannot turn these competing proposals into a new project discovery.

## 3. Bronze wording and historical sound

The text comparison used 122 retained lines in the [dated BIRD material](https://huggingface.co/datasets/wjhuah/BIRD). It compared two adjacent clues to the left, one on either side or two to the right. It did not cross punctuation or a gap. A second search allowed one number to stand for another.

Among 13,692 known positions, 616 returned a numerical-frame match. In 368 cases the search named only one candidate. **Eleven of those 368 were correct.** The two image ensembles returned 9,341 proposals with 4,614 correct. Exactly one position, H15795, passed both checks. A single correct agreement gives too little evidence to estimate the reliability of this intersection.

Of 903 reviewed image positions, 815 were eligible for the main-passage comparison. In the selected vessel family, 15 occurrences in twelve groups gave four unambiguous text candidates. Three suggested 卣, one suggested 告 (*gào*, report). Only the already published H30815 passed both modalities. It was seen before this audit.

The [Baxter–Sagart material](https://sites.lsa.umich.edu/ocbaxtersagart/) supplied a usable final for 3,626 of 3,859 retained headings under the study's conservative parse. A comparison can be compatible, different, indeterminate or absent. Twenty-three diagnostic pairs give 11, five, two and five outcomes respectively. Matching finals occur for 戠 and 特 (*tè*) but also for unrelated controls. 羊 and 黃 (*huáng*, yellow) pass the same check. The lookup did not supply a usable entry for 卣. These are limits of this lookup. Historical sound contributes no independent vote for the vessel or color.

## Evidence accounting and verification

The local study registered fourteen source pages and two pages for publication priority. Seven image streams were new, totaling 2,121,113 bytes. Other views reuse archive sources. The [Fudan join register](https://www.fdgwz.org.cn/ZhuiHeLab/Home) informed fragment checks. A proposed join neither creates an additional object nor licenses concatenating the inscriptions.

The GPU was an NVIDIA GeForce RTX 5070 Ti. Six base image fits, six family-removal fits, nine initial text fits and 33 additional text fits give 54 distinct jobs. Three word-only fits were reused in the rotations. The known benchmarks precede their corresponding unlabelled reviews. The deletion experiment and vessel comparisons were prompted by prior inspection. Earlier project use of an inscription is possible even when that group is entirely absent from the stated fit.

Run from the repository root with Python 3.10 or later.

```sh
python -B tools/roles.py
python -B tools/check.py
python -B -m tools.check
```

The [notebook](../notebooks/65-roles.ipynb) recreates the tables from anonymized outcomes using the standard library. Its 4,999-draw intervals use a fixed seed and resample whole linked groups or spellings. Small differences from local intervals reflect resampling and rounding. The intervals are descriptive. Some spellings share a bone, the comparisons are exploratory and no adjustment for multiple testing has been applied.

- `language.trials` stores a binary string and its multiplicity. Positions one to four indicate correct choices with one, three, five and eight groups. Positions five and six indicate a correct all-group choice and stability. The full cohort adds stability and correctness after removing an unrelated option, then stability after removing the answer.
- The grouped comparisons encode the number of trials, shared correct calls, gains, losses and multiplicity. Each row is one kind of observed group. The verifier expands the counts without reconstructing an identity.
- `vision.tables` reports drawing, rubbing and paired first-choice counts in that order. `search.vessels` gives positions, groups, unique textual answers, vessel answers, combined matches and matches already published.
- The verifier reruns the paired comparisons, checks the chart, and rejects corrupted outcomes, including an invented discovery. The public data support independent arithmetic checks. Training and inspection of the protected source images remain local under the [source policy](sources.md).
