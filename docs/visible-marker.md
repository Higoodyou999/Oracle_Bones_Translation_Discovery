# A visible marker and a common answer

[Notebook 56](../notebooks/56-visible-marker.ipynb) · [Paired counts](../results/V6-visible-marker.json)

A conservative filter had hidden the written form 㞢 along with forms that could leak a proposed reading. This left some useful phrases almost empty. The new comparison restores only 㞢. It assigns no modern meaning or sound to that form.

## Reading a known sign after 㞢

The two arms use the same 17,131 training positions on 3,700 linked groups. Three random seeds per arm give six GPU fits. Each model sees up to seven positions on each side of a blank. One sees 㞢 as printed. Its partner sees a gap there. Both choose among the same 156 spellings supported by at least 18 training groups each.

We separated groups by a fixed hash, removed matching crops and duplicate masked prompts, and chose one primary position per group before comparing answers. Positions after 㞢 had priority. The following scores concern known answers within the vocabulary. Eighteen other test positions immediately after the marker were out of vocabulary before primary selection.

| Positions | Marker hidden | Marker visible | Corrected | Lost |
| --- | ---: | ---: | ---: | ---: |
| First test | 33 / 75 | 47 / 75 | 14 | 0 |
| First test excluding 于 | 11 / 44 | 18 / 44 | 7 | 0 |
| Internal repeat | 109 / 222 | 127 / 222 | 25 | 7 |
| Repeat excluding 于 | 31 / 126 | 33 / 126 | 9 | 7 |

The repeat partitions the original training groups into four blocks. For each block, six new models train on the other three. Every query comes from a group held out of that fit. These 24 runs test sensitivity inside a familiar archive. The two rows within each test overlap.

Sixteen of the 18 additional correct predictions in the repeat came from 于 (*yú*). False guesses of 于 increased from 6 to 26. With each other spelling weighted equally, accuracy fell from 14.04% to 11.18%. A genuine gain on common constructions can coexist with poorer performance on rare words.

The reader uses this cue as a diagnostic for the next position only. H2837 is a useful recovery of 禍 (*huò*, misfortune). On H20009, the cue displaced the recorded 兄 (*xiōng*, elder brother) with 于.

## Missing alternatives

We withheld 20 other test words and 12 development words from another model's training targets and visible context. Nine GPU fits used 9,801 positions on 2,544 groups. After training we supplied six reference examples for each reserved word on 192 separate groups. Eleven of the twelve development labels had query examples. A development comparison selected the grammar model before either test.

| Evaluation | Text match | Grammar |
| --- | ---: | ---: |
| First set of sources | 114 / 394 | 137 / 394 |
| Other sources | 59 / 254 | 89 / 254 |
| False endorsements after removing the correct answer, first set | 1 / 42 | 4 / 42 |
| False endorsements after removing the correct answer, other sources | 0 / 26 | 6 / 26 |

The last two rows use sets of eight from the earlier tests. Lower counts are better. Endorsement requires a margin calibrated on development triples and stability when removing one example. These checks still admit wrong answers. Providing the correct family of four alternatives on the second set left text and grammar tied at 110 of 254.

H10303 illustrates the problem. Four comparisons chose 逐 (*zhú*, pursue). The twenty options omitted 逢 (*féng*, encounter), proposed for this very graph by [Shan Yuchen, examples 5 and 6](https://www.fdgwz.org.cn/Web/Show/486).

The 156-label study also missed a relevant option. On H4271 and H4272 the model suggested 禍. [Shan Yuchen, examples 76–80 and discussion](https://www.ctwx.tsinghua.edu.cn/__local/5/E9/8C/B422919A698C5E75E803730B6B2_2267EFB8_486A56.pdf?e=.pdf#page=14) connects the form with 剝 (*bō*, strip) and proposes 祿 (*lù*, good fortune) in the questions under discussion. These are earlier proposals. Neither was a training label for the missing option.

## New words

**No new translation qualified.** The marker restored enough context to inspect 15 more positions across 14 source groups. In the screened set, 29 unmapped positions immediately followed 㞢. Hiding it during inference changed 23 first choices. An unmapped entry still needs a separate check for prior readings.

Within the H313 catalogue family, 16 comparison positions follow 㞢. H313 itself remained reserved. Six of seven before 歲 (*suì*) favored 于. All six votes disappeared with the marker hidden. Before 于, three of five chose 伐 (*fá*) and two chose 御 (*yù*). The next sign predicts the model's answer too readily to identify a word.

In a separate image check, HD228 has adjacent questions whose marks receive different identifiers. A later grid sign stays separate. H4421 and H15485 show why relying on a shared index key can mix a single figure with two separately boxed signs. The comparison preserves the original labels and image boundaries.
