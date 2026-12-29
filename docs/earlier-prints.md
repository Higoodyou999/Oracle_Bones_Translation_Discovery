# Locating a sign on an earlier print

[Research guide](README.md) · [Notebook 41](../notebooks/41-earlier-prints.ipynb) · [Aggregate results](../results/V6-earlier-prints.json) · [Patch notes](../CHANGELOG.md)

On H31981, one early sheet matches 18 of 28 neighboring signs. The predicted position of the sign before 令 (*lìng*, order) falls on blank paper. A second print matches just seven neighbors and preserves the sign. The two sheets show different portions of one catalogue record. Counting them as two witnesses would reward an accident of publication.

## Locating the fragment

We searched 68 upper-volume and 88 lower-volume sheets from *Yinxu Shuqi Houbian*. For each open plate we hid all disputed rectangles together and excluded overlapping neighbors. A GPU search compared the remaining strokes with every sheet at three scales and nine angles. The six highest scoring sheets received a more precise alignment. All supporting signs had to move together.

The placement test required three supporting signs, local correlation of at least 0.18 and a lead of 0.05 over the next placement. We then retested cropped interiors, assigning overlapping pixels only once. Three separate areas had to reach 0.25. The held sign could never move the frame or rescue a failed placement.

## Visible detail at a fixed position

After placement we compared the hidden sign at its predicted coordinates. The screen required correlation of at least 0.15 overall and 0.12 in at least two vertical thirds. The earlier copy also had to retain at least 13% as many bright ridge pixels as the reference. A missing line may reflect ink pressure, wear or a cut edge.

| Comparison | Searchable | Placement passed | Sign suitable for inspection |
| --- | ---: | ---: | ---: |
| Pilot, used in developing the search | 14 | 14 | 13 |
| Additional lower-volume links | 17 | 16 | 13 |
| Upper-volume links | 32 | 32 | 29 |
| Combined after pilot | 49 | 48 | 42 |

Of 36 indexed upper-volume plates, two were unavailable and two lacked enough anchors. The 49 searchable comparisons measure recovery of indexed locations. We chose the visibility thresholds after inspecting examples, so these counts describe this collection. Among 245 alternative placements, 27 passed the separate-neighbor check and seven resembled the target. None passed every check. Some alternatives could contain reprints, so this panel cannot establish a general false-positive rate.

Of 333 research positions, 33 had a plausible placement in either volume. Only 17 positions on 16 plates passed the visibility check. On H20619 nine neighbors locate the sign, but the lower third cannot settle whether the figure has a second baseline. These prints add **zero independent sources**.

## Checking for previous interpretations

We sealed the model predictions before consulting the earlier-reading index. We hid one known sign per plate and matched by the catalogue identifier, both immediate neighbors and at least one further surrounding sign. A unique candidate emerged on 1,572 of 4,700 plates. Of these, 1,291 matched exactly, 82 matched after allowing specified spelling variants, and 199 differed. A difference may reflect transcription practice or a bad alignment. The test does not settle which edition is right.

On 3,129 controls we intentionally substituted a different plate with the same two immediate neighbors. Even then, the procedure returned 225 candidates. The check therefore routes cases to review. It supplies no training labels.

The index covered 225 of the 298 research plates and returned eight specific flags. Four concerned earlier interpretations, two involved published disagreements and two had uncertain context. Review of related uses set aside five more. This leaves 320 research positions on 285 plates in 270 linked groups. A blank catalogue field can still conceal a published reading elsewhere.

## Examples in the reader

- **H13359.** The dictionary already recorded 大驟風 (*dà zhòu fēng*, a violent gust). The search pool had retained the middle sign. An occurrence-level check now catches that mismatch. [Jiang Boyi at NTU](https://case.ntu.edu.tw/blog/?p=45394) describes the sign and [Ye Yuying at Fudan](https://www.fdgwz.org.cn/Web/Show/291) discusses the degree word.
- **H17330.** The shape model chose 榆 (*yú*, elm). [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%9C%A8&start=30) discusses 梌 (*tú*) and reads the verb here as 渝 (*yú*, change). A graph, its ordinary dictionary entry and a reading in one clause are separate records.
- **H29783.** [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=410) records 斧 (*fǔ*, axe). [Chen Jian](https://www.fdgwz.org.cn/Web/Show/902) credits Li Xueqin with a comparison to HD480 and a reading of 珥 (*ěr*, an ornament). Both lists place the disputed item between one and nine. The outlines differ, and damage crosses the HD480 impression. The reader shows both suggestions without merging the signs.
- **H32550.** [Wang Ning](https://fdgwz.org.cn/Web/Show/4282) examines an earlier connection with 餗 (*sù*, cooked food) and argues for 享 (*xiǎng*, present an offering). The ritual role remains easier to identify than the exact modern rendering.

Five provisional families still occur in at least eight source groups. Four show three or more neighboring patterns in the selected examples. No new translation was established. The public notebook reproduces the counts from the aggregate file. Images, plate-level predictions and private catalogue text stay in the local archive.
