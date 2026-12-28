# Reading two characters in one sign

[Research guide](README.md) · [Notebook 26](../notebooks/26-joined-signs.ipynb) · [Aggregate results](../results/V6-joined-signs.json)

The drawing on H36003 has an upper mark shaped like 羊 (*yáng*, sheep) and a lower one shaped like 牛 (*niú*, cattle). The model saw this combination repeatedly. Whether the writer meant two animals, a particular kind of ox or something else requires a separate argument. The distinction matters for the project’s goal of finding a modern Chinese reading for an untranslated sign.

## New words

**No new translation passed review.** H36003 has an earlier published interpretation. H35903 is still unresolved. Neither enters the discovery count.

### A shape that looks convincing

On 36 positions carrying the same catalogue form as H36003, the readers returned 羊 above 牛 31 times when asked to find two parts. Drawings and rubbings agreed on both parts 19 times. In 17 of those positions both combined component scores reached 0.80. Those 17 positions represent nine source groups. The six matches from the largest group supply one source of support.

The project checked the literature after recording the comparison. [Wang Tao, printed page 73](https://rhinoresourcecenter.com/wp-content/uploads/2006/12/1175860225.pdf#page=11) discusses H36003, a color interpretation and the possibility of two words. [Guo Shichao, 2017](https://m.fx361.com/news/2017/0703/16006701.html) also argues for a red ox. The images cannot establish color or resolve the word boundary. The archive keeps the reading separate from the observed components.

### A repeated lower mark on H35903 and related plates

The archive groups 19 positions on 16 plates together. Two plates had supplied other signs to the current models. We excluded them and kept a separate development example out of the count. That left 17 positions in 14 source groups. Earlier research had already examined this sign, so this is a follow-up comparison.

With a split imposed, all 17 lower crops ranked 示 (*shì*) first. Eleven upper crops favored an inverted form resembling 隹 (*zhuī*, a short-tailed bird). Only four positions met the two-view and score checks for both parts. They were on H26007, H31008 and twice on H33012. H35903 itself fell short. These are visual comparisons. The proposed word for an action remains open.

Trying four orientations led to 2,767 correct upper labels in 3,090 known pairs. The original orientation alone gave 2,782. The strict upper check recovered 隹 on only two of five known examples. The equivalent lower check recovered 示 on four of seven. A failure at either position provides little evidence against its presence.

## Reading the test correctly

An inscription box is an annotation decision. Some boxes cover a single sign. Others carry two transcribed characters. A pair can also occupy two adjacent boxes. The first classifier tried to tell these three cases apart. Among 401 examples of spellings seen in both arrangements on held-out bones, it got 46 of 109 joined cases and 160 of 292 adjacent cases right. All 14 high-scoring calls for joined writing in the livestock subset were wrong. We excluded this classifier from translation decisions.

The second experiment changed the task. A model learned two crop locations from real neighbors. Three separate readers learned 195 labels from 17,719 isolated positions, including 16 examples of 羊 and 50 of 牛. The training and development data contained no two-character examples that included either animal. When testing pairs, both transcribed labels had to be recovered in order.

| Images tested | Main comparison | Separate reserve |
|---|---:|---:|
| Isolated signs | 6,647 / 7,368 | 3,416 / 3,718 |
| Adjacent signs with marked boxes | 1,638 / 1,950 | 1,073 / 1,240 |
| Same neighbors with automatic crops | 1,547 / 1,950 | 1,034 / 1,240 |
| Two characters recorded together | 66 / 252 | 15 / 71 |
| Neighbors including 羊 or 牛 | 273 / 331 | 50 / 54 |
| Joined examples including 羊 or 牛 | 7 / 14 | 1 / 1 |

The final two rows are subsets. The single joined example in the reserve cannot establish generalization. A forced split even gave strong two-part scores on 222 of 7,368 single entries in the main test. None of the test or reserve examples yielded the specific sequence 羊牛. Neither set supplies a known positive for that sequence, so these tests cannot estimate its recall.

## The cost of automatic cropping

Supplying the marked boxes fixed 128 readings and lost 37 on the same 1,950 pairs. The net difference was 4.67 percentage points. The reserve difference was 3.15 points. Notebook 26 resamples entire source groups 3,000 times. The middle 95% of the resampled differences span 3.40–5.92 and 1.74–4.52 points, respectively. Both sets point to a real cost from locating the signs. The intervals omit training variation and uncertainties in the catalogue.

## Scope and reproducibility

The study uses paired images from [Li and colleagues, OBIMD](https://www.nature.com/articles/s41597-026-06967-0). Each image stayed with its other view. The split groups related plates and removes duplicate windows across partitions. Images, related text, source identifiers for individual training examples and model checkpoints remain local. The notebook reconstructs the reported comparisons from aggregate counts and group histograms. It does not retrain the networks.

Next we need to test whether the upper component recurs in different positions in the grammar of complete passages. A possible animal in a nearby sentence does not by itself identify an action.
