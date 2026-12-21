# What do the images add?

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Measurements](../results/V5-Patch-24.json)

**V5 Patch 24** · Shang grammar and passage translation

If an AI can restore a familiar sign, can it also tell us something about a sign it has never seen? To find out, we hid entire words from training. The images helped, especially with numbers, time expressions and negatives. The exact meanings of the open signs remain unsettled.

## Two bones, two different questions

One passage on HD124 considers adding sheep. Another on HD446 concerns inviting Dīng. Their missing signs look alike. The image model linked them and placed **丙 (*bǐng*)** first among familiar shapes on each bone. Grammar alone favored different alternatives.

Neither image reached our stricter threshold for identifying a known label. We checked the result against Adam C. Schwartz’s edition after recording the model predictions. He interprets the form as a day stem in both [HYZ 124.1–2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=178) and [HYZ 446.24](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=367). That explains why it can precede two very different actions. A shorter parallel on HD124 was outside the blind test.

The reader credits the published interpretation and preserves the catalogue gap. Other marks still admit competing readings. For example, [note 249 on HYZ 124](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=179) discusses a sign after 夢 (*mèng*, dream). One proposal concerns an image, another concerns recovery. The three occurrences share one bone.

## How much did the images help?

The grammar test used five different sets of withheld words drawn from 160 conventional labels. For each set we removed those identities from both targets and neighboring words. The vision models started from random weights and excluded those labels from training and development. Each model saw the surrounding passage or a pair of cropped images. The test supplied the sign positions and passage membership.

| Task | Panel A | Panel B |
| --- | ---: | ---: |
| Grammar with a familiar target word | 1,448 / 2,418 | 1,421 / 2,317 |
| Grammar with the entire word withheld | 673 / 2,418 | 667 / 2,317 |
| Grammar on the subset with both images | 671 / 2,409 | 664 / 2,310 |
| Images alone on that subset | 387 / 2,409 | 332 / 2,310 |
| Images and grammar on that subset | **716 / 2,409** | **702 / 2,310** |

Each hit means the model picked the expected one of **22 broad categories**. A familiar label can have several senses. These proxy categories cannot measure exact translations.

The combined model used 65% grammar and 35% image scores, selected on a separate calibration set. It corrected 142 category decisions and spoiled 59. The net gain was 83, from 28.3% to 30.0%. Giving every word equal weight, accuracy rose by 3.02 percentage points in A and 2.45 in B. The respective 95% bootstrap intervals, resampling words within each panel, were +1.12 to +5.30 and +0.82 to +4.55 points. Physical groups differ between panels. Some target words recur in both.

**The limits matter for decipherment.** An exploratory breakdown found that 74 of the 83 extra hits came from negatives, numbers and time expressions. Across the remaining categories, the model went from 403 to 412 correct in A and stayed at 410 in B. The model has much less evidence for naming a particular action.

## The ritual question on H1448

H1448 and H575 contain similar positive and negative charges. The sign sits before the recipient. Its strongest paired image links connect the two bones. Another occurrence on H8132 stands before a count of three cattle. The drawing is a plausible visual match, particularly under reflection. The weak rubbing puts the pair below the selected cutoff. The cattle passage cannot settle the word.

A separate grammar experiment let 432 labels compete. In both pairs of questions it preferred **㞢**, which can have a ritual use. The [Chinese University of Hong Kong’s discussion of H1205](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%97%A1&sub=1) gives an example of the offering sense 侑 (*yòu*). [Other uses](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=330) complicate that inference.

In a follow-up check before 于 (*yú*), the model proposed 㞢 **101 times** and matched the known label only **29 times**. It chose 㞢 in all eight examples with 勿 (*wù*) before the gap and 于 after it. Four were right. The grammar supports considering a rite for an ancestor. It does not distinguish an offering from a report, a petition or a particular sacrificial procedure.

## What changed in the reader?

- **Cross-bone evidence.** The screen considered 1,016 positions under 408 catalogue codes. Of 115 codes spanning several object groups, 59 had at least one qualifying image link. Different meanings can still share a shape. The reader keeps three previously reviewed leads in the open-sign list.
- **Source rankings.** Eleven comparisons include ten new or revised paraphrases. A close image match on H32509 conflicts with the indexed text, so the reader keeps its earlier interpretation. The [Tianyitang index](https://eoracle.asia/) includes OCR and editorial codes.
- **Order rankings.** Seven cases let readers compare stored, predicted and reviewed sequences. Four changes are proposed. The date 丁未 (*dīngwèi*) on H27 has a close parallel in [H26](https://rc019.ndhu.edu.tw/var/file/56/1056/img/2548/285833929.pdf#page=10). On [HD132](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=182), a second passage and the published edition support keeping the original order. Two cases remain undecided.
- **Automatic reading order.** On the existing 994-page detector benchmark, reordering recovered 41 links and lost 129. Complete passages fell from 665 to 638. We retained the current automatic paths. The four individual proposals are a separate editorial layer.
- **Archive access.** The local reader includes Traditional Chinese, modern Mandarin pinyin and English. All 17,150 archive ranks remain fixed. The browser export and local report agree across 141 columns.

The [measurements](../results/V5-Patch-24.json) record the two panels separately, alongside the failures and adoption decisions. No new decipherment is claimed.
