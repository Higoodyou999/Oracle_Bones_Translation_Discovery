# V6 · Eight bones per word

[Research guide](README.md) · [Notebook 21](../notebooks/21-eight-bones.ipynb) · [Per-word measurements](../results/V6-eight-bones.json) · [Previous study](reading-review.md)

**The shape and the surrounding language together recovered 22 of 24 difficult known words.** Only two of those words met every requirement for close review. Among eleven unresolved groups with enough long examples, the strongest match was a name that already had a published reading. No new ordinary word passed the evidence checks.

**Scope of the 24-word comparison.** The answer labels were withheld from the visual fit. We checked the training inventory and found all 24 in the language fit on other bones. The result measures recovery of familiar labels. See the [translation audit](reading-audit.md) for a separate test of rare whole signs.

## A clue that identifies a role

On H33113, the king considers whom to send to attack. Two adjacent charges give different possibilities. On H33237 a similar pair of alternatives appears in a question about a granary inspection. The task is written 省㐭, also read 省廩 (*xǐng lǐn*, inspect a granary). A [study of the Shang economy, example 4](https://journal.kci.go.kr/ksclc/archive/articlePdf?artiId=ART001245231#page=3) gives this expression on the same bone.

In both settings a particular hooked shape with a net-like base occurs where another line gives 並 (*Bìng*). Two visual encoders compared drawings and rubbings. Two other networks examined the words surrounding each hidden sign. Their best combined comparison was 畢 (*Bì*).

The group initially cleared the screen on eight different bone families. Across thirteen available long passages, only four individual sentences put 畢 in their first five. The five additional passages together placed it second. Blanking 令 (*lìng*, order) left it first across all thirteen. Excluding the six contexts with that word dropped it to 21st. Repetition of a command formula can carry much of the evidence.

We checked the interpretation after scoring. [Zhang Yuwei's example 141](https://ccsndb.ncl.edu.tw/nclccs/pdf/01_040_003_01_05.pdf#page=15) already gives 亞畢 (*Yà Bì*) on H33114. An earlier local translation had the same name. The two final signs have competing transcriptions. The reader distinguishes the published name from a tentative reconstruction of the event and keeps the original labels intact.

## Recognition with the groups supplied

![On 24 difficult known words, first-place image matches went from 13 to 15 as evidence increased from one to eight families. Adding context changed 18 first choices to 22.](../results/eight-bones.svg)

The spoken language of the Shang period is not directly available. The models learn associations between written signs in ordered passages. Pinyin in this project indicates a modern Mandarin reading.

We selected 137 known words. Each question used one recorded spelling on eight different bone families. Each occurrence had both image types, at least five other readable signs in the same passage and another ordered passage with at least three readings. Related objects stayed together. A family can support several *different* words, so 1,096 positions came from 383 family groups. We hid the center and any other copies of the word in its window.

The image comparison needed eight additional families under a single reference spelling. One word, 豭 (*jiā*, boar), lacked that coverage. It counts as a miss when the full experiment is scored. Of the remaining 136, 101 could be matched against the same spelling. The most informative set consists of the 24 words absent from visual training, including related labels, with a different reference spelling.

| Test with eight families | Words | First from images | First with context |
| --- | ---: | ---: | ---: |
| All eligible words | 137 | 122 | 134 |
| Reference present | 136 | 122 | 134 |
| Different reference spelling | 35 | 24 | 33 |
| Withheld from the image models | 56 | 45 | 54 |
| Both conditions | 24 | 15 | 22 |
| Both, excluding day signs and 卜 (*bǔ*) | 19 | 11 | 17 |

The rows overlap. One fixed ordering supplies the first one, two, four and eight examples. Neither the collection nor its order is a random sample of all Shang signs. On the 24-word panel, shuffling the full sentence scores among words gave about 14 correct on average across 20,000 disruptions. Language helped when paired with the right signs. The two remaining errors were 賓 (*bīn*) retrieved as 宗 (*zōng*) and 鬯 (*chàng*) as 擒 (*qín*).

### Computing the ranking

- Two image encoders learned on 24,657 real pairs in 6,254 families. For each candidate, the assignment pairs every query with a different reference family. It combines the assignment mean, the mean of the best three comparisons per query and the overall mean in proportions of 66, 24 and 10 percent.
- A self-attention model and a network that distinguishes neighboring positions learned from 27,299 masked places in 4,663 other families. We held 423 separate families for stopping. No reader translations or external interpretations entered the input. Both models see up to six signs on each side. The language models can learn the target words on other Shang bones.
- We subtract half the log training count from the average of the two language scores. The final score adds 0.045 times this adjusted sentence score to the image score. We fixed the recipe before this test. The image gallery contains 314 words and the sentence models score 371. A ranking score is not a historical probability.
- A review requires the same winner from each image model, each surface, the complete language ranking and the joint score. The joint winner must survive removal of any single bone. At least six individual examples must place it in the first five visually.

The review screen accepted 45 of 136 covered words, all matching their recorded labels. Only 大 (*dà*, big) and 牢 (*láo*, penned livestock in these passages) cleared it in the difficult set. Removing the correct option and its broad relatives yielded no accepted replacements in those 136 trials. This experiment still depends on a crucial assumption about group membership.

## Finding the group in the first place

We hid the grouping labels and asked a new model to find seven relatives for each query using only the images. The model trained on 211 other labels. We set a cutoff above the strongest mixed set on a 65-label calibration panel. In the test, **46 of 88 high-scoring neighborhoods mixed different recorded labels**. Even 七 (*qī*, seven) and 甲 (*jiǎ*, a day stem) could be grouped together. Neighborhoods overlap.

In the unresolved pool, two vessel shapes illustrate the problem. On thirteen families, one completes a day name and the other has extra side strokes. Hiding one position at a time, the language models placed a calendar branch first at all thirteen initial positions and at none of the second positions. Only five pairs meet the long-passage requirement. The distinction suggests a different role for the marked vessel. A [published wine-rite reading near 立中 (*lì zhōng*)](https://www.ctwx.tsinghua.edu.cn/__local/C/6B/E5/0E435DCD9DA9FF02C1712C9DE4D_8E787763_E881A.pdf?e=.pdf#page=4) gives a comparison for H32227. The exact word remains disputed.

## Checking the arithmetic

[Notebook 21](../notebooks/21-eight-bones.ipynb) follows the measurements from one bone to eight. Run `python tools/eight_bones.py` from the repository root to validate the per-word ranks and figure. Add `--render` to rebuild the chart. The [public data](../results/V6-eight-bones.json) contain model outcomes and summary statistics. The source images, transcriptions, model weights and full score matrices stay in the [local research archive](sources.md). Reproducing these calculations is separate from retraining the models.
