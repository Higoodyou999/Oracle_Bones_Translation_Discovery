# Recognition across written forms

[Project Oracle](../README.md) · [Notebook 78](../notebooks/78-form-transfer.ipynb) · [Anonymous counts](../results/form-transfer.json) · [Checks](../tools/form_transfer.py) · [Patch notes](../CHANGELOG.md)

**The model relies heavily on seeing a familiar way of writing a word.** Removing references with the target form cost 1,342 more correct first choices than removing the same number of randomly selected references. That difference helps explain why a convincing visual match can be weak evidence for a translation.

![Correct first choices after withdrawing references, with a breakdown for strike, capture, burn an offering and report](../results/form-transfer.svg)

## The lower stroke on H30765

The drawing shows a branched upper part and a lower upright with a crossbar. A nearby mention of 鹿 (*lù*, deer) makes a hunting interpretation worth testing. Two other gaps immediately flank the target. The visual evidence ranks 擒 (*qín*, capture) first, even when all references with the closest catalogue subtype are withdrawn. H10765 is the closest reference. A different form on H6386 remains available.

Two observations limit that result.

* **Connection.** At the middle radius the two parts appear separate in both views of H30765. Moving the test positions on the rubbing four pixels left and six down improves overlap but removes support for the bar. In H10765 the corresponding components stay connected at all three radii. Only one of 17 held examples of 擒 produces a determinate result under the strict rule. Thus the geometry raises a concern without ruling out the reading.
* **Wording.** With five nearby positions on either side, the new text model ranks 擒 34th. Twelve positions take it to 61st. Two other passages take it to 88th. Its first choice is 于 (*yú*, to or at) in every condition. A familiar function word can win when little wording survives. We have no reason to insert it.

The reader therefore preserves the gap. No modern Chinese equivalent has been established.

## Three kinds of removal

The [previous study](source-removal.md) withdrew the most similar reference source separately for every proposed word. That still lets a second object supply the same written form. This study asks whether a reader can manage without that form at all.

The image library held 7,745 active drawing and rubbing pairs under 467 catalogue headings. There were 24,260 known test positions. The usual context checks retained 22,476, of which 21,745 had an answer in the gallery. The withdrawal test required at least three other reference objects for that answer. It retained **7,977 positions across 2,723 linked sources, 520 subtypes and 243 headings**. This selection favours words that have several recorded forms. The result applies to this subset.

| Reference set | Correct first | Within five | Change in first choices |
| --- | ---: | ---: | ---: |
| Full library | 6,340 | 7,224 | — |
| Same number withdrawn at random | 5,949 | 7,029.75 | −391 |
| Matching subtype withdrawn | 4,607 | 6,168 | −1,733 |
| All sources supplying that subtype withdrawn | 4,611 | 6,172 | −1,729 |

The random comparison samples without replacement from the same heading. All queries of the same subtype share the draw. The table averages sixteen repetitions, explaining the fractional entry. Removing all linked sources also removes at least one rival for 4,795 queries. Those four extra correct answers cannot be attributed to improved recognition.

