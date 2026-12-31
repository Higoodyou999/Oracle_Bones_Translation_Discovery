# Seven locations and the mark below the sign

[Home](../README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 68](../notebooks/68-folios.ipynb) · [Anonymous outcomes](../results/V7.6.json) · [Calculation checks](../tools/folios.py)

**V7.6 · 31 December 2026**

A drawing of a particular cut can be remarkably distinctive. Learning those details helped retrieve the exact rubbing in 1,192 of 1,494 trials. With the exact cut removed, the same model recognized the spelling on another bone less often. We kept the two tasks separate in the reader. No proposed translation met the evidence standard.

![Five matched comparisons for exact cuts, another bone, early prints, grammar and bronze scores](../results/V7.6-comparison.svg)

## Two adjacent marks on H10817

The short catalogue line reads 貞勿□擒 (*zhēn wù □ qín*). The legible words give the frame “Inquiry … do not … capture.” The intervening sign has no secure grammatical role. The gap occupies **box three**. Ye Yuying’s [discussion](https://www.fdgwz.org.cn/Web/Show/329) and its [illustration](https://www.fdgwz.org.cn/Web/Show/articles/0801/0062/image065.jpg) concern the bird in a net in **box four**. The initial review transferred that identification one position too far. The correction withdraws the attribution from the enclosed form. Neither the modern catalogue label 擒 (*qín*, capture) nor a discussion of 離 (*lí*) resolves the preceding sign.

The reader stores a plate, a position, an image region, the two flanks of the text and the exact position discussed by each reference. A catalogue character count can be misleading. On H35903, 祖甲 (*Zǔ Jiǎ*, Ancestor Jia) occupies one box. The site following it is box eight even though a transcription places it at character nine.

| Plate | Outline in the printed index¹ | Evidence and limit |
| --- | --- | --- |
| H10817 | 57.9-1 | Both image searches located the enclosure. The cited illustration belongs to its neighbor. |
| H18220 | 89.7-1 | Both searches located the stroke before 王 (*wáng*, king). Its boundary and grammatical role remain uncertain. |
| H13573 | 82.3-1 | The form before 寢 (*qǐn*, chamber) already has [competing proposals](https://www.bsm.org.cn/forum/forum.php?extra=&mod=viewthread&tid=12969). The discussion is evidence of priority only. |
| H258 | 59.2-2 | A catch after 獲 (*huò*, take). [Wang Ziyang, example 14](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=6) reports an earlier 魚 (*yú*, fish) proposal. [Campbell, example 27](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0CC7BBDF8C61D567EE49A706A0011CA2/9781107197619c6_178-211.pdf/violence-and-shang-civilization.pdf#page=29) leaves the object open. A subsequent count does not identify the catch. |
| H31994 | 100.1-1 | 其□眾 (*qí □ zhòng*, a possible action involving people) allows a comparison with 集 (*jí*, gather). H31995 repeats the formula. Mobilizing people is an [earlier interpretation](rejection.md). [Zhu Fenghan’s collected study](https://www.fdgwz.org.cn/Web/Show/10942) addresses 眾. Neither the shared frame nor that history establishes the exact character. |
| H35413 | 62.8-1 | A damaged rounded mark before 祭 (*jì*, sacrifice) differs at the base from the comparison on H6559. |
| H35903 | 6.5-2 | The target follows 祖甲 and precedes 亡尤 (*wáng yóu*, no misfortune). The first visual result came from another fragment on the leaf. |

¹ The [1923 appendix](https://commons.wikimedia.org/wiki/File:SSID-13362450_%E6%AE%B7%E8%99%9B%E6%96%87%E5%AD%97%E9%A1%9E%E7%B7%A8_%E5%BE%85%E5%95%8F%E7%B7%A8.pdf) is a locator. Each reference gives the scan, column and drawing. Historical uncertainty in that edition says little about present scholarly status. The seven rows describe different signs.

## From a page to a position

Eight historical volumes supplied 814 pages. We omitted 18 covers or blanks, reused five exact pages and retained 791 new image streams (174,166,627 bytes). We used printed outlines and locators to search, with **zero added model labels**. A separate comparison library grew from 1,007 to 1,767 sheets, including material already held in the archive. It contains 6,202 regions and 69,351 candidate cuts. The two inventories overlap and must never be added as independent sources.

A local-feature alignment recovered 61 of 61 known pairs and accepted none of 122 easy unrelated comparisons. These controls do not cover every fragment or near reprint. Of 1,330 candidate alignments, 527 were previously listed. A second check flagged 36 overlapping windows and 117 possible reprint pairs, 102 reciprocal. Each impression of one object keeps the same evidential weight even when it appears in several books.

For 192 selected unresolved positions, the fragment aligned in 44 cases, 43 positions lay inside the view, and 29 received a local placement. Sixteen had both a placement and an index nomination. Seven agreed on the citation. Only **H10817 and H18220** passed the strict location check. The broader pool of 582 includes those 192. Neither pool is a count of genuinely unidentified words.

## A fairer test of missing readings

Twelve networks were fitted locally on an RTX 5070 Ti. Three trace models learned to retrieve a particular cut, three models learned to compare masked context and shape, and six cross-script models compared plain ink with added stroke and cavity features. The first two studies used 8,526 pairs on 3,387 linked objects across 202 fitting spellings. Cross-script fitting used 7,979 pairs on 3,292 objects and 4,225 bronze references for 177 fitting spellings. We removed 273 duplicate and 35 conflicting bronze records in preparing that subset.

The 174 test spellings and the 1,494 linked objects in the main test were held out of these fits. Earlier experiments had already used this benchmark. The comparison is retrospective. A second screen removed 48 related examples and one weak image from 943 possible additional positions. The remaining 894 positions span 527 additional object groups. They can share labels, hands and styles with earlier evaluations.

| Paired test | Earlier first | Later first | Gained | Lost | 95% sensitivity in percentage points |
| --- | ---: | ---: | ---: | ---: | ---: |
| Find the exact cut, 1,494 | 931 | 1,192 | 306 | 45 | +15.12 to +19.91 |
| Same spelling on another object, 1,409 | 1,079 | 890 | 74 | 263 | −16.84 to −10.24 |
| Locate the cut in a historical print, 585 | 361 | 401 | 58 | 18 | +3.78 to +9.50 |
| Add masked grammar to learned shape, 1,409 | 719 | 829 | 143 | 33 | +5.16 to +10.68 |
| Add bronze scores to that comparison, 1,409 | 829 | 829 | 23 | 23 | −1.08 to +1.03 |
| Add vertical spacing, 1,409 | 829 | 836 | 17 | 10 | −0.25 to +1.28 |

Each row compares two predictions for the same cases. The notebook draws 4,096 bootstrap samples of whole headings, or linked objects for prints, and weights each query equally within each sample. Intervals describe variability under that grouping assumption. They do not account for past model selection or settle a reading. A separate equal-heading calculation gives **+5.49 points** for grammar and a smaller interval of +2.64 to +8.39. The difference reflects frequent signs contributing fewer votes.

The grammar model sees up to four positions either side within the passage. The center stays hidden. Visible lexical anchors are restricted to the fitting vocabulary. Date, kinship, number, ritual, polarity and other cues remain distinguishable. A direct drawing search still recovered 1,015 of 1,409 supported spellings, ahead of the learned combinations. Neither number measures the accuracy of an English translation.

### The answer-removal check

The original selection rule allowed at most one false answer in a hundred on development data. It failed on the held set. In the ordinary test it chose 103 answers, including 96 correct, six wrong despite a reference, and one without a reference. When we removed every occurrence of each true spelling and its listed aliases and recomputed the ranking, the model still offered 25 answers in 1,494 trials. The 85 original singletons stay in this test. We kept the failure in the record.

| Additional conditions in order | Held correct / 1,409 | Held false after removal / 1,494 | Additional correct / 444 | Additional false after removal / 894 |
| --- | ---: | ---: | ---: | ---: |
| Original choice | 96 | 25 | 33 | 11 |
| Agreement between independent view scores | 83 | 22 | 26 | 10 |
| Survives loss of closest example and shared frame | 52 | 13 | 13 | 3 |
| Grammar score at least 0.17 and within top tenth | 30 | 4 | 2 | 0 |
| Same spelling among first 25 bronze results | 17 | 1 | 1 | 0 |

The last two rules fell below the minimum of twelve correct additional decisions. Even the final held rule selected one unsupported singleton. Zero errors on the deletion experiment can accompany near-complete abstention. In the open search, H2068 resembled 羊 (*yáng*, sheep), but the image met a damaged edge and the grammar placed it 226th of 550. No site passed.

## Eight examples and one bronze image

We selected one example from each of eight object groups across at least three masked patterns. This experiment assumes that their grouping is correct. We searched 17,060 bronze tiles under 3,256 headings. Of 67 eligible held spellings, 13 had no entry. On the same 54 available spellings, the first example recovered 14. Averaging eight recovered 21, with seven gains and no losses. Four of 16 available additional spellings also rose to first. This measures agreement with a known spelling under a supplied grouping.

A gated comparison used 127 dated [BIRD](https://huggingface.co/datasets/wjhuah/BIRD) texts, 11 Yin, 29 early and 87 later Western Zhou. Two neighboring positions had to align within one clause, at least one literally. The earliest parallels carry the most weight. Later text added one first-place result on the 54 held spellings. A separate Old Chinese check compared only documented relationships between already labelled items. It required compatible reduced finals in [Baxter and Sagart](https://sites.lsa.umich.edu/ocbaxtersagart/), matching [Unihan](https://unicode.org/reports/tr38/) `kGSR` series and explicit `kPhonetic` groups including suffixes. The screen retained 0/17 Yin, 68/324 Western Zhou and 251/958 later dictionary links, with overlap across sources. Sound alone added no first-place gain. No unknown was assigned a reconstructed pronunciation.

The six newer visual fits yielded 19/54 with the method chosen on development. A post-hoc blend reached 22/54. We retained the earlier eight-example comparison. Of 15 provisional open groups, only one retained its first choice after removing its strongest oracle support and, separately, its most used bronze image. None had the required textual support.

### H32673 and H32742

The oracle comparisons favor 尞 or 燎 (*liáo*, burn in offering) in one test. The grammatical comparison favors 歲 (*suì*, a ritual term here) in another. The eight-image bronze comparison returned 杞 (*qǐ*). **Seven of eight choices used the very same bronze image**, rising to eight of eight in the newer comparison. The early-print search placed 杞 at 1,257 of 2,037. No dated parallel supported it.

All nine inspected oracle drawings have a detached lower enclosure. Only one corresponding raw rubbing passed the direct shape check. The learned estimator proposed six. On 1,494 held controls its rubbing predictions retained one of five drawing positives and added eight other positives. None of nine inspected 杞 tiles showed that enclosure. Separate adjacent 尞 and 丁 (*dīng*) can resemble the outline when joined. A [published example on H6813](https://fdgwz.org.cn/Web/Show/1588) also places the discussed reading next to a visual comparison. We cannot infer that the lower mark is part of a single sign or assign it a modern word.

### An animal marker as a falsification check

An early detector accepted 28 of 35 simulated solid patches and all 35 one-sided marks in either direction. We revised the test after seeing those failures, requiring two arms and darker margins above and below. It retained 34 of 35 clean simulations and rejected the tested corruptions. The examples were reused during development. On the original material only 12 of 38 known 牡 (*mǔ*, male animal) survived, alongside zero of 682 other animal examples. Of 19 unassigned positions only three survived the same image check. A missing stroke gives no evidence for the opposite sex.

## Keeping the reader consistent

The local reader links 42 passage reviews on 40 plates from 39 linked object groups. During testing, a brief note about a single mark replaced a more complete translation in two passages. H784 now retains the tentative 公羊 (*gōngyáng*, ram) wording. HD278 retains the earlier 白豬 (*báizhū*, white pig) reading of the adjacent signs. The separate image notes explain how much the marked sign alone can support. Three further passages preserve their earlier animal interpretations alongside the current conservative glosses. None of these differences changes the source transcription or creates a new word.

## Reproduce the public results

Run `python -B tools/folios.py` at the repository root. It checks the frozen export, recomputes paired counts and uncertainty, rebuilds the figure in memory and tests deliberately damaged copies. The [notebook](../notebooks/68-folios.ipynb) explains each calculation. Run `python -B tools/check.py` for the full documentation checks. These steps require Python 3.10 or newer.

The anonymous rows preserve the pairings within each calculation. They do not preserve the links between different calculations. Repeating the fits or reidentifying the objects requires the local archive. Keep physical groups, masked phrases, both views, counterexamples and exact-site prior work together before considering a modern equivalent. A plausible image alone never changes the translation.
