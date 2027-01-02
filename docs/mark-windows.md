# Reading a sign with a detached square

[Research](README.md) · [Notebook 74](../notebooks/74-mark-windows.ipynb) · [Anonymous outcomes](../results/mark-windows.json) · [Patch notes](../CHANGELOG.md)

The disputed position on H32673 contains an upper figure and a lower square. The drawing leaves a gap of 23 pixels. On the same bone the two signs of 父丁 (*fù Dīng*, Father Ding) are 24 pixels apart. The gap suggests a possible division. The same spacing can also occur inside a single character.

We tested two parts of that problem separately. The first measures how often the model recognises a complete sign on another object. The second asks what can go wrong when the model interprets two detached marks as two signs. **H32673 remains unresolved.**

## Additional examples helped at fixed settings

Three image encoders learned from 2,272 positions on 1,060 linked object groups. Groups containing any of 40 reserved headings or their aliases were excluded from fitting. We used disjoint groups for development, references and final comparisons within this study. A gallery entry represents one heading on one object group. A heading needs at least three groups and can have at most 48. Each score averages its three closest groups.

We recovered 1,097 reference examples from 745 previously unused groups, expanding the gallery from 6,168 to 7,265. This adds coverage within the existing archive. No new object or independent witness is implied. Of 8,279 withheld positions on 1,541 groups, 324 lacked an available heading. The other 7,955 supply the first-choice comparison.

![Effects of adding reference examples and adjusting for the number of examples](../results/mark-windows.svg)

| Drawing comparison | Available | Unfamiliar | Rare | Rare and unfamiliar |
|---|---:|---:|---:|---:|
| Positions | 7,955 | 2,250 | 294 | 267 |
| Original library | 6,491 | 1,527 | 47 | 46 |
| Expanded library | 6,566 | 1,592 | 63 | 59 |
| Original with count adjustment | 6,187 | 1,508 | 117 | 109 |
| Expanded with count adjustment | 6,228 | 1,526 | 124 | 115 |

The larger library recovered 134 correct first choices and lost 59 at the unadjusted setting. Giving each linked group equal weight raised accuracy from 80.7% to 81.6%. In 119 groups the number of correct answers rose and in 51 it fell. With adjustment the larger library gained 175 and lost 134.

Unfamiliar headings were absent from the encoder's fitting labels. Rare headings had three to five original reference groups. The two subsets overlap on 267 positions. Neither subset is a fresh replication of the other. Some archive examples have been inspected in earlier experiments.

### The cost of adjusting for frequency

Subtracting 0.05 × ln(reference count ÷ 3) reduces the advantage of having many possible matches. Changing only that rule on the larger library gained 63 rare first choices and lost two. Across all available positions, it gained 148 and lost 486. One cannot select a rule based on the reference count for the correct answer before identifying it.

The reader lets a researcher inspect comparisons under this rule alongside the underlying drawing rank. It shows the new order after the closest object group for the leading choice is removed across all headings. A candidate with fewer than three remaining groups becomes unavailable.

## The same square can mislead in several ways

An especially strict screen required agreement across two crops, the rubbing, both drawing scores and the removal check. It selected 101 of the 8,279 held positions. One accepted label was wrong. In H12047, the day in 今日 (*jīn rì*, today) looked like 丁 (*dīng*, the fourth calendar stem). A test this selective still needs an error analysis.

The second test selected 1,980 windows on 955 groups. They include 1,877 true pairs, nine joined titles and 94 single signs with separated parts. Five lower fragments of the single signs most closely resembled 丁. The model put 丁 first on 58 of 60 actual 丁 endings and on eight of 54 日 (*rì*, day) endings. Shapes alone cannot decide whether a square is a separate word.

A conditional language model used 335 日 and 198 丁 endings on 442 training groups. Given a known preceding sign and a guaranteed choice between these two labels, it recovered 195 of 213 endings. That task is easier than predicting neighbours from images.

| Lower sign correct with a predicted neighbour | Image | Context | Require agreement on the neighbour |
|---|---:|---:|---:|
| 54 actual 日 endings | 44 | 48 | 46 |
| 60 actual 丁 endings | 58 | 59 | 58 |
| Both sets together | 102 | 107 | 104 |
| All 1,875 usable adjacent pairs | 1,285 | 1,290 | 1,287 |

Two of the 1,877 pairs lacked usable image evidence. The 114 endings in the first two rows occur on 101 groups. Among those endings context recovered six positions and lost one. In H29712 a mistaken preceding sign looked like 父 (*fù*, father). Context then favoured 丁 over the correct 日.

On H32967 the top of 令 (*lìng*, command) resembled 今 (*jīn*, now). The model overlooked the rest of 令 and grouped the top with 山 (*shān*, mountain). It changed one wrong answer into another. Accuracy alone hides this failure.

After reviewing these errors we added a check for intervening ink, agreement in the rubbing and an established two-cell boundary. It retained 23 decisions on 22 groups and changed two answers correctly. It also withheld a real correction on H24748. **This extra check was developed on the inspected cases.** Its retained count cannot estimate performance on new objects.

## New words

Among the nine upper marks the two media agreed on the same first choice once. They agreed on six lower marks. The same counts survive removal of the closest reference group. Only six positions have adequate context for the [whole-sign comparison](open-options.md).

On H32673 the drawing favours 未 (*wèi*, a calendar branch). The rubbing favours 木 (*mù*, tree), which has only three reference groups. Removing one takes 木 out of the comparison. The lower mark resembles 丁 in both images. Twelve training groups support the known Father Ding control on the same bone. None of the conditional training examples places 未, 木 or 尞 (*liáo*) immediately before either ending. Missing examples cannot rule a reading in or out.

For the complete sign, 燎 (*liáo*, burn an offering) remains the strongest named comparison among the earlier 23 candidates. Leaving the reading open still scores higher. The same material viewed in pieces adds no independent confirmation. No passage or modern translation changed.

## Reproduction

Run from the repository root with Python 3.10 or newer.

~~~console
python tools/mark_windows.py
python -m unittest discover -s tools -p "test_mark_windows.py"
python tools/check.py
~~~

[Notebook 74](../notebooks/74-mark-windows.ipynb) reconstructs gains, losses, subgroup overlap and equal-group results. The public data contain per-group frequencies of anonymous outcomes. Each row starts with the number of groups and continues with one correctness code per position. Bit zero corresponds to the first method in the relevant method list. Within-group codes are sorted to remove order. A zero records an error shared by all methods. The study keeps the original images, labels, object identifiers, trainable models and locations private. The public checks reproduce the analysis of the recorded results. They cannot rerun training.
