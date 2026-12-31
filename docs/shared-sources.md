# When a reference collection leaves out the right sign

[Research](README.md) · [Source audit](source-audit.md) · [Notebook 69](../notebooks/69-shared-sources.ipynb) · [Results](../results/V7.7.json) · [Paired tables](../results/V7.7-pairs.json) · [Verification code](../tools/shared_sources.py)

**V7.7 · 31 December 2026.** Extra drawings helped when they covered the answer. They also displaced correct choices when the answer was missing from the extra collection. We kept the original model in charge of the rankings. No new translation passed review.

![First-choice differences with the correct reference sometimes missing and the trade-off between matching the same carving and the same sign](../results/V7.7-comparison.svg)

## What a correct answer means here

We ask a model to recover the recorded heading for a known sign on a different object. This gives us something we can mark right or wrong before looking at unresolved positions. The result measures retrieval. Establishing a word in a particular Shang sentence still requires the physical mark, its segmentation, the grammar of that occurrence, independent parallels, competing readings and a search for prior work.

We used three collections also used for morphology in [AlphaOracle](https://arxiv.org/html/2607.17849v1). We paired OBIMD drawings with rubbings, used EVOBC for historical forms and added screened HUST-OBC drawings. The [source audit](source-audit.md) identifies what went into training, what supplied comparisons and which materials were unavailable. We used our own encoders and rankings. No AlphaOracle-generated answer was a target.

## 1 · The result that changed the decision

We trained six new image encoders on a GeForce RTX 5070 Ti. The paired control preserved the architecture, starting weights, supervised spelling families, optimizer, drawing and rubbing schedule, and number of updates. We replaced about half the slots reserved for historical forms with available HUST-OBC drawings of the same label. X and L supplied 4,396 eligible drawings of 127 headings. Each fit actually saw 2,244 to 2,250 different drawings across 71 headings. Repeated presentations do not increase the sample count.

Separately, we let the original or retrained system consult X and L at scoring time. Per source and heading, 60% of the image score comes from its strongest match and 40% from the average of up to three leading matches. The two available source scores receive equal weight. One source on its own can supply a score. Subtracting 0.5 centers it. An absent heading contributes zero. Development selected the retrained encoder with reference weight 0.24, up from 1,068 to 1,076 correct first choices out of 1,278 eligible positions. The grammar weight remained 0.48 and the indirect Old Chinese series weight remained 0.04.

| First choice with answer in local gallery | Initial test | Additional object groups |
| --- | ---: | ---: |
| Original | 2,001 / 2,434 | 716 / 908 |
| Change training examples only | 2,013 / 2,434 | 711 / 908 |
| Use additional references only | 2,029 / 2,434 | 699 / 908 |
| Retrain and use additional references | 2,018 / 2,434 | 700 / 908 |

The last row was the development selection. Training alone on the additional set was a later diagnostic. The additional set uses all 305 available local headings. The initial test uses 186. Comparisons within a column use identical queries. The two columns have different difficulties and answer spaces.

**A closer look at the 908.** Among 665 positions whose right answers also appeared in the added references, the original and retrained systems got 522 and 542 right. Among the other 243, they got 194 and 158 right. The net gain of 20 and loss of 36 explain the drop from 716 to 700. Across the whole panel, 29 choices improved and 45 deteriorated. We can identify these two subsets after scoring because these signs are known. We cannot tell an unknown sign's true membership in advance.

The original model also made errors. It approved 26 positions on these additional groups and got eight wrong, all in one recurring spelling. The retrained system approved 79 and got 31 wrong. The original model's approval count of 161 with no mistakes on the initial panel would have overstated its safety elsewhere.

## 2 · A check that works without the answer

We froze a rule after examining the two panels above. It compares the original model's leading heading with the set of headings that the new collection can represent. It never inspects the answer.

1. Keep the local choice if the extra references do not cover it.
2. Otherwise compare only represented headings using the existing 0.24 weight. Preserve the local result when either lead is tied within 0.000001 or fewer than two options remain.
3. Use the result only to evaluate first-choice retrieval. Leave abstention and the original text unchanged.

| Panel | Object groups | All positions | Answer available locally | Local | Add directly | With rule | Gains / losses vs local |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Initial | 1,681 | 2,481 | 2,434 | 2,001 | 2,029 | 2,033 | 44 / 12 |
| Additional | 538 | 1,503 | 908 | 716 | 699 | 720 | 8 / 4 |
| Difficult | 1,175 | 3,883 | 3,167 | 2,386 | 2,384 | 2,412 | 49 / 23 |
| Limited context | 578 | 946 | 731 | 542 | 549 | 550 | 14 / 6 |

The last three score columns use the **same original encoder**. The direct-addition column is the reference-only treatment above. Across 3,972 disjoint groups, the rule never moved an unrepresented local leader. That property follows from the design. It does not establish that a protected answer is right.

The first two panels motivated the rule. We had already studied the original labels and errors on the difficult passages before evaluating this rule. The short-context stress test used a fresh group selection for this series. We had inspected group counts before scoring. It includes only regular signs with at most two other readable signs, with diviner frames excluded. None entered training or the discovery list.

The adoption rule required positive lower bounds on both heading and object resamples of the difficult panel, with no net loss elsewhere. That panel gained 0.82 percentage points. Its object interval was +0.27 to +1.37 points and its heading interval was −0.06 to +1.64. **The rule missed the heading test.** A word family can drive many apparently independent successes. We have kept the test in the research record and left live candidate order unchanged.

## 3 · When no right answer is possible

There are two distinct omissions. A correct heading may be missing from the external collection while present locally. It may also be missing from every option. For the second problem we withheld known alternatives together and recomputed indirect phonetic support. Natural absences remain in this challenge.

For the independent check, X, L and the combined H/Y pool each have one vote. We require agreement in both image views, agreement with local retrieval and survival after removing the best local reference group. The entire G source was left out because a historical shelf mark could hide a repeated object.

| Set | Positions | Three pools and both nearest views | Pooled views agree | Local agrees | After removal | Errors among retained | Wrong matches with right family absent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Initial | 2,481 | 509 | 395 | 345 | 300 | 0 | 1 |
| Difficult | 3,883 | 697 | 530 | 407 | 327 | 3 | 8 |
| Unlabelled | 1,903 | 45 | 33 | 3 | 2 | Unknown | Unscorable |

The difficult-set erasure result fell from 13 to 8 compared with the local check alone. A forced first choice and a selectively retained match have different denominators. None of these checks installs a translation.

## 4 · Image alignment can teach the wrong lesson

This is a separate paired experiment. We trained 18 encoders across six seeds. Each batch contained 24 spelling families and four different physical groups per family. We averaged the two directions of cross-entropy on drawing and rubbing similarities. A single weight moved the target from a uniform distribution over four examples of the same spelling to a point mass on that exact carving. At 0.5, the corresponding image receives 0.625 target mass and each of the three other examples receives 0.125. The optimizer, 1,600 steps, initial weights, views and sampling order were held fixed within a seed.

We selected one query per object group by a fixed hash. Of 1,681 groups, 82 had no match elsewhere and were excluded from both paired endpoints. The original and reflected comparisons were averaged. We averaged similarity matrices across seeds before ranking. The second task removed all candidates on the query's object. Ties with the correct answer count against it.

| Drawing to rubbing, same 1,599 queries | Exact carving | Same recorded spelling on another object |
| --- | ---: | ---: |
| Pixel baseline | 688 | 542 |
| Spelling target | 721 | 1,195 |
| Half and half | 906 | 1,223 |
| Exact target | 1,019 | 1,116 |

All six seeds gained exact matches and lost cross-object matches in this direction. For the ensemble, 368 exact choices improved and 70 worsened. On other objects 118 improved and 197 worsened. The paired changes were **+18.64 points** and **−4.94 points**. The corresponding 95% heading intervals were +16.35 to +20.91 and −7.63 to −2.07 points. In reverse, the cross-object change was only −0.81 points with an interval of −3.99 to +2.45. The middle weight is promising, but this experiment provides no independent confirmation of a winning setting.

We resampled complete recorded headings and, separately, complete object groups with replacement 10,000 times. Intervals hold the gallery fixed and describe sensitivity to the query mix. Seeds share data. A linked object group can still hide an unknown duplicate. This is an internal study on an archive used in earlier experiments.

## 5 · What remains open

- **Ritual sign.** The strongest visual match among three candidate words is 燎 (liáo, burn an offering). It ranks 15th among 1,761 headings for the nine examples. The shape changes substantially if the lower box is a separate sign. An [earlier index](https://zidian.odict.net/857041311/jiaguwen/) already places five of the objects under 杳 (yǎo). Its [later dictionary sense](https://dict.variants.moe.edu.tw/dictView.jsp?ID=20771&powerMode=2) does not establish the meaning here. We treat the prior proposal as a warning about priority.
- **Lower box.** Five of nine images favored a split. Six had both lower views resembling 丁 (dīng). Only three did both. On comparable closed shapes the same test recovered 39 of 80 genuine endings, but also split one of 137 single signs and misread two of 543 other endings. Neither H32673 nor H32742 qualifies.
- **Two image matches.** On H1951 a side stroke remains unexplained by 羊 (yáng, sheep). On H5433 a faint rubbing prevents confirmation of 生 (shēng, grow or be born). Catalogue omissions remain a possible explanation.
- **Other comparisons.** 饗 (xiǎng, offer a feast) leads the H4493 shortlist in shape and ranks 115th in the broader search. 福 (fú, blessing) ranks 26th for the H6734 pair. Neither has enough independent contextual evidence.

## Reproduction and limits

```bash
python tools/shared_sources.py --resample
python -m unittest discover -s tools -p "test_shared_sources.py"
python tools/check.py
```

The [paired tables](../results/V7.7-pairs.json) give frequencies of clusters with the same numbers of gains, losses, both right and both wrong. The public code reconstructs the comparisons, implements the coverage rule on arbitrary inputs, checks the figure and independently resamples the anonymous counts. Suppressed ordering and a different random generator produce small differences in interval endpoints. The release omits source pixels and texts, object-level predictions, training weights and object IDs in the tables. Reproducing the full model fits requires licensed inputs. These numbers support a study of model behavior. They establish neither priority for a method nor superiority to another research group.
