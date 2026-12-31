# Repeated contexts and rare words

[Notebook 70](../notebooks/70-across-bones.ipynb) · [Counts](../results/across-bones.json) · [Paired outcomes](../results/across-bones.csv) · [Checks](../tools/across_bones.py)

A model that sees the same few verbs often can prefer a familiar answer even when a less common word fits. We kept the original context networks fixed and trained one scoring rule per sampling schedule. The balanced schedule sampled word types equally. The frequency schedule sampled examples equally.

![Measured rare-word recovery](../results/across-bones.svg)

## What changed

The original masked models used 19,522 positions on 3,390 groups. A direct model and one generalizing dates, numerals and kin labels were each fitted with three seeds. Another arm excluded the 60 comparison words as prediction targets. It could still see them as neighbours and receive references after fitting. It did not enter the new scoring rule.

The additional rule used 8,987 eligible masks from 1,420 other groups. A two-layer network scored each candidate with the same parameters. Its 36 inputs included prior scores, variation across runs, candidate prevalence and smoothed ratios for observed neighbouring tokens, pairs and roles. No label ID or object key entered the rule. The two schedules used the same masks and three initializations each. The rest of development set the cutoffs. The local experiments include 66 GPU fits across component, image retrieval and language studies.

The strongest result came with **eight distinct settings**. The main test among all 445 labels went from 1,612 to 1,914 correct out of 2,665 trials. Of 181 rare trials, the earlier method recovered 18, the balanced method 75 and the frequency method 12. Thirty-eight rare labels improved and 54 were unchanged. Removing any one rare label left an improvement of 28.7 to 32.4 percentage points. This range describes dependence on individual labels.

The first benchmark had been inspected in aggregate before the rule was designed. A separate check used groups entirely excluded from language training, calibration and model selection. The images had appeared in earlier visual checks. Fifty-nine of 61 reserved groups yielded usable text. On 88 rare singletons the balanced rule gained eleven correct answers and lost one, moving from 18 to 28. There were no eight-setting rare trials here. On all 18 available eight-setting trials, it fell from 16 to 15 correct.

## Costs and limitations

- The frequency model recovers 8,260 of 24,247 individual masks in the full vocabulary. The balanced model recovers 6,456. Improving rare-word recognition costs performance on familiar individual words.
- Within a trial, each context comes from a different linked object and a distinct normalized setting. Each trial size reuses some of the same source rows as other sizes. Do not sum the panels.
- Grouping hidden signs by their true label gives the model an advantage. An unresolved catalogue code can mix several identities. Labels rare in training may have several test settings, so the many-context result does not describe an isolated occurrence.
- The 60-choice result of 8 of 13 rare trials covers **six words**. The broader menu includes 92 rare words with eight-setting tests. Menu-dependent results should keep their own denominators.
- The review rule requires agreement across seeds, agreement against the broader menu and stability when removing a context. The margin must exceed the 99th percentile of wrong leads in calibration. At seven settings an outside word still passed once in 2,265 trials. At eight settings 41 of 733 available answers passed, with no incorrect passes, no outside passes in 1,951 and no false passes in 733 removals. Counts this small cannot certify future readings.

## New words

**Confirmed translations** · None. The ranking orders candidates to examine. No proposed word was inserted in a translation.

**Unverified comparison** · On H32673 the proposed 歲 (*suì*) denotes an offering of livestock, 祭牲 (*jì shēng*), in the comparison being tested. 禱 (*dǎo*, petition) and 尞 (*liáo*, compare 燎祭 *liáo jì*, a burnt offering) follow in the short list. The full menu instead puts 用 (*yòng*, use) second. The balanced rule places 歲 first on four of seven individual contexts and retains the pooled leader in seven of seven removals. Its lead of 1.624 falls short of 2.954. The specialist also rejects all nine disputed forms. See the [earlier shape study](shape-controls.md).

**Earlier work** · The comparison with 歲 and the descriptive name 木丁 (*mù dīng*) predate the experiment. See [the discussion on printed page 44](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=46). The model comparisons were made with local hidden signs. Literature checks separate an existing idea from a possible discovery.

**Corrections** · The early impression on H34622, 前 4.16.3 (*Qián*), is another view of an indexed object. Its date differs from H32742, but the normalized wording around the libation and livestock count repeats. It adds no independent context. Two apparent matches of a different fish-like sign belonged to fragments of one object. [The published join and discussion](https://www1.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=9) prevent double counting.

**Missing answers** · On another group of four rain contexts, the model consistently preferred 冓 (*gòu*) in the short list. The 445-label comparison ranked 延 (*yán*, extend) second but lacked 卣 (*yǒu*). [A discussion of Shang weather terms](https://case.ntu.edu.tw/blog/?p=42796) already describes 卣雨 (*yǒu yǔ*) as prolonged rain. A repeated answer is a weak safeguard when the relevant word cannot be chosen at all.

## Image checks

The search combined 46,310 existing regions and 27,761 added regions across 1,920 populated sheets. It also evaluated 43,231 pairs of neighbouring detections. On 17 possible natural splits, joining the regions recovered seven correct answers and lost one. No pair passed on 247 known separate neighbours. No automatic merges were applied.

The whole-sign test withheld the 32 target identities during training, then introduced a reference gallery. Matching to paired examples recovered 5,072 of 6,407 known targets. Rubbing-only training recovered 4,706. On 137 known targets in early prints the corresponding results were 107 and 101. Missed detections count as failures. None of those 137 was a known 歲. Old impressions are checks on source transfer and do not supply more independent bones.

## Reproduction

Run these commands from the repository root with Python 3.10 or newer. The tool reads the two public tables and recomputes gains, losses, exclusions and the chart with the standard library. The notebook is saved with all eight code cells executed. The public records do not contain training images, full transcriptions or private model files.

```sh
python tools/across_bones.py
python tools/across_bones.py --sample separate --settings 1
python tools/across_bones.py --settings 8 --menu 60 --rarity rare
python -m unittest discover -s tools -p "test_across_bones.py"
python tools/check.py
```

Use `--render` to regenerate only the SVG from the paired data. To inspect a different group, set the sample, settings, menu and rarity arguments. Empty groups report no eligible trials.

Each CSV row records a pattern shared by a count of anonymous labels in one evaluation panel. The eight final columns count trials per label with each pattern of correct methods. Their order follows the binary indicators for earlier, balanced and frequency-weighted models. The labels multiplier applies to all eight counts. The JSON includes independent totals, top-five counts, omission checks, visual diagnostics and a digest of the paired table. Only first-choice paired outcomes can be reconstructed from the CSV. The remaining measurements are checked for consistency. The signed image evidence and training reruns remain in the local archive.
