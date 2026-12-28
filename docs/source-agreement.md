# Agreement across reference sources

[Research guide](README.md) · [Notebook 29](../notebooks/29-source-agreement.ipynb) · [Aggregate results](../results/V6-source-agreement.json)

> **Follow-up.** A [source-by-source audit](source-coverage.md) now separates usable image pairs from passages with two-sided text. It excludes H32742 from the evidence for its group. The earlier comparisons below remain diagnostic.

**On H32300 the first image match and the sentence both gave 焚 (*fén*, burn).** We then removed the closest source, H30791. The image model switched to 赤 (*chì*, red) on H15679. The recorded answer was right the first time. This is one way a conservative review rule loses a valid reading.

## The cost of asking for a second source

We hid known signs on 1,837 source groups. A drawing and a rubbing are two views of one inscription. The text model saw the surrounding signs with the target hidden. We asked whether the best image match and the best completion pointed to the same catalogue group.

| Requirement, in order | Correct among retained | Wrong | Correct among rare positions retained | False agreements with the answer removed |
|---|---:|---:|---:|---:|
| Image and sentence select the same group | 3,623 / 3,645 | 22 | 10 / 11 | 34 |
| Drawing and rubbing also agree separately | 2,469 / 2,474 | 5 | 5 / 5 | 13 |
| Image score clears the calibration cutoff | 831 / 831 | 0 | 2 / 2 | 1 |
| Repeat the image checks without the closest source group | 474 / 474 | 0 | None kept | 0 |

The last column comes from a second run on the same positions. We blocked the correct family from both lists at lookup. H1911 illustrates the single false agreement above the cutoff. The models picked 日 (*rì*, day) for 丁 (*dīng*). When we took away the best reference, the combined score still favored 日. The two views disagreed, so the match stopped there.

**Coverage was 4.1% of 11,480 positions.** Those 474 matches came from 405 source groups and 42 labels. 貞 (*zhēn*, put a charge) accounted for 240. We developed the replacement rule after inspecting earlier errors. The table describes this sample and does not give a future error rate. Familiar grammatical formulas can recur across different bones.

## Rare signs take two different losses

Here *rare* means that the text training set contained four to ten source groups for the code. It describes 363 positions spanning 95 codes. The image model recovered 204 first choices. The text model recovered 17. Only ten were right together.

| Available image sources for the correct group | Positions | Correct image | Correct text | Both correct | Correct image after both checks |
|---|---:|---:|---:|---:|---:|
| One | 23 | 8 | 0 | 0 | 0 |
| Two | 41 | 20 | 3 | 1 | 0 |
| Three | 107 | 49 | 4 | 4 | 1 |
| Four or more | 192 | 127 | 10 | 5 | 0 |

For 340 positions the catalogue already supplied at least two comparison sources. Only one rare image match survived both score checks. On H3858 the images gave the recorded 韋 (*wéi*), but the text picked 王 (*wáng*). On H32718 both models initially recovered 門 (*mén*, gate). The second reference still favored 門 overall, but the individual image choices split. These examples motivate a separate evaluation of visual variation within a sign and frequency bias in the sentence model.

## Sources and training

The [OBIMD archive](https://www.nature.com/articles/s41597-026-06967-0) provides drawings, rubbings, positions and catalogue groups. The local archive keeps the original records intact. A group collects records already linked to one source. Unrecognized joins can still exist. Known test positions are unique within a group and code. We excluded their source groups from fitting, calibration and the image reference list. We also checked for matching normalized crops across partitions.

- **Images.** Three networks learned on 7,637 examples from 2,980 groups. Three smaller models learned to compare reference scores across views on 392 further queries. We set the cutoff on 455 calibration queries. With a first gallery of 703 labels, 1,226 of 1,506 additional positions from 50 common labels matched. The drawing alone recovered 1,215. The small gain varied across source groups. With just one reference per label, only 52 of 65 retained matches were right.
- **Larger gallery.** The combined study used 3,623 reference examples from 1,995 groups, covering 890 labelled and 523 unmapped codes. An unmapped group can win without becoming a Chinese word. The test contains 6,869 positions whose codes were absent from image encoder training. These are still eligible for reference lookup and some codes appeared in text training.
- **Text.** Position, convolution and attention models learned from 27,782 masked positions on 4,902 groups. Each side contributes up to eight signs. Related repeats of the target, uncertain neighbors and unsupported transcriptions stay hidden. We capped each code at 630 source groups and retained codes with at least four. Of 474 output codes, 38 had no local reading. The 4,339 calibration positions set one frequency adjustment. The test included 541 positions without a correct text option. We counted all of them as misses.
- **Order.** The full text recovered 4,318 positions, compared with 3,296 using just the nearest two and 75 in reverse order. Reversing a line also reverses its boundaries. This contrast measures sensitivity to order and does not establish an accurate reconstruction of reading order.

## What the ritual sign tells us

We reserved 1,991 groups for the visual study, including all 2,904 disputed, uncoded or locally unmapped positions. Of 798 disputed or uncoded positions with usable paired images, six passed the strict comparison. Two lacked usable text. All four with sufficient text had earlier notes. A separate check of the main ritual group started with 13 uncoded positions suggested by text. Eleven shared the same combined image prediction, ten agreed in both views, three cleared the cutoff and one survived replacement.

| Plate | First source | Replacement | Rank of that group from the text |
|---|---|---|---:|
| H32241 | H32099 | H32090 | 1 |
| H32421 | H32480 | H32090 | 2 |
| H32248 | H32480 | H32670 | 58 |
| H15360 | H32480 | H32099 | Order uncertain |

These four visual comparisons share references. The first occurs before 伐 (*fá*), the second before 歲 (*suì*). Keeping 酉 (*yǒu*) as recorded on H32248 avoids silently changing it to 佑 (*yòu*) to fit a pattern. H15360 supplies too little ordered text. We have evidence of a recurring form. Its proposed meaning remains open.

For the separate H32742 group, four of nine examples survived replacement within the same unnamed group. None passed with that group excluded. Text favored 尞 (*liáo*) on H32742 and 歲 (*suì*) on H32673. H4493 placed 尞 sixteenth and 宜 (*yí*) thirty-ninth in the same text test. No translation was promoted.

## An earlier action analogy revised

In the [previous study](form-and-context.md), a choice restricted to actions suggested 伐 for 𠬝 in seven of 15 groups. Expanding the alternatives reduced this to three. In the three-category test, the model got 1,532 of 2,771 roles right. Always choosing an action would get 1,584. A likely role alone cannot supply the missing word.

The reader now distinguishes the published uses of [𠬝 in connection with captives](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%F0%A0%AC%9D&sub=1) and [㚔 in connection with seizing](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E3%9A%94&sub=1) from model comparisons. These are existing readings. The archive notes and dictionary record that distinction.
