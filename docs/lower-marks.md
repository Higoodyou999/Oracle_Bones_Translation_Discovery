# V7.4 · The lower mark on H32673

[Research guide](README.md) · [Notebook 66](../notebooks/66-lower-marks.ipynb) · [Results](../results/V7.4.json) · [Verification](../tools/lower_marks.py) · [Patch notes](../CHANGELOG.md)

**30 December 2026 UTC.** The writer is considering a rite for Father Ding. Two verbs could occupy the position. The visual comparison favors a form associated with **燎** (*liáo*, to burn as an offering). The broader grammar comparison favors **歲** (*suì*, here a sacrificial rite). The bronze drawings disagree with the oracle drawings, and the grammar test weakens in nearby inscriptions. The reader leaves the verb open.

The result changes the order of the research list. H32673 comes first because a reader can check it against two close alternatives and another passage on the same plate as a related form. That priority measures the value of a comparison. It carries no estimated probability of decipherment.

## The two contrasts that matter

### One recipient, different rites

The words 于父丁 (*yú Fù Dīng*, for Father Ding) make a useful comparison possible. A date and a divination precede a disputed action. The ancestor follows it. The phrase identifies the recipient much more securely than the action.

| Plate | Relevant observation | Consequence |
| --- | --- | --- |
| H32673 | The inquiry on 丁未 (*dīngwèi*) names Father Ding. A libation and one 牢 (*láo*, a livestock unit) also occur. | A ritual interpretation is reasonable. The next words already contain 丁 (*dīng*). |
| H32674 | A recognized 尞 (*liáo*) appears before the same recipient. | A burnt offering fits this position. |
| H32668 | A recognized 歲 (*suì*) appears before the same recipient. | The same grammar admits another ritual action. |
| H32645 | One inquiry has the unresolved form. Another, concerning Xiao Ding, uses a recognizable 歲. | A nearby writer could draw a distinct sign for the proposed word. Any variant explanation has to account for this difference. |
| H32742 | The sign occurs by a libation and a livestock count. The individual context favors 尞. | The recurring shape does not license an automatic replacement in every line. |

A narrow translation of H32673 is **丁未日占卜，考慮為父丁舉行祭儀** (*Dīngwèi rì zhānbǔ, kǎolǜ wèi Fù Dīng jǔxíng jìyí*), “A divination on the dīngwèi day considers performing a rite for Father Ding.” This renders the part of the line whose meaning is reasonably clear. The word 祭儀 (*jìyí*, ceremony) is explanatory modern Chinese. It is absent from the list of assigned ancient spellings.

### One sign or two marks

The lower part looks like a small box. On H30937 and H30981 a comparable shape occurs below a catalogued 尞 near 祼 (*guàn*, a libation). The archive separates the lower box from the main sequence. Counting those two cases would silently assume the very boundary being tested. We keep both outside the pooled result. H32691 and H32692 also share a linked group. They provide one comparison between them.

A further hazard lies in published type. A [discussion in the Feng Chia journal, printed p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) uses 杏 (*xìng*) as a convenient printable form in the discussion of this rite. The [Tsinghua comparison](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=3) helps explain the editorial notation. A search engine can find the modern graph for apricot. That does not establish a fruit word on the bone. The relationship to a 歲 rite has a history in earlier scholarship. Neither that comparison nor a normalized spelling qualifies as a new translation by this project.

The [CUHK discussion of 尞](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%B0%9E) explains the historical association with burning. V7.4 compares catalogue 尞 with the reference heading 燎 only in a defined positive test of shape. It preserves the two spellings in every record.

![The gain in drawing retrieval and the loss in grammar performance with an entire catalogue range withheld](../results/V7.4-comparison.svg)

## Source selection and reuse

