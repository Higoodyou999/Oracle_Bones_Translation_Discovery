# The words around a gap

[Notebook 37](../notebooks/37-words-around.ipynb) · [Measurements](../results/V6-words-around.json) · [Checks](../tools/words_around.py) · [Patch notes](../CHANGELOG.md)

All eight text scores put **害** (*hài*, harm) first for H1464. The short passage mentions Dà Jiǎ and the king. That makes harm a plausible relation. The sign itself has a broad middle with arms to either side. In seven known examples the written shape is much narrower. The closest second occurrence, H6734, puts harm first in only three text comparisons.

**We kept the gap open.** Harm was first in neither the drawing nor the rubbing comparison on either plate. A [published discussion of H6734, p. 8](https://chinese.nccu.edu.tw/upload/35/doc/24771/%E8%AA%AA%E6%AE%B7%E5%8D%9C%E8%BE%AD%E3%80%8C%E3%80%8D%E5%AD%97%E5%8F%8A%E5%85%B6%E7%9B%B8%E9%97%9C%E5%95%8F%E9%A1%8C.pdf#page=8) also gives grounds for caution. The earlier [context experiment](V5-Patch-9.md) missed every one of 12 known examples of harm before “king” when the label was unfamiliar. The new calculation explains why the same suggestion returned. It does not resolve that earlier failure.

## Using the proposed sign to predict its neighbors

The first system fills a blank from the text. The second system starts from each possible center and predicts the words outward. It measures how much the candidate helps compared with leaving the center blank. The model predicts each side independently. A test changes all later inputs and verifies that the current prediction stays the same.

We trained three recurrent networks on 23,326 known positions in 4,049 linked source groups. The answer list contained 806 recorded labels. Another 3,655 positions supplied calibration. We tested on 12,188 positions in 1,750 other groups. This is the split from the [earlier comparison of complete labels](same-words.md). The groups were held out of training, though this project has evaluated them before. The numbers below measure exact transcription from context alone.

| Approach | First of 12,188 | Top five | Rare first of 841 | Rare top five |
| --- | ---: | ---: | ---: | ---: |
| Fill the gap directly | 4,673 | 8,116 | 64 | 126 |
| Predict the neighbors alone | 4,109 | 7,218 | 108 | 208 |
| Combine for total accuracy | 5,167 | 8,541 | 56 | 115 |
| Combine with equal weight per label in calibration | 4,826 | 8,250 | 96 | 175 |

The total-accuracy setting corrected 973 earlier errors and lost 479 correct answers. Its net gain was 4.05 percentage points. The paired 95% interval from resampling source groups was 3.44 to 4.66 points. Its frequency bonus cost eight rare answers. The interval for that difference includes zero.

The equal-label setting corrected 37 rare answers and lost five. Its gain was 3.80 percentage points, with an interval from 2.33 to 5.34. The outward-only result of 108 is promising, but its calibration result was 20 of 264 against 24 for the direct model. We will check the rare-label tradeoff again before using it to prioritize unfamiliar signs. All 76 test positions with an answer missing from the training list were missed.

## Eight sources and three patterns

We collected eight distinct source groups per known sign, prioritizing different immediate neighbors. Dates and numbers were normalized when counting patterns. Removing any one pattern had to leave the same answer first. The candidate also had to place among the top five on at least six of the eight examples, with support across three patterns.

The 112 qualifying known groups included only one with 15 or fewer training examples. After excluding calendar signs, numerals and two divination markers, 78 groups remained. Using the equal-label setting, 67 answers came first. All 28 clearing the extra repetition test were correct in the ordinary search. **Nine of the 78 also yielded a convincing wrong answer when we excluded their correct spelling family.** Repeated grammar can pick a tempting substitute.

The previous 406 review positions dropped to 403 after three earlier readings were set aside. Four of the 403 cleared at least one of eight text cutoffs. Two belong to the same linked group. Six sign groups supplied eight sources and three patterns in the selected sample. None met the full repetition criterion. We count linked records conservatively. Related views and repeated scores cannot create extra witnesses.

| Comparison | What survived | Reason to withhold a translation |
| --- | --- | --- |
| H32742 with H32645 and H32673 | 歲 (*suì*) came first in six of eight text scores on H32742 and all eight on each comparison | Only the latter two positions pass the earlier image and context checks. Neither image model ranks 歲 first on any of the three. The ritual action remains uncertain. |
| H4493 | The label scores agree strongly with one another | The position lies after a date and before a month. Neither 宜 (*yí*) nor 燎 (*liáo*) is established. |
| H35414 and H35886 | 禍 (*huò*, misfortune) fits the ten-day formula | The two plates share a linked group. Across six usable source groups, there were just two immediate patterns. The archive spelling 祸 is preserved. |
| H32865 | 旬 (*xún*, ten days) leads all eight text scores | The [known counterexample H32772](same-words.md) has the same surrounding words. Neither image places 旬 first on H32865. |

## Corrections to the earlier shortlist

The same catalogue code occurs in two different settings. They must no longer count in support of each other.

- **H13132** has an earlier weather reading 晵 (*qǐ*). The modern expression 放晴 (*fàngqíng*) means that the sky clears. The local plate index and the use in other inscriptions were checked after prediction. [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%F0%A2%BB%BB) and [Taiwan’s Ministry of Education](https://dict.variants.moe.edu.tw/dictView.jsp?ID=87578) support the general weather reading. Those pages do not identify the exact passage.
- **H35361** repeats four marked positions before the gap and seven after it in a second passage. Another line supplies 𣪌, with a conventional Mandarin reading of *tóu*. A [published component comparison, p. 9](https://www.ritsumei.ac.jp/file.jsp?research%2Fshirakawa%2Ffile%2F10-06.pdf=#page=9) records the graph. The [dictionary pronunciation](https://www.zdic.net/hans/%F0%A3%AA%8C) cannot settle the specific ritual action.
- **H14049 and H32057** stay out of discovery counts. A previous study discussed the particle 唯 (*wéi*) on H14049. There is already a competing transcription 升 (*shēng*) for the joined material at H32057. A neighboring sign can explain the model's preference for 佑 (*yòu*).

## One bone and one calendar date

We looked for a matching label in a different passage on the same plate. Only 2,329 of 6,854 queries had a matching answer. The combined method recovered 2,273 of these. Its first cutoff still admitted 29 matches among the 4,525 positions without an answer. Thirteen of the 17 mistaken pairs were reciprocal.

Requiring agreement at both strict image and combined cutoffs retained 483 cases, of which 481 were correct. Among the 47 cases unfamiliar to both training stages, none passed. This check is good at retrieving familiar signs on a plate with several passages. It offers little evidence for the hardest cases.

For a separate comparison across bones, we required the words on both sides to agree, allowing one extra box. Among 2,231 known queries, 94 had a single matching answer and 82 were right. Requiring a compatible day yielded 15 correct answers from 22 choices. Ten of the 59 other day offsets did at least as well by number correct. A repeating date is weak support for a shared occasion.

HD454 was the closest text to HD34 among 1,415 positions across 63 other groups. Both have unresolved centers and fail the image check. The fragment on HD34 also has an uncertain date. No translation was transferred between them.

**New words** · No confirmed new translation. The reader now separates repeated wording, distinct sources and image support for each of these comparisons. The original labels and translation scores remain intact.
