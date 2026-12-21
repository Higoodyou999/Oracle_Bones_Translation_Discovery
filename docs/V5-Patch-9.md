# V5 Patch 9 · A name in two versions of a campaign question

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-9.json)

**The sign on H33042 and H33043 most likely names the people or territory targeted by a campaign.** The proposed sense is 被討伐的方國 (bèi tǎo fá de fāng guó). The historical name and its pronunciation remain unknown. This is a stronger interpretation of the sign’s role. No new word has been deciphered.

## What changed the ranking

Both questions mention 伐 (fá) and ask about receiving support. H33042 puts 方 (fāng) after the gap. H33043 omits it. The near-duplicate questions may concern one event. The more informative comparison is a different pair. On H31976 and H31973, the known name 召 (Zhào) occurs in the corresponding position with and without fāng. Its shape differs from the target. The parallel explains the omission without equating the names.

The general model chose a named community on H33042 and a direction on H33043. We followed up with a narrower question. Could the expression after fá refer to a campaign target, or could it count or name a sacrificial victim? Three training splits held out different target words and excluded the test objects and candidate objects. Known names, counts and animal terms supplied proxy labels. All models ran locally on an RTX 5070 Ti. We scored known examples before querying gaps in each experiment.

| Focused test | Campaign targets | Counts or victims | Total |
| --- | ---: | ---: | ---: |
| Both sides of the gap | 33 / 34 | 24 / 25 | 57 / 59 |
| Hide fāng | 33 / 34 | 23 / 25 | 56 / 59 |
| Preceding signs only | 31 / 34 | 20 / 25 | 51 / 59 |

Both H33042 and H33043 favored the campaign interpretation in all three splits under each test. This is a small, selected two-choice comparison suggested by the initial results. Other functions of fá remain outside it. The 57 correct decisions do not give a probability that we have the right name. [An earlier discussion of H33042](https://www.sohu.com/a/715695425_121107011) also treats the group as an adversary. The incomplete parallel on [H33041](https://www.fdgwz.org.cn/Web/Show/2903) stays out of the strict comparison.

## Can the model infer a meaning it has never seen?

The general test hid the center sign and used six positions on either side. A shared neural network predicted one of 20 meaning groups plus an “other” option and, separately, a familiar substitute. Kin names, ritual terms and place names can be ambiguous. The group labels describe typical uses of known words. They are imperfect substitutes for fully translated passages.

We held out 40 complete target types in four folds, including their occurrences in surrounding text and matching catalogue forms. Known joins and shared plates stayed together. Objects with open signs were reserved. Training excluded matching masked windows. For a separate exact-word test, all 401 candidate words were available to the classifier as possible outputs, with test objects excluded.

| Question | First choice | Within three |
| --- | ---: | ---: |
| Meaning group for an individual hidden occurrence | 1,429 / 4,445 | 2,261 / 4,445 |
| Meaning group after combining contexts by hidden type | 21 / 40 | 31 / 40 |
| Secondary check with more repeated wording collapsed | 22 / 40 | 32 / 40 |
| Exact familiar word on a held-out object | 402 / 1,158 | 638 / 1,158 |

The first selected example alone gave 14 of 40 correct. Aggregation assigns at most one vote per object group and one per distinct grammatical setting. The secondary check collapses repeated introductions, dates, and similar negative formulas. These settings can still repeat the same historical event. For scoring, the model ranks the 20 named senses. Its “other” result can block a lead from the consistent group.

## Screening leads across bones

Of 1,535 usable open positions, 449 form labels yielded a grammatical setting. **153** had at least two settings on different object groups. We checked whether each leading sense survived removing any one example. We also required agreement under both grouping rules, two examples under each, and a stronger named sense than “other.” **15** candidate labels passed. On known controls, 12 of 40 passed the same exploratory filter and 10 of those 12 were correct. One pig term was assigned to the cattle group. A motion verb was predicted to be a command.

The screen ranks consistent candidates first, then the share of agreeing contexts, number of contexts and margin over the runner-up. It includes unresolved catalogue labels. Only four forms already screened for undeciphered status remain in the strict reader. The research priorities weigh the quality of the comparisons separately.

1. **H33042 and H33043** lead with the campaign-target interpretation.
2. **H32277 and H32278** still fit a stopping place. The two charges share one grammatical setting.
3. **H33348** could name a recipient of a burnt offering. The general model favored a natural power in two of three catalogue parallels, with direction a close second overall. It also called 39 of 85 other known terms after 于 (yú) natural powers. No particular deity is established. [Zhou Zhongbing compares the three inscriptions](https://www.sohu.com/a/381551647_488717).
4. **HD280** still lacks a second independently screened context for the proposed performance.

### Four catalogue checks

- **H6540, H6544 and H6535.** The model favors a named polity across two preceding verbs. The damaged H6539 parallel was excluded. A [Chinese Studies article](https://journals.ncl.edu.tw/files/current_chinese_studies/01_043_003_01_05.pdf#page=26) also pairs H6540 and H6539.
- **H32117, H33272, H33276 and H33293.** The four ritual passages prompted 岳 (yuè, mountain) as a familiar substitute. A power petitioned for crops or rain is a better working description. Only five of eleven distinct contexts for the wider label agreed. Compare [the alternative interpretations](https://www.fdgwz.org.cn/Web/Show/1090) and [the proposed link to grain worship](https://www.xianqin.org/paper/czm20130423_shi_yinxu_buci_xiong_ji.pdf#page=5).
- **H1464 and H6734.** The lexical predictor supplied 害 (hài, harm) twice. The hidden-type model missed all 12 known examples of harm before 王 (wáng, king). [A published transcription of H6734](https://chinese.nccu.edu.tw/upload/35/doc/24771/%E8%AA%AA%E6%AE%B7%E5%8D%9C%E8%BE%AD%E3%80%8C%E3%80%8D%E5%AD%97%E5%8F%8A%E5%85%B6%E7%9B%B8%E9%97%9C%E5%95%8F%E9%A1%8C.pdf#page=8) uses a different graph. The drafts retain the uncertainty.
- **HD295 and HD35.** The recorded catch may have drawn the model toward a hunting verb. [Shi Bing](https://www.fdgwz.org.cn/Web/Show/538) discusses these lines together. We withheld the proposed verb.

## Rubbing order

Six new networks used the two aligned scans, competing neighboring signs and extra training tasks for likely link starts and ends. A maximum-weight assignment selects paths with at most one predecessor and successor per sign. The rule selected on 48 calibration regions preserved the default Patch 7 links. Evaluation used projected catalogue order on the same 46 comparison regions as earlier trials. The results are exploratory.

| Path layer | Correct links | Proposed | Reference | F1 |
| --- | ---: | ---: | ---: | ---: |
| Patch 7 default | 233 | 290 | 311 | 77.54% |
| Patch 8 comparison | 235 | 294 | 311 | 77.69% |
| Patch 9 comparison | 235 | 293 | 311 | 77.81% |

Patch 9 retained the gain on H8154 and corrected the proposed link on H4087. It missed the Patch 8 recovery on H6661. The extra link on H10194 still conflicts with the reference. Both comparisons remain available. The new layer changes 39 regions across all partitions.

Nine provisional translations changed in Traditional Chinese, Mandarin pinyin and English. All 17,150 completeness ranks and verification levels were preserved. Pinyin describes the modern wording. No ancient pronunciation was assigned.

[← V5 Patch 8](V5-Patch-8.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 10 →](V5-Patch-10.md)
