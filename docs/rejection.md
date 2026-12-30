# Recognizing when a shape has no reliable match

[Notebook 61](../notebooks/61-rejection.ipynb) · [Grouped counts](../results/V6-rejection.json) · [Analysis code](../tools/rejection.py) · [Previous study](command-roles.md)

An empty dictionary entry makes a misleading nearest match especially dangerous. On 747 known positions we deliberately removed the expected spelling family. The earlier rule still offered 146 answers. The stricter rule offered four. That improvement came at a considerable cost. With the normal reference list, the new rule answered only 39 times.

**Decision.** Use the stricter rule to select images for inspection. Keep the broader search for comparison. Retain the original transcriptions and leave the seven surviving image matches unconfirmed.

## The controlled comparison

Both rules use the same four networks, the same comparison images and the same rankings. Their only difference is the decision to return the first choice or abstain. Exact here means the same encoded spelling as the held-out archive label.

| Test | Rule | Exact among accepted | Coverage | False calls with answer withheld |
| --- | --- | ---: | ---: | ---: |
| General, 250 families | Earlier | 241 / 334 | 334 / 747 | 146 / 747 |
| General, 250 families | Stricter | 36 / 39 | 39 / 747 | 4 / 747 |
| Look-alikes, 61 families | Earlier | 251 / 327 | 327 / 761 | 101 / 761 |
| Look-alikes, 61 families | Stricter | 18 / 22 | 22 / 761 | 2 / 761 |

Of the 747 general queries, 603 had the expected spelling available. The first candidate was correct on 398 of the 747. Both rules accepted 37 cases and matched 34 of those exactly. The stricter decision dropped 90 wrong calls and 207 correct calls, and recovered two correct calls. If the true label was naturally absent, the earlier method answered on 54 of 144, the stricter one on two.

The controlled removal is a separate experiment on all 747 cases, including those already missing their exact answer. Its two results differ by 19.0 percentage points. A paired resampling of the 250 families gives a 95% range of 15.1 to 23.4 points for the reduction. It measures sensitivity to the mix of known families. We cannot infer the chance of a particular decipherment from that range.

## Model and data

We left out all 1,762 linked object groups containing a main sign marked disputed, unmapped or unlabelled. We also excluded designated comparisons and repeated images. One archival spelling and graph identifier represented each known family. No evaluation group or exact crop entered the fit. Reproductions that have escaped the available links remain a possible source of overlap.

| Split | Positions | Spelling families | Linked groups |
| --- | ---: | ---: | ---: |
| Train the encoders | 8,016 | 239 | 3,928 |
| Develop the decision rule | 731 | 250 | 731 |
| General test | 747 | 250 | 747 |
| Deliberate look-alikes | 761 | 61 | 761 |

1. Train four convolutional encoders from scratch on the RTX 5070 Ti. Each sees 2,950 batches of 128 paired positions. The network learns a spelling and pairs a drawing with the corresponding rubbing through a 240-dimensional feature vector. Two training runs include partial views. The matching loss excludes other examples with the same label as negative pairs.
2. Check 27,276 reference files from two printed collections. Set aside 258 filename disagreements, 4,114 repeat or conflicting entries, and 1,880 beyond the cap. This leaves 21,024 reference forms under 1,556 labels for image comparison only. Mirrored copies count as potential repeats. A match to a second printed drawing need not represent a second bone.
3. For every query, suppress near copies of either view against the bank. Compare the same orientation for both views. Combine drawing and rubbing similarities with weights 0.60 and 0.40. Combine the two strongest references with weights 0.55 and 0.45. A single reference incurs a penalty and cannot pass either rule.
4. Require the two images to agree on the winner. The earlier rule also requires a lead of at least 0.035 in both views. For the new rule, fit a regularized logistic model on 27 measurements including the lead over competitors, stability between runs, agreement across views and the strength of the second reference. Each calibration query also has a counterpart with its spelling family withheld.
5. Use 150 calibration families to fit the decision model with equal family weighting and five-fold checks. Require a score strictly above the largest observed incorrect or missing-answer score in the other 100 calibration families. The cutoff of 0.8791 is a score on this design. The separate final test contained three exact-label errors among 39 selections. Freeze all decisions before opening the unassigned list.

