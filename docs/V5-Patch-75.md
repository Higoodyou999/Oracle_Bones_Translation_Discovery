# A six-rayed mark above a box

[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 18](../notebooks/18-lower-enclosures.ipynb) · [Measurements](../results/V5-Patch-75.json)

**V5.11.7** · On H32742 a small box sits under a branching mark. The sign follows a libation and precedes an animal offering. Nine records in our working catalogue give the shape a single position. On **H30937 and H30981**, a very similar arrangement has two positions. We kept both segmentations visible.

The whole outline favors 暮 (*mù*, dusk). The surrounding words favor 歲 (*suì*, here a sacrificial rite). The upper part often looks like 尞 (*liáo*, associated with burning). Each comparison describes a different feature. **The reading is open.**

## 1 · Start with known writing

The paired-image test used known crops from source families withheld from the current fits. We grouped related views before splitting. Two images of the same inscription contribute one test case. Earlier experiments had already examined some controls. The scores apply to supplied positions and the available vocabulary.

| Test material | Signs | Both images | Images and context | Change |
| --- | ---: | ---: | ---: | ---: |
| All known positions | 6,436 | 5,957 | 6,066 | +109 |
| Longer inscriptions | 2,154 | 2,035 | 2,071 | +36 |
| At most 25 training examples of the character | 379 | 263 | 259 | −4 |
| A written form absent from training | 31 | 16 | 16 | 0 |

The last three rows overlap. The full test gained 149 correct first choices and lost 40. The drawing alone recovered 5,939. The rubbing alone recovered 5,103. Giving more influence to the drawing helped on the development set. That leaves the combined score sensitive to choices made by the person who drew a sign.

A separate experiment withheld **whole words** as training answers and compared them to a later bronze-script reference collection. Of 41 test words, 31 had a representative. The joined model placed 25 first after averaging within each source family and then across families. Image matching alone placed 20 first. Counting individual positions instead gives 289 versus 213 correct out of 608. Ten absent words remained errors. The records came from [OBIMD](https://www.nature.com/articles/s41597-026-06967-0) and the separate [EVOBC collection](https://arxiv.org/abs/2401.12467).

## 2 · Check the lower part against the rubbing

We marked enclosed spaces on the training drawings. A separate network then estimated their centers using the paired rubbings. The test input was a supplied rubbing crop, 64 pixels on each side. A match required a center within five pixels of an unused reference. The table covers only the lower part of the crop.

| Method | Correct locations | Proposed | Reference locations | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Image intensity | 618 | 1,706 | 2,110 | 36.2% | 29.3% |
| Learned centers | 1,257 | 1,837 | 2,110 | 68.4% | 59.6% |
| Higher cutoff | 418 | 519 | 2,110 | 80.5% | 19.8% |

The higher cutoff missed the 85% precision target on the test set. On the eleven exploratory examples, seven of nine single positions and both proposed joins have a matching center. The local reader overlays a ring on the measured location and leaves the underlying image intact.

The same geometry can have several uses. A lower box can be the shape used for 丁 (*dīng*, a calendar stem), part of another sign, or the lower member of a compressed pair. Among 28 known compact expressions ending in 丁, the component test recovered it in 19. The layout model separated only four of thirteen known stacked expressions correctly. We therefore retain the catalogue boundaries.

## 3 · Ask where the candidates disagree

| Reading to test | Paired image rank | Context rank | Joint rank on all eleven |
| --- | ---: | ---: | ---: |
| 暮 · *mù* · dusk | 1 | 343 | 1 |
| 尞 · *liáo* · compare burning | 3 | 11 | 3 |
| 歲 · *suì* · a sacrificial rite | 437 | 1 | 119 |

The first place for 暮 comes from averaging scores. It led just **three individual joint predictions**. It kept first place in ten of eleven tests that omitted one source. Among the seven examples with longer context it came second. A lexical match must survive all the omissions, and no listed word was in the first three for each image and the sentence on the same example.

The upper portion alone resembles 尞 in six examples. The [CUHK entry for 尞](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%B0%9E) discusses its relationship to 燎 (*liáo*, to burn). A resemblance to a component gives a testable alternative. It does not determine how the lower box functions. The [history of 莫](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E8%8E%AB) also gives an important comparison for the meaning “dusk.”

## 4 · Keep earlier work separate

One [study of 以, examples 4a–4d](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=3) uses 杏 (*xìng*) as a printing convenience for the H32645 form. Reading it as “apricot” would introduce an unsupported object. A [comparison in the Feng Chia Journal of Humanities and Social Sciences, pp. 44–45](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46) already compares its use to the verb 歲. That grammatical parallel predates this experiment. The question of one position versus two also has a catalogue history. We used external records for verification only.

## 5 · What changed in the reader

Rankings now includes **1,293** passages scored on their tested known signs. Context improved 137, worsened 35 and left 1,121 unchanged. This comparison measures sign recognition. The English translations keep their previous scores. New words lets the reader switch among the nine recorded positions, the expanded comparison of eleven and the seven in longer contexts.

The wider search screened 1,714 unassigned positions. Seven broad forms reached eight distinct long-source families. None passed the combined tests. We retain the competing readings so that a later example with a different phrase can distinguish a time expression from a ritual action.
