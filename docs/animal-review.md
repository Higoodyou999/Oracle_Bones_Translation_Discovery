# The white animal · Two disputed offerings

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/animal-review.json)

**Question.** A catalogue assigns HD142 and HD267 to the group that includes HD296. Should either sign move? The strongest case for a separate review is HD142. HD267 remains disputed. Neither original label was changed.

## HD142 · A possible boar

[Schwartz, HYZ 142.5](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=188) describes white boars. The closest known drawing belongs to 豭 (*jiā*, boar). The rubbing is closer to 豕 (*shǐ*, pig). With both views, the shape scores for a boar and the HD296 group are close, 0.733 and 0.724. These are cosine similarities.

A separate test restricted to pigs favors a boar with each view. This sign may have been grouped too broadly with sow examples. The reader uses **白豬 (*bái zhū*), white pig**, with boar as a possible interpretation. The images do not establish a different catalogue class.

## HD267 · Pig or ewe?

[Schwartz, HYZ 267.10](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=274) reads a white ewe. A [Tunghai University transcription, p. 3](https://clc.thu.edu.tw/download.php?dir=personal_seminar&filename=f9da2ed88d4f6eb1c96fd924a7d1043d.pdf&title=#page=3) gives a pig form. The drawing and rubbing both resemble the HD296 group more than the HD228 ewe group. With the images paired, those scores are 0.788 and 0.373.

Within the pig-only test, the drawing favors a sow and the rubbing favors a boar. The reader gives **白牲 (*bái shēng*), white sacrificial animal**, and explains both published readings. There is insufficient evidence to move the sign to the ewe group.

## What the tests establish

### Familiar signs on other objects

Five training runs held out groups of objects. All views of a bone stayed together. Four related examples of the same fifty-pair formula stayed in one fold. All 12 offering-study objects and the ambiguous HD170 were excluded from these fits. The GPU model combined paired images with the words around a masked sign.

| Reference use | Correct | Tested |
|---|---:|---:|
| Animal name | 462 | 490 |
| Female animal | 49 | 61 |
| Male animal or boar | 58 | 81 |
| Count or vessel measure | 6 | 12 |
| Ritual action | 180 | 182 |
| **Total** | **755** | **826** |

These 826 positions come from 575 objects. They test recognition of familiar signs in new objects. The [previous study](V3-Patch-5.md) withheld entire sign types and used different labels, so the percentages do not measure a change in accuracy.

The controls use catalogue readings screened by context and checked against published meanings. They include the [Academia Sinica animal examples](https://museum.sinica.edu.tw/collection/32/item/775/), [cow and bull in HYZ 198.4](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=222) and [CUHK’s discussion of 牝 (*pìn*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%89%9D). These are terms that can encode sex within an animal name. We have no separately validated class for a free-standing sex modifier.

The count controls include ten numerical uses of [屯 (*tún*) for pairs](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%B1%AF), one [卣 (*yǒu*) with wine](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E9%AC%AF&sub=1) and one [升 (*shēng*) at H30973](https://www.zywhyj.cn/Uploads/PdfFile/2022-05-26/628f007f6a2f9.pdf#page=5). Vessel counts and exact capacity measures are different. The small sample cannot rule out a livestock unit.

### What went wrong

The general classifier had female cattle examples but no female pig category. It gave a majority male vote at 10 of 11 positions that the edition reads as sows. We excluded those votes from ranking. An independent shape comparison learned from 23,250 other sign pairs across 216 written types distinguished 牝 (*pìn*) from 牡 (*mǔ*) at 94 of 104 positions, but 豭 (*jiā*) from 豕 (*shǐ*) at only 46 of 76. A general pig sign does not specify a sex.

To check the effect of unequal reference counts, each disputed crop was compared with two objects per group across 2,000 resamples. The HD296 group outranked the HD228 group every time, yet won against all alternatives only 1,018 times for HD142 and 1,386 for HD267. The same objects were reused. No probability of decipherment follows from these counts.

### A narrower test using published pig readings

The new comparison uses one example per bone from eight published boar readings and eight sow readings. A linear model on frozen image features was fitted on the GPU. Each fit withheld one boar and one sow. Each held-out object received one majority decision. The disputed examples remained outside every fit.

| Input | Boars matched | Sows matched | HD142 if pig | HD267 if pig |
|---|---:|---:|---|---|
| Both images | 7/8 | 6/8 | Boar | Sow |
| Drawing | 7/8 | 7/8 | Boar | Sow |
| Rubbing | 4/8 | 4/8 | Boar | Boar |

The paired result was **13 of 16**. The 64 overlapping fits share references. The test is conditional on a pig interpretation and cannot decide species. The examples come from one edition, and scribal style or catalogue grouping can explain part of the separation. An independent edition and additional sex contrasts would be valuable.

The [Schwartz edition](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf) provides the following parallels. The reader links individual references to the edition and the archive images.

- Boar comparisons use HYZ 124.3, 195.6, 226.9, 237.4, 240.9–10, 446.17–21, 459.5 and 493.7–8.
- Sow comparisons use HYZ 215.3, 241.14, 261.1, 274.1, 296.8, 394.2, 427.6 and 463.6.
- [HYZ 170.2 and 170.4](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=202) distinguish boars and a sow in similar lines. The local catalogue gives both pig positions the same reading. HD170 was set aside.

## Rubbing order and rankings

The first rule restored a link on H30359 but incorrectly joined passages on H23705. The revised model requires at least three signs on each side and drawing support for the neighboring links. It reconnected H30359 and preserved the boundary on H23705. The rule was revised after inspection, so this is a regression check on the familiar 994-rubbing benchmark.

| Measure | Earlier | Current |
|---|---:|---:|
| Correct links | 4,744 | 4,745 |
| Unnecessary splits | 225 | 224 |
| Cross-passage errors | 92 | 92 |
| Fully ordered passages | 597 | 598 |
| Fully ordered pages | 275 | 276 |

Across the archive, 12 objects gained a link. Three span an unreadable catalogue position. The reader flags those gaps and withholds direct-link credit. Nine passage scores rose and none fell. Sorting moved 614 of 17,150 ranks. Two interpretations changed. The separate 196-position review list kept its order. The original images, labels and earlier interpretations remain available locally.

[Full patch guide](patch-guide.md) · [All results](../results/README.md)
