# Repeated matches when a reading is missing

[Research guide](README.md) · [Notebook 27](../notebooks/27-missing-labels.ipynb) · [Aggregate measurements](../results/V6-missing-labels.json)

> **Correction to the interpretation.** This experiment removed the primary key. The catalogue lists five of the nine recurring alternatives, including 夕 for 月. Removing directly listed spellings as well left four repeated matches among 73 targets. The original observations remain below. [Follow-up study and counts](form-and-context.md#correction-to-the-missing-answer-study)

**A model can repeat the same mistake across many bones.** We deliberately removed 月 (*yuè*, month) from four reference lists. On 13 of 16 source groups, both the drawing and the rubbing favored 夕 (*xī*, evening) in the selected list. The 13 matches led back to just eight reference images. In several examples a number immediately precedes the sign, a reason to consider a month even when the outline resembles 夕.

This is a test of catalogue labels. A different label may represent an alternative spelling, a historical relationship or an error. It takes a separate argument to decide which word fits a particular inscription.

## Eight votes can mean different things

We took 1,086 new positions from 624 source groups, separated from the training, calibration, reference and first test groups. Each of 73 known spellings had 8 to 16 examples. One source group could supply several different words, but it could vote only once per spelling. We used 63 spellings from the main test and ten from a challenge list. These are additional examples of previously tested spellings.

With the recorded answer and its recognized variants removed, the table counts spellings for which the **same alternative** reached each minimum. A spelling can count in several columns. Each column has a denominator of 73.

| Evidence required | At least 2 | At least 3 | At least 5 | At least 8 |
|---|---:|---:|---:|---:|
| First choice has a recorded label | 67 | 59 | 37 | 19 |
| Drawing and rubbing also agree | 58 | 42 | 18 | 9 |
| Score also clears the cutoff | 1 | 0 | 0 | 0 |

The cutoff rejects nearly everything. With the correct labels restored, eight matches recovered **55 of 73** spellings in the first row, **32 of 73** in the second and only **1 of 73** in the third. The one remaining word was 一 (*yī*, one). The last rule is too restrictive to serve as the only way of finding leads.

An eight-vote count can mean eight out of sixteen. In a separate check using exactly the first eight selected groups per spelling, agreement in both views recovered just one spelling unanimously and produced no unanimous alternatives after removal. The selection favored informative passages and varied immediate neighbors. The two comparisons share examples.

A stricter context subset retained 535 positions on 291 groups. Each of 38 spellings had at least eight examples with five other readable positions, at least one on each side and a continuous recorded order. Requiring both images to agree still gave **five of 38** spellings the same alternative on at least eight groups. The image model saw no text in this comparison.

## The image experiment

Three networks trained on 3,866 paired positions from 2,569 source groups. Each network trained for 30 epochs. The first two used the same architecture, initial seed and sampled examples. The second also penalized close matches to incorrect references in both views. The third used spatial attention. We averaged their similarity scores. The external reference lists entered retrieval only.

We calibrated each setting separately on 572 positions. A score had to exceed the third-highest eligible score obtained after removing the answer. Ties at the boundary stayed unresolved. This allowed at most two such calls in calibration. It gives no fixed error bound on new cases.

In the first test, 1,222 positions from 1,097 source groups represented 294 spellings. Grouping recognized variants gave 288 scoring keys. These labels and sources were held out of this training run. Earlier archive research had examined some of the material. We kept 123 additional challenge positions and nine previously identified mistakes outside the main count.

| Combined model | Three outside lists | Same lists plus 939 local examples |
|---|---:|---:|
| Correct first choice when available | 690 / 1,136 | 735 / 1,166 |
| Correct among accepted matches | 24 / 28 | 28 / 31 |
| Positions accepted | 28 / 1,222 | 31 / 1,222 |
| False calls after deleting a present key | 4 / 1,136 | 6 / 1,166 |
| False calls on naturally missing keys | 2 / 86 | 0 / 56 |
| Accepted exact spellings | 23 / 28 | 27 / 31 |

The archive examples change the set of available answers. Both lists also draw on the same images. We cannot count their agreement twice. Both versions left all nine previously identified errors blank after removal. That small group was already known to the researchers.

The added loss alone had no clear advantage. With the archive included, it gained 88 correct first choices and lost 89 on 1,166 covered positions. Resampling whole source groups 4,000 times gave a middle 95% range of −2.29 to +2.15 percentage points for the difference. The number of correct accepted matches fell from 33 to 19 at the separately calibrated thresholds.

## What changed in the reader

The local reader now separates the written sign from a proposed word, its pinyin and its interpretation in the passage. Six passages have revised Chinese and English wording. A ranked view links nine examples to their drawings and rubbings. The first-position image match remains visible even if the evidence falls short.

The separate sentence test hid the target and predicted one of five categories. Word counts by position gave 1,005 correct answers in 2,500 cases. The trained model gave 941. Preserving both characters in a joined neighbor improved 30 cases and hurt 20 among the 340 affected examples. The results were too uneven to use as a change to the translation order.

## New words

**No previously untranslated use passed review.** H32742 changed category when nearby animal terms were removed. On H4493, seven of 18 fits supported the leading category. Neither position passed either calibrated picture comparison. We left both open.

The familiar interpretation of 雈 (*huán*) as 舊 (*jiù*, old) on H30681 is [documented by the Chinese University of Hong Kong](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E9%9B%88). H30693 offers an analogy with 新 (*xīn*, new). One parallel cannot settle the word there.

## Materials

Paired images come from [Li and colleagues, OBIMD](https://www.nature.com/articles/s41597-026-06967-0). The three outside lists use [HUST-OBC](https://arxiv.org/abs/2401.15365). We excluded matching pixel copies and their horizontal reflections in comparison. A copy made by another hand could survive that check. Original images, labels for individual samples, fitted weights and restricted material remain local. The public notebook reproduces the reported counts and sensitivity checks from aggregate data.