## Four spelling differences

On the look-alike panel, all four discrepancies have later dictionary support as variant forms. The links explain the written relationship. They do not establish the use of a word in the Shang period.

| Recorded | Matched | Source for later written forms |
| --- | --- | --- |
| 龝 | 秋 | [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=31186) |
| 兕 | 𤉡 | [Chinese University of Hong Kong](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%85%95) |
| 焚 | 燓 | [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=25809) |
| 射 | 䠶 | [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=11456&powerMode=2) |

We retained the original 18 of 22 exact score. As a sensitivity check **after seeing the errors**, we excluded all four pairs together with the original spelling families. Two were already grouped by the initial procedure. The expanded exclusions touched 32 look-alike positions. False calls fell from 101 to 94 with the earlier rule, and from two to zero with the stricter one. The general test stayed at 146 and four. A broader exclusion drawing on Unihan variant relations left these counts unchanged. Repeating a test on the same cases cannot establish zero risk.

## The last item on H10307

On this hunting record a deer count and another tally precede the sequence 豕十□一. The drawing, rubbing and combination each put 旨 (*zhǐ*) first. For 兔 (*tù*, rabbit) the corresponding ranks were 341, 283 and 322. Only three of nine known rabbits retrieved 兔 first, so the comparison has little power to exclude it.

We checked 107 known signs between numeric groups on 82 linked objects. The tested spelling family, group, repeated frame and matching image were removed from each fit. The full grammar model was correct 50 times, equal to position alone and below the constant non-animal choice of 62. It missed both hunting examples. A wider distinction between a counted item and other uses scored 77 of 89, one above the constant choice. On H10307 all six fits switched from the non-animal to the animal side when nearby animal and numerical clues were concealed.

The image result was frozen before checking the readings. [A study of 豕, example 38](https://library.ttcdw.com/dev/upload/webUploader/202407/1720788298c9d950170485c02b.pdf#page=4) prints 旨. [Guo Moruo, item five](https://www.diancangwang.cn/xueshuzaji/ea644a5260e9/456c66a83e5b.html) prints 兔. The modern dictionary gloss of 旨 would not explain this position. We assign neither a modern word nor an animal species.

## Other limits

- **H1450.** An earlier [printed impression](https://commons.wikimedia.org/wiki/File:SSID-13362440_龜甲獸骨文字_卷2.pdf) shows the break near the recorded 束 (*shù*). The clearer loops on H1449 belong to another object. In a separate 78-label test, full examples achieved 778 of 876 first matches and cropped examples achieved 574. All four examples of 束 failed both tests. Only 69 of 136 compounds yielded both recorded parts.
- **H31994 and H31995.** These share a date and a frame before 眾 (*zhòng*, people). On 67 controls the following noun alone sorted 66 correctly. Removing it gave 41 correct against 46 for position. A mobilization reading already appears in *甲骨與青銅的王朝*, examples 28–30 in the discussion of 眾. We do not select a specific verb.
- **H18075 and H18076.** The resemblance to 窺 (*kuī*, peer) yields one accepted image match. The two other positions occur together on one object. The neighboring signs differ. The context does not support an account of an astronomical observation.

Of 1,902 unassigned positions with two usable images, seven passed the screen. Only H61 was among the 192 priority positions, and a personal reference remains possible. H575 has a second disputed position in a recipient expression. [H6355 already appears in work on 皇](https://www.zywhyj.cn/Uploads/PdfFile/2023-12-09/6574290e09b32.pdf#page=1). The form on H32014 still lacks a secure contextual interpretation. H35402 is in a diviner position. All seven pairs of references came from a single printed collection.

We also registered 51 records to 45 full pages of the [1937 volume of 殷契粹編](https://commons.wikimedia.org/wiki/File:NCL-001182179_殷契粹篇_v.1.pdf). The 47 longer records have 142 indexed lines and 755 readable positions. The other four are short comparisons. These are earlier impressions of existing objects. They supplied no extra votes or training labels.

## Reproduction

Run `python tools/rejection.py` or open the notebook. The public table groups families with identical counts. The analysis reproduces both decision tables, their overlap, the variant check and the paired resampling. It uses only the Python standard library. Private source pages, position-level data and trained weights stay in the local archive.
