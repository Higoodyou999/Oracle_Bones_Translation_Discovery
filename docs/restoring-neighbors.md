# The wrong word in the right sentence

[Notebook 47](../notebooks/47-restoring-neighbors.ipynb) · [Aggregate counts](../results/V6-restoring-neighbors.json) · [Validation](../tools/restoring_neighbors.py) · [Research log](research-log.md)

**The clearest result was a mistake.** On H7344, the model proposed 收 (*shōu*, gather). On H7324, hiding a known sign produced exactly the same input. The model again chose 收 with the same score. The indexed sign 登 (*dēng*) came sixteenth. A plausible interpretation of the surrounding words can still point to the wrong graph.

## Learning from the neighboring words

We trained three networks on 12,960 positions across 3,051 linked sources. Training alternated between filling a central gap and reconstructing a nearby word while the center was visible. We reserved the disputed objects separately, grouped copies, removed repeated targets and excluded test prompts identical to those in fitting.

For each of 277 possible spellings, the model hides one visible neighbor at a time. It compares the log probability of restoring that neighbor with and without the proposed center. The final score combines the direct prediction, the change in neighbor support and a frequency adjustment. We chose the weights and alert thresholds on 480 separate development objects.

| First choice | All 1,259 | Rare 291 | Correct among alerts | False alerts after removing answers |
| --- | ---: | ---: | ---: | ---: |
| Fill the gap | 288 | 40 | 31 / 34 | 8 |
| Adjust for frequency | 299 | 44 | 37 / 41 | 8 |
| Include neighbor recovery | 327 | 59 | 54 / 63 | 17 |

We tested one position per linked object and kept all 240 out-of-list answers as misses. Each rare answer had 5–19 training examples. On that subset, the final score corrected 22 first guesses and spoiled three. This is a spelling test. The archive's interpretation of an individual use can itself be disputed.

## Removing familiar phrases

The four strongest ordinary-word alerts were rechecked after the first study. The A experiment removed 33 entire source groups containing the selected phrases, or 191 training examples. B also removed sources containing any of six closely associated signs, for 92 groups and 503 examples in total. Each experiment had a separate random control matched for both counts. The three model designs, training schedules, scoring prior, answer list and decision rule were fixed.

The table tracks the rank of the original guess among the 277 choices. Each began at first place and remained first in both random controls.

| Plate | Modern comparison | Without phrases A | Without cues B | Reason to withhold |
| --- | --- | ---: | ---: | --- |
| H7344 | 收 *shōu* · gather | 4 | 11 | H7324 received an identical prediction despite its indexed 登. |
| H70 | 喪 *sàng* · lose | 23 | 15 | The model also predicted 喪 on H69. The recorded 矢 (*shǐ*) ranked 71st. The curved lines on H70 differ from both examples. |
| H20135 | 令 *lìng* · order | 26 | 152 | Only two legible neighbors remain. The central enclosure differs from comparison forms. |
| H22438 | 乘 *chéng* · ride | 230 | 229 | All seven training examples follow 望 (*wàng*). Both removals eliminated every example of the answer. |

These experiments reuse known cases after examining the errors. Removing a formula can reduce the frequency of the answer itself. The loss of 乘 is an extreme example. The results limit the support we can claim from these sentences. They do not prove a particular translation false.

## Consequences for the other leads

On **H15918**, 逐 (*zhú*, pursue) went from first to 59th despite nine training examples remaining. The lower part of 13 of 14 related forms most resembled 示 (*shì*), but only two passed the lower-part check. No upper part passed. An inverted bird over a form resembling 示 appears in [Jiāng Bóyì’s discussion, figure 19](https://case.ntu.edu.tw/blog/?p=44785#attachment_44798). The article credits Yáo Xiàosuì with earlier hunting-rite proposals. Its illustration gives no plate numbers.

On **H6734**, an average concealed disagreement. The combined grammar score favored 害 (*hài*, harm) in every run. In the original run each of the three individual networks put a different word first. None chose 害.

On **H32673**, 歲 (*suì*, a ritual in this proposed reading) stayed first across the five training sets. The phrase experiment primarily targeted other contexts. The ritual comparison also has a [published precedent, Yao Zhihao, p. 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46). The [image disagreements](image-rivals.md) remain unresolved.

Of 176 positions in the ordinary-word search, 169 on 143 linked sources qualified for the grammar test. None of the four initial alerts survived the targeted phrase removal. One other position crossed the cutoff in that run alone. No translation was confirmed. The public calculations use aggregate counts. Inscription images and training records stay in the local archive.
