# Two dates on H30732

[Research guide](README.md) · [Notebook 42](../notebooks/42-two-dates.ipynb) · [Aggregate data](../results/V6-two-dates.json) · [Patch notes](../CHANGELOG.md)

**The spacing of the signs favors keeping 歲 (*suì*) with 丁卯 (*dīngmǎo*).** The other question contains a sign whose reading is still open. A model can attach that sign to a date without identifying the word.

## Two questions with the same ending

Two day headings occur on this bone. Each introduces a question ending in 叀吉 (*huì jí*), a formula about whether something would be auspicious. The disagreement concerns the sign just before that ending. Here □ denotes the position under study.

| Heading | Local arrangement | [Sun Yabing, examples 33a and 33b](https://www.aisixiang.com/data/190945.html) |
| --- | --- | --- |
| 丁卯 · *dīngmǎo* | 歲 · *suì* | □ |
| 甲戌 · *jiǎxū* | □ | 歲 · *suì* |

The date and the adjacent sign are sometimes in separate columns. A short jump sideways can follow a longer vertical run. The local reader lets the visitor switch the two assignments while viewing the original rubbing and drawing. Neither image moves. The outlines show which mark belongs with each date under that reading.

[Sun’s discussion](https://www.aisixiang.com/data/190945.html) connects the recurring expression with a ritual dance to stop rain. It also records an earlier proposal of 奉 (*fèng*, present or offer). The role of the sign in the formula is disputed. Neither proposal originated in this experiment.

## Testing the layout

We gave the models two openings of up to five marks and two three-mark continuations from the same object. Each model scored all four arrangements made by switching the first marks of the continuations, their final two marks, both or neither. The date headings stayed fixed. The models saw the positions and sizes of the boxes. We withheld the actual characters, their images, the text of the paper and the identifiers of the objects. The main score measures which opening received the correct first mark according to the archive.

We trained two networks per fold on an RTX 5070 Ti. The first used distances. The second also used signed offsets. Each fit kept related sources together. The full training pool across five folds contained 675 main pairs and 964 extra cuts for training. Held-out pairs were scored only by models trained without their group. H30732 and the ending 叀吉 stayed outside training.

| One comparison per linked group | Nearest opening center | With direction | Average of both networks |
| --- | ---: | ---: | ---: |
| Main pairs after 貞 (*zhēn*) | 53/53 | 53/53 | 53/53 |
| Reserved pairs after 貞 | 41/41 | 41/41 | 41/41 |
| Different first signs with the same two following marks, any position | 164/164 | 164/164 | 164/164 |
| Pairs with the closest competing distances | 459/469 | 468/469 | 469/469 |
| Subset outside the two earlier marker panels | 389/396 | 395/396 | 396/396 |

Only **two** of the reserved groups had the closer combination of different known first signs and a repeated ending after 貞. The panels overlap. Two cases give little evidence about how often this exact pattern is read correctly.

The difficult panel was designed after inspecting the first results. We considered 38,008 complete pairs of cuts, then chose one per linked group with the smallest absolute distance difference between rival pairings. The directional network recovered ten assignments that the distance rule missed and lost one. The combined score kept all 469 first signs with their recorded openings. On H33149, a separate inspected error, the directional network joined the wrong sloping columns. The other network kept them separate. This task supplies the two openings and the candidate continuations in advance. It cannot measure performance on finding all the passages of an unfamiliar rubbing.

On H30732 all five directional fits kept the archive pairing when each center was moved independently by up to a fifth of its box dimensions. There were 256 trials per fit. These 1,280 checks measure sensitivity on **one object**. A consistent layout preference cannot decide either historical meaning or the original reading order with certainty.

## Names, earlier readings and the ordinary-word pool

A separate set of 24 fits masked target spellings and their linked forms. We compared two network designs in six folds with and without titles. We excluded related source groups and repeated masked sequences, including four more positions that became identical during tokenization. After these checks, 6,194 known uses remained on 3,453 linked sources. Of 128 known spellings, 125 supported a comparison across eight different source groups and at least three neighboring patterns.

| Prediction of a broad role | Matches to the reference category |
| --- | ---: |
| One passage | 48/125 |
| Mean across distinct patterns | 69/125 |
| Learned pooling of eight sources | 71/125 |
| Learned pooling with titles removed | 70/125 |

The reference categories describe common uses of a spelling. Some sentences use the spelling differently. The pooled model recognized only **3 of 13** spellings associated with names. The strict screen selected six groups as actions or objects. Five matched the assigned category. That covers just 5 of the 58 reference actions and objects. The sixth was 年 (*nián*) in harvest contexts, where a calendar label may be too narrow. Failure to flag a name is weak evidence for an ordinary word.

The position register found 45 uses on 43 lines that needed protection from a new-translation claim. Seven had earlier transcriptions. Six had existing proposals, twelve belonged to a published ritual debate and nine might name a person or ancestor. Ten shared a potentially detached ending. H30732 accounted for the single date disagreement. Each position has its own check, so another gap on the same line can remain open.

- On H377, [Zhu Shengyu, example 79](https://www.cuhk.edu.hk/ics/clrc/crcl_105_4/zhu.pdf#page=15) prints 升歲 (*shēng suì*) and 作餗 (*zuò sù*) in one sequence. The two gaps are separate. [Yu Suisheng, example 16](https://wxs.swu.edu.cn/info/1024/1415.htm) gives a comparison on H23224.
- On H10307, the last animal in a hunting tally is counted once. [Fu Qiang](https://fdgwz.org.cn/Web/Show/4187) discusses an earlier identification as 麂 (*jǐ*, muntjac). Our model did not establish the species.
- On H35656, [Ochiai’s table A, printed page 400](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=61) supports a named ancestor. The forecast earlier in that line is [a separate problem](V5-Patch-53.md).

The pool went from [320](earlier-prints.md) to **275 positions on 247 plates**. Only three candidate families spanned at least eight linked source groups and had enough context for the test. **None passed the ordinary-word screen.** The [notebook](../notebooks/42-two-dates.ipynb) reconstructs the comparisons from aggregate counts. Raw images and individual model outputs remain local.