**New drawings.** Mengru Wang, Yu Cai, Li Gao, Ruichen Feng, Qingju Jiao, Xiaolin Ma and Yu Jia published [*Study on the evolution of Chinese characters based on few-shot learning*](https://doi.org/10.1371/journal.pone.0272974). The publisher supplies the [S1 Dataset](https://doi.org/10.1371/journal.pone.0272974.s003) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We retained original files locally and computed the comparisons described here. This repository contains derived counts. No reference image is distributed with this report.

There were 970 folders and 4,843 images in the source. Of the folders, 764 supplied both early stages. Family identifiers use the entire folder name. A numeric suffix alone can repeat. A handwritten crosswalk of the early and later views, checked against the folder pronunciation, supplied provisional traditional comparison labels. Modern images did not enter a fit. A folder expresses an editor's view of a relationship. It is possible for that relationship or a crosswalk entry to be wrong.

We checked bytes against 22,688 existing files of the relevant sizes. We also compared normalized silhouettes, including their reflections, against 122,995 earlier reference images from [EVOBC](https://huggingface.co/datasets/HaisuGuan/EVOBC) and against one another. The screen uses a 48-pixel comparison, smoothing of 1.24 and a similarity cutoff of 0.959. A retrieval check recovered a corresponding image for 600 of 600 altered examples. It returned the original row in 599. Those controls establish sensitivity to the tested changes. They cannot eliminate all similar drawings or editorial dependence.

| Reason a pair was set aside | Folders |
| --- | ---: |
| Uncertain label | 16 |
| Resembles an existing reference | 269 |
| Resembles another new pair | 11 |
| Distinct folders removed after overlap | **280** |
| Pairs kept | **484** |

The three flags overlap. The 968 retained images occupy 7,059,190 bytes. The comparison uses 48 pairs during fitting, 46 to choose parameters, 382 for the held test and eight for neither stage because of overlap. An edited drawing is a visual aid. These 484 pairs supply zero new physical confirmations of the disputed word.

**Rubbings.** A separate review kept five private reference images from the [Kyoto University oracle bone collection](https://chise.zinbun.kyoto-u.ac.jp/koukotsu/) after checking for previously held images. They occupy 4,043,207 bytes. The five references did not enter model training, the public files or the independent support count. Their acquisition does not imply permission to redistribute them.

**Known signs.** The [OBIMD archive](https://huggingface.co/datasets/KLOBIP/OBIMD) supplies paired images, positions and catalogue readings. Different views of an inscription stay together. The splits account for connected sources and repeated contexts. A catalogue reading is a target for an experiment. It remains open to revision by an edition or by inspection of the original.

## Three training experiments

The local RTX 5070 Ti ran 15 fits. We trained new weights for each study, used the known tests before the corresponding open review and checked saved models against their restored outputs. The maximum observed change on the restore checks was zero. This describes the restore checks only. It does not imply that independent training is deterministic.

| Experiment | Fits | Steps per fit | Primary unit in evaluation |
| --- | ---: | ---: | --- |
| Visual variants and masked context | 3 | 1,700 | Spelling with a different recorded form |
| Early drawings with and without layout targets | 6 | 1,350 | Paired drawing family |
| Local words with and without role information | 6 | 1,750 | Masked position on a linked source |

The later reference-based grammar test reuses the frozen text representation in one arm. The explicit grammar comparison uses no trained visual or language weights. It cannot be credited to additional GPU training. Separate studies use different splits and can revisit the same catalogue. The term *held out* describes a particular fit, its references where specified, and its evaluation. It cannot mean that a sign has never appeared in an earlier project study.

### A recorded form the model did not train on

The first experiment uses 6,825 fitting positions, 3,188 connected groups and 205 labels. Its sampling favors a different recorded subtype for a second example of the same spelling. Separate drawing and rubbing inputs are rendered from the recorded boxes. A centered passage hides the answer. An optional neighboring passage hides the corresponding position. The model learns a visual comparison, spelling classification and agreement between paired representations. A development panel selects the score cutoff by removing the correct answer.

For each of 35 test spellings we use six reference examples and four queries of another recorded form. The choice set contains 91 spellings. The score is counted once per spelling. The 140 query images are correlated within a spelling. A recorded subtype can reflect a labelling convention as well as a genuine graphic variant.

| Evidence | First choices correct out of 35 |
| --- | ---: |
| Drawing | 24 |
| Rubbing | 17 |
| Grammar | 6 |
| Paired visual comparison | 26 |
| Joint ranking | 27 |

At the initial cutoff the joint ranking accepted 18 and got 16 right. The two errors included 艱 (*jiān*, difficulty) read as 兄 (*xiōng*, elder brother) and 㘡 confused with 田 (*tián*, field). A subsequent arrangement check flagged both, along with four of the 16 correct cases. It was examined after observing the errors, so the twelve surviving decisions are a retrospective diagnostic. A new test would be needed to estimate the prospective value of that check.

A stricter screen requires a stable leader, visual agreement and a place among the five best grammatical comparisons. Only four spellings passed. All four were right. Removing a correct choice left three ordinary passes and no strict pass. On 20 real outsiders there were three ordinary passes and one strict pass. The latter confused 牝 (*pìn*, female animal) with 牛 (*niú*, cattle). An experiment can look excellent on artificial omissions and still confuse a real sex marker with a species.

The same screen examined 158 groups of unresolved catalogue forms. Twenty-seven had at least eight usable occurrences. Only three groups at any support level met the strict comparison rule. No group combined that rule with eight sources and three contexts. A missing catalogue mapping by itself would still require an independent check of the sign's status.

### Retrieval across the two writing traditions

The second experiment compares a visual matching model with one trained to predict the arrangement of marks. A development ranker combines embedding similarities with observed and estimated counts, location information, distributions and projection profiles. It uses nonnegative weights and the same rule in both directions. The held test contains 382 paired entries.

| Evidence | Bronze first | Oracle first | Both first | Bronze top five | Oracle top five |
| --- | ---: | ---: | ---: | ---: | ---: |
| Image matching | 130 | 119 | 92 | 200 | 198 |
| Layout training | 129 | 117 | 96 | 207 | 196 |
| Combined | 141 | 126 | 105 | 215 | 213 |

The combined score gained 22 and lost 11 when searching the bronze drawings. It gained 25 and lost 18 in the reverse search. Keeping the two outcomes on each family together gives a mean change of **+2.36 percentage points**, with a 95% interval from **−0.13 to +4.84**. The training report uses 4,999 paired resamples. The notebook enumerates the empirical distribution of the sum of the 382 pair differences, conditional on the fitted scores.

Real inscriptions give a different task. Of 61 held identities, 32 matched using the oracle references and 24 using the bronze references. Combining the references produced 34 correct decisions, with five gains and three losses against the oracle comparison. The two sources agreed 25 times and were right together 18 times. With the right choice removed they still agreed 15 times. The reference sets share an editorial origin. Agreement is useful for inspection and insufficient for verification.

### A physical test of the boundary

We selected whole signs with an internal gap and actual pairs in the original order. Each case comes from a different linked group across the main sets. The first spelling stays out of both visual fits. The lower sign in a real pair may be familiar. We screened exact and reflected matches and excluded 12 cases close to fitting images. The remaining 483 controls comprise 35 single signs, 369 true pairs and 79 known 尞 cases. Of the 369 pairs, 366 also met the tighter gap condition.

The image test compares an original crop with the regions either side of the separation. It does not redraw a damaged character. In the single-sign condition the answer refers to the whole sign. In the two-sign condition the expected answer refers to the first sign only. That deliberate asymmetry measures the risk of recovering a plausible word from an incorrect box.

| Group | Full image | Upper | Lower | Full and upper correct |
| --- | ---: | ---: | ---: | ---: |
| 35 single signs | 12 | 3 | 1 | 1 |
| 369 real pairs | 23 | 162 | 0 | 20 |
| 366 close pairs within that sample | 22 | 161 | 0 | 20 |

Only 15 of 79 known 尞 examples placed 燎 first. Thirty-seven placed it in the top five. A failed comparison with this particular reference is weak negative evidence. Equally, the twenty true pairs that preserved a correct first choice demonstrate that recognition can succeed despite a wrong boundary.

## Shang grammar under a harder test

The first language comparison trains on 12,928 positions from 3,715 groups and 295 other spellings. The candidate and outside spellings are withheld together with their recorded aliases. The mask covers 46 linked spellings. The reference panel contains ten examples for each of twelve possible actions. A further twelve examples of each action and four outside words make 192 queries. All 312 reference and test groups are separate from fitting.

Using the full window, the plain language comparison recovered 45 of 144 supported words. Adding roles recovered 37. For the contrast between 尞 and 歲 the corresponding results were 14 and 12 out of 24. The extra information was unhelpful in this setting. We retained those results and designed a further test with more examples per candidate.

### A larger reference set

The next comparison excludes the earlier registry, fitting cases, open groups and already inspected alternatives. We use a single masked position per linked group and per normalized main context. It keeps 997 supported words and 263 outsiders. Five folds separate each query from its references. Twelve actions are available. The outsiders remain absent from every reference set.

A lexical comparison retains visible neighboring forms. A second uses relative roles, counts, magnitude, kinship, dates and positions without the raw words. A third uses the fixed neural representation. A fourth averages the scores for the latter two. A fifth conceals the words immediately beside the gap. None receives the catalogue number. The explicit comparisons center on the support examples with equal total weight per class. A shared covariance estimate uses fixed shrinkage of 0.65. A fixed score of one is a diagnostic cutoff, with no probabilistic interpretation.

| Representation | Correct of 997 | Mean recall across 12 words | Above cutoff with an outside word, of 263 |
| --- | ---: | ---: | ---: |
| Visible words | 519 | 42.8% | 200 |
| Explicit grammar | 458 | 39.1% | 223 |
| Frozen encoder | 405 | 31.9% | 240 |
| Explicit and encoder | 472 | 38.6% | 204 |
| Flanking words hidden | 367 | 30.0% | 233 |

The lexical baseline is strongest for twelve choices. With the correct answer removed from a supported example, the grammar score still exceeded the cutoff on 608 of 997. A narrow two-choice test can therefore be informative about a contrast while badly overstating our ability to identify an unknown verb in an unrestricted passage.

### Holding out the catalogue neighborhood

Across five folds, the explicit grammar comparison distinguished the two ritual actions on **213 of 256** known examples. With the two classes weighted equally, that is **82.6%**. We then removed H30000 through H33999 from the reference pool and tested that range. The result fell to **43 of 60**, or **70.0%** with equal weights. A catalogue range can contain related material. It does not define a historical period or a particular hand.

The range test uses only explicit features. The trained encoder may have encountered other words in that interval. Class-by-class resampling with fixed predictions gives a central 95% interval of 77.7–87.3% across groups and 55.6–83.3% for the held range. The intervals omit uncertainty from rebuilding a reference panel or refitting a model. The predeclared lower limit had to exceed 65% in both tests. The harder test failed it.

## Old Chinese sound and independence

The sound check combines an unambiguous [Baxter–Sagart](https://sites.lsa.umich.edu/ocbaxtersagart/) final with the same four-digit [kGSR](https://unicode.org/reports/tr38/#kGSR) series and a common explicit [kPhonetic](https://unicode.org/reports/tr38/#kPhonetic) class. It preserves letter suffixes, ignores indirect links and keeps absent or uncertain evidence separate. It tests compatibility between recorded graphs. It never invents a pronunciation for an unresolved mark.

The bronze positive set consists of documented graphic relationships in [BIRD](https://aclanthology.org/2025.emnlp-main.1073/). Those include other types of association besides phonetic relationships. The later control uses [character formation data](https://zenodo.org/records/3246393). We used disjoint endpoints and exchanged partners within the same final. Alternative pairs had to be absent from the relationship lists and direct variant records. They remain unlisted comparisons, which can include genuine historical relationships.

| Matched set | Pairs per side | Evaluable per side | Recorded link retained | Swapped link retained |
| --- | ---: | ---: | ---: | ---: |
| Yin | 0 | 0 | — | — |
| Western Zhou | 90 | 84 | 52 | 4 |
| Later dictionary | 412 | 388 | 353 | 1 |

The first row is missing evidence. The later sources can inherit the same scholarly conventions as the indices. Agreement therefore supplies no extra archaeological witness. For 戠 (*zhí*) and 特 (*tè*) the reconstructed final fits, yet the indices disagree. For 尞 and 燎 both indices agree, but the final comparison is indeterminate under the conservative parse. The unresolved graph remains without a secure sound. Modern pinyin in the reader is a guide to the modern translation.

## Returning to H32673

Nine catalogue positions contain the form. H30311 and H30671 are too short for the main comparison. A partial image on H30333 was too close to a fitted example. Six cases remain, on H30304, H30692, H30940, H32645, H32673 and H32742. The two disputed separated boxes remain separate.

| Reference set | Individual wins for 燎 | Rank on whole crop | Rank on upper part | Rank on lower part |
| --- | ---: | ---: | ---: | ---: |
| Oracle | 5 of 6 | 1 | 9 | 279 |
| Bronze | 0 of 6 | 6 | 2 | 234 |
| Both | 3 of 6 | 1 | 2 | 268 |

The bronze comparison puts 武 (*wǔ*) first for the whole shape. There is no basis for translating that resemblance as a martial action. Removing the box helps one reference set and hurts the other. The oracle result survives omitting each of the six occurrences. The two traditions still fail to converge.

The larger grammar comparison favors 歲 on four cases and 尞 on H30692 and H32742. Pooling the six selects 歲 every time a single source is omitted. It also selects 歲 after removing the nearest reference to each candidate. The strongest textual and visual explanations therefore diverge. An earlier comparison to a 歲 rite is already in print. The appropriate result is **a ritual action with the exact verb unresolved**.

## Reproduction and limits

Run `python -B tools/lower_marks.py` from the repository root, then `python -B tools/check.py`. [Notebook 66](../notebooks/66-lower-marks.ipynb) contains eleven executed calculations. The public verifier rebuilds the figure, compares paired successes, enumerates uncertainty intervals, checks class totals and exercises six deliberate corruptions. The original random draws and exact enumeration can differ slightly at an interval endpoint. The decisions coincide.

The public results omit identifying rows, transcriptions, crops, restricted material, checkpoints and embeddings. Recomputing these tables is distinct from fitting the models. The local release retains the source receipts, held sets, scores, restoration checks, original images and the installation recovery procedure.

The six-tab reader now includes 31 passage reviews on 29 plates from 28 linked groups, with 15 revised Chinese, pinyin and English interpretations. The original characters and order remain intact. The change assigns **no new modern word**. A viable identification would require sufficient independent examples in several constructions, a resolved physical boundary, controls for competing words and convincing rejection of unseen alternatives.