A subtype is the SubLabel supplied by [OBIMD](https://huggingface.co/datasets/KLOBIP/OBIMD). Some are default codes. A shared code need not mean the same hand, and two codes can look similar. On the 2,557 positions with nondefault subtypes, the count drops from 1,819 with all references to 1,540 without the matching form. On the narrower set of 754 nondefault positions unfamiliar to the image fit, comparison episodes and development, the corresponding figures are 516 and 401. The equal-count random mean is 508.3125.

### Dependence and rare forms

The first-place difference comprises **1,774 losses and 41 gains**. Giving each subtype one vote changes the full-set first-choice rate from 79.48% to 49.52%. Withholding the corresponding form then brings the equal-subtype rate to 41.06%. This smaller difference matters. Common forms account for much of the position-weighted loss.

In 4,000 paired resamples by subtype the 95% interval for the loss against equal-count random removal is 11.87 to 22.48 percentage points. Resampling linked sources instead gives 16.00 to 17.68 points. Resampling one grouping at a time leaves other dependencies intact. These are sensitivity checks on fixed model scores. A separate notebook calculation drops each subtype in turn. The disadvantage persists throughout.

The matching subtype was already absent from the library on 310 positions. In the subset also unfamiliar to the visual fit, the original reader got only **82 of 246** right. A simulation that removes examples at test time and a naturally unfamiliar form answer different questions. Both are useful.

## Two models tested before reviewing the gaps

The first model trained on intact and altered reference libraries. It scored 18,183 correct first choices, up from 18,146 on the full 22,476. On the smaller form challenge it recovered 47 first choices but displaced 50, falling from 4,607 to 4,604. It did not replace the original reader.

The context model trained four times on the GPU with 25,212 masked positions from 3,670 linked sources. In each training run the same network learned to use four nested inputs. The local layers keep the two sides of the gap and the companion passages separate. Attention can still use evidence across those segments. A title with conflicting transcriptions could supply only an explicitly shared ending. The hidden sign could not influence selection of another passage. Calibration on 2,735 development positions selected a 37.5% weighting for the new text evidence.

| Known positions | Tested | Reader first | Wider first | Reader within five | Wider within five |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full screen | 22,476 | 18,146 | 18,141 | 20,102 | 20,108 |
| Rare | 529 | 261 | 263 | 380 | 387 |
| Answer absent from supplied context | 19,755 | 15,765 | 15,751 | 17,572 | 17,578 |
| Separate object and new wording | 12,543 | 10,241 | 10,225 | 11,333 | 11,336 |
| Both restrictions | 11,484 | 9,288 | 9,271 | 10,333 | 10,336 |

The full test recovered 165 first choices and lost 170. Only the wording was visible in an additional comparison on 19,086 eligible spellings with no visible answer repeat. The longer line recovered 6,682 first choices against 6,636 from the short window. Other lines reduced the count to 6,630. Shared endings brought it to 6,635. The modest advantage from one longer passage did not carry through the other additions. The original reader stays active.

The training objects are disjoint from the evaluation objects. The known and unresolved evaluations share 1,212 linked sources but no target position. The separate-object check drops cross-population source links, image-hash duplicates and familiar windows. The no-repeat check excludes an occurrence of the answer anywhere in the supplied contexts, even inside a compound or an observed suffix. Earlier internal results informed the experiment. A fresh external test would measure a stronger form of generalization.

## Using these checks on unknown signs

For an unassigned position the true form is unavailable. Instead, each candidate word loses the subtype of its closest visual reference while its competitors keep their scores. This tests reliance on a specific resemblance. It cannot validate a meaning. Zero in the data indicates that too few references remained. It is never a successful rank.

* On **H32673**, second passage, position six, 尞 (*liáo*, burn an offering) stays second after one source is removed but falls to 57th without its closest form. 禱 (*dǎo*, pray) stays fifth after losing a source. Too few different forms survive for its next test. The sign at the end of passage one occupies a separate slot.
* On **H4493**, 祼 (*guàn*, pour a libation) falls from 14th to 109th without its closest source and to 107th without the closest form.
* On **HD240**, 鬯 (*chàng*, aromatic ritual wine) remains a close comparison. A different line on the same bone already contains that spelling, and a long side stroke remains unexplained.

The 797 primary sites produced 58 local matches. Eleven retained one candidate within the first five across the form and wording checks. Five also retained the earlier strict result. These cases come from different sign groups. They cannot be pooled to reach the required eight supporting objects, two-thirds agreement and three different contexts. **None of the 12 eligible groups qualified.** The older ranks and transcriptions stand.

## Reproduction

Run the following from the repository root with Python 3.10 or later. The public calculations use the standard library.

~~~bash
python tools/form_transfer.py
python -m unittest discover -s tools -p test_form_transfer.py
python tools/check.py
~~~

[Notebook 78](../notebooks/78-form-transfer.ipynb) expands anonymous count patterns into 520 form totals. It reconstructs first and first-five results, checks the paired losses, and resamples forms using a separate random stream. The original intervals and other summary measurements are recorded for comparison. The public data support arithmetic and sensitivity checks. They do not contain the individual image crops, labels for private objects, model weights or the information needed to rerun training.

[Previous study](source-removal.md) · [Data index](../results/README.md) · [Research log](research-log.md)
