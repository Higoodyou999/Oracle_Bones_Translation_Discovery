# Rain, dance and the risk of splitting a sign

[Research](README.md) · [Notebook 34](../notebooks/34-rain-check.ipynb) · [Results](../results/V6-rain-check.json) · [Checks](../tools/rain_check.py)

On H30031, passage 3, the image model finds a rain-like mark above a dancer. On H30029, the layout model sees two separate positions. **The two tests pass on different inscriptions.** Joining those results would make one reading look better supported than it is.

## A boundary changes the reading

In the first comparison, a model learned only isolated signs from paired images. For the follow-up we gave each of 484 eligible labels the same number of reference examples. We drew three training sources per label and repeated the comparison 31 times. For each part we required 24 or more votes for the same spelling from the drawing, the rubbing and their combined scores. The classifier also had to agree with scores of at least 0.55. The cut followed a low-ink line chosen on the drawing before scoring labels. A separate horizontal cut tested sensitivity.

| Local example | Comparison | Limitation |
| --- | --- | --- |
| H30031, passage 3 | The lower part matched 舞 (*wǔ*, dance) in 31/31 drawing comparisons and 29/31 rubbing comparisons. H31033 supplied the closest known dancer in both views. | The layout check did not support two positions. |
| H30031, passage 2 | The lower part again resembled a dancer in the drawing. | Only 4/31 rubbing comparisons favored it. Both passages come from one bone. |
| H30029 | The layout test supported separate positions. | The preferred upper match in the drawing changed from 米 (*mǐ*, grain) to 雨 (*yǔ*, rain) with the horizontal cut. |
| H30041 | The upper part resembled rain. | No lower-part rubbing comparison favored dance. A forced cut on the ordinary rain sign on the same line also produced a persuasive false pair. |

The other three examples had damage or inadequate context. In all, seven marks on six source groups yielded no agreement between the primary parts and layout checks. A vote count measures sensitivity to the selection of known examples. It does not count independent inscriptions.

**Prior scholarship.** [Wáng Zǐyáng, section IX, notes 101–103](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=33) discusses 霝舞 (*líng wǔ*) on H30031. He questions whether the expression names a dance and considers a possible recipient of the ritual. The shape model independently compared the upper part with 雨. That visual resemblance cannot distinguish the historical readings. No new translation is proposed.

## Known controls and the cost of caution

A GPU experiment compared scale alone, a two-view convolutional classifier and a classifier combining images with relative dimensions. The training set contained 1,800 single labels, 330 compact two-label expressions and 1,799 real adjacent pairs. One out-of-bounds training pair was excluded. The test used 2,272 original rectangular crops from 1,456 held-out source groups. A pair of neighboring signs was cropped as one rectangle from the original plate, without pasting signs or marking the boundary.

Of 759 spellings absent as complete examples from layout training, the combined classifier identified 641 layouts. Its recall was 185/220 for singles, 31/92 for compact expressions and 425/447 for neighboring pairs. Equal class weighting gives 71.0%. Balancing classes within matched aspect-ratio bins reduced the score to 58.1%. Ink alone reached 60.1% in that matched comparison. The matching procedure emphasizes the smallest class in each bin and only 38 effective cases per class contribute.

The following rules operate on the same 2,272 crops, including 1,000 single labels, 272 compact pairs and 1,000 adjacent pairs. The parts model could already have seen the individual signs. The layout model and the parts model had no fitting sources in this test. The control layouts and labels are archive conventions.

| Required evidence | Accepted | Correct pair | False split of a single | Wrong pair | Correct pair and layout |
| --- | ---: | ---: | ---: | ---: | ---: |
| Parts alone | 348 | 293 | 45 | 10 | 282 |
| Parts and a non-single first choice | 295 | 286 | 3 | 6 | 282 |
| Parts and layout agreement | 241 | 234 | 2 | 5 | 233 |
| Separate positions and a second cut | 227 | 221 | 2 | 4 | 220 |

The agreement rule requires both image-based classifiers to agree across both views, a joint score margin of at least 1.35 and at least three other single signs for local scale. Of the 1,272 recorded pairs, 234 were recovered. Correct labels can still have the wrong layout, as on HD472. We score neighboring pairs in top-to-bottom order and compact labels in either order. These counts cannot measure full-page reading order.

Two false splits survived. The model saw two 止 (*zhǐ*) shapes in 步 (*bù*, step) on H32941. On H7958 it saw 亯 (*xiǎng*) and 羊 (*yáng*) in one position labeled 敦 (*dūn*). Even several strong component matches may belong to one character. These diagnostic rules were developed after inspecting the motivating cases and do not automatically rewrite the reader.

## The word before rain

On 62 masked queries from 56 held-out source groups with no exact training repetition, a simple local phrase lookup recovered 39 labels. The neural systems with and without repeat reduction both recovered 38 among twelve choices. They used different sampling weights. Excluding all rain-bearing training sources reduced the score to 25. With its full vocabulary the main model got 24 right.

The stricter rule accepted 16 answers, of which 14 were correct. After removing the correct option, it accepted 7 wrong answers in 62 trials. On the three usable research positions, the unrestricted first choices were 其 (*qí*) on H12656, 冓 (*gòu*) on H12664 and 延 (*yán*) on H12665. None passed. Seven parallels for the last example repeat a single short formula.

[Jiāng Bóyì at NTU CASE](https://case.ntu.edu.tw/blog/?p=42796) discusses 延雨 (*yán yǔ*) and 卣雨 (*yǒu yǔ*) in the sense of continuing rain. A related wine-vessel use of 卣 (*yǒu*) is documented in the [CUHK character database](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%8D%A3). Neither reference determines which word fills the gap on H12665.

## Transfer to unfamiliar spellings

[Notebook 33](../notebooks/33-sound-clues.ipynb) left eleven correct options outside its vocabulary. Here we supply a possible later sound element and include its relatives from the [Shuōwén data](https://github.com/shuowenjiezi/shuowen/tree/6553a350763ce4feca2c5d1cc2cad7e594dc2975). Connected spellings were removed from supervised targets and visible neighboring text in each of five folds. Models predicted shared dictionary sections and descriptive features. Later dictionary attributes do not establish Shang usage.

There were 948 questions with at least two visible neighbors and no exact training repeat of the masked window or passage. They represent 754 source groups, 125 recorded spellings, 115 supplied clues and 97 connected dictionary groups. Every question used a supplied clue. The test does not include recovering that clue from a new sign.

| Evaluation | Context | Images | Combined |
| --- | ---: | ---: | ---: |
| All 948 positions | 250 | 159 | 239 |
| 168 positions for 96 spellings occurring 1–4 times in this test | 56 | 62 | 82 |
| Equal weight per spelling, all 125 | 30.5% | 33.9% | 43.1% |
| Eleven formerly missing choices, separate diagnostic | 2 | 3 | 2 |

The frequency breakdown is exploratory. Of the eleven former omissions, the joint method recovered the catalogue labels on H14070 and H20762. Each failed one image view. In the larger test, only 21 of 105 answers retained under a strict agreement rule were correct. It also proposed 224 unnecessary changes on 6,994 controls where the original bare spelling was already right.

We recomputed the rankings using every eligible donor from a different source in the same fold. Each donor source contributed equally, then each eligible position within a source contributed equally. Substituting both text and images gave 22.1% with equal spelling weight, against 43.1% with the original evidence. With equal position weight the comparison narrowed to 23.0% against 25.2%. Resampling connected dictionary groups gave a paired difference interval from −6.2 to +13.5 percentage points for equal position weight. The 216,386 comparisons reuse the same 948 questions.

The combined model is worth investigating for uncommon spellings. It has not justified automatic translations. The [aggregate results](../results/V6-rain-check.json) let readers check the counts and compare decision rules. Images, per-position records and local weights remain in the archive. [Source policy](sources.md)
