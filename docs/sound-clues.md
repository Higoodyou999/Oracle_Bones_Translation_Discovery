# A sound clue still needs a reading

[Research](README.md) · [Notebook 33](../notebooks/33-sound-clues.ipynb) · [Results](../results/V6-sound-clues.json) · [Checks](../tools/sound_clues.py)

On H22996 the model chose both 牝 (*pìn*, female animal) and 牡 (*mǔ*, male animal) correctly. On H32205 all six networks replaced 牝 with 匕 (*bǐ*). The change in neighboring words matters even when the correct spelling remains available.

The task measures the choice of a **recorded spelling given a possible sound component**. The model can have seen that spelling on other bones. It receives a considerable advantage over a researcher examining an unidentified mark. No new translation qualified.

## Evidence and method

1. **Build the alternatives.** From a [pinned edition of the *Shuōwén Jiězì* data](https://github.com/shuowenjiezi/shuowen/tree/6553a350763ce4feca2c5d1cc2cad7e594dc2975), retain explicit descriptions with one semantic element matching the section heading and one sound element. The 9,833 entries yield 7,614 distinct headword–component pairs. Of 1,646 sound elements, 1,004 occur with multiple headwords. A later writing convention can suggest a comparison. It cannot establish a Shang reading. The 17 links also present as catalogue alternatives have no separately labelled comparison answers in the fitting sample.
2. **Separate sources.** Keep linked plates together. Exclude target images repeated exactly or under reflection between partitions. Use one position per recorded word per source group, capped at 216 for fitting and 123 for testing per word. Keep only usable reading order and context. Reserve the source groups containing unresolved positions for the application only. Score known controls from separate groups before testing unassigned marks. A direct intersection check found no shared group IDs between any two of the 3,974 fitting groups, 1,378 known-test groups and 1,326 groups covering 1,914 unassigned positions.
3. **Hide the answer.** Use up to eight positions on each side. Mask all candidate labels and linked variants in the visible context. Supply neither the image nor the family name to the neural encoders. When a word belongs to several sets, prefer the set with the most fitting alternatives, breaking ties deterministically.
4. **Fit six models locally on the GPU.** Two encoders each use ordinary sampling, frequency reweighting with exponent −0.62, and reweighting with an additional loss for the restricted choice. All use full and short context objectives, 18 epochs, 79 batches per epoch and 288 sampled positions per batch. The two architectures' scores are averaged within each treatment. The last treatment is primary by design. Fitting uses 18,274 positions, 3,974 source groups and 803 recorded labels.
5. **Keep the denominators visible.** Of 2,349 known test positions, 11 lack an available answer. The primary model gets 2,233 correct overall. Restricting to cases with an answer and at least two label types observed in both sets leaves 1,517. Removing identical masked passage or window repeats within a family and requiring two visible neighbors leaves 1,479 in 1,032 groups. This diagnostic uses the distribution of known test answers. Exact repeats are excluded here, though related formulas may remain.

## Held-source results

| Method | Correct out of 1,479 | Equal weight by spelling, then family | Rare, out of 80 |
| --- | ---: | ---: | ---: |
| Most frequent fitting label | 1,278 | 48.4% | 16 |
| Ordinary sampling | 1,385 | 65.9% | 42 |
| Rare-weighted sampling | 1,386 | 68.8% | 42 |
| Extra competition loss, primary | 1,385 | 61.9% | 37 |

The primary treatment gains 146 cases and loses 39 against frequency. The net difference is +7.23 percentage points. The 95% interval from 2,500 paired resamples of source groups runs from +5.43 to +9.11 points. There is no corresponding advantage over the simpler neural treatments. All outcomes are conditional on this archive, grouping and supplied choices.

- Of 1,208 cases where the component itself was recorded, 44 were changed incorrectly. Frequency made 25 such errors.
- Of 271 with a different recorded spelling, 221 were correct against 95 for frequency.
- Rare means seven or fewer fitting occurrences. The primary model misses 43 of 80 rare examples. Models sharing a source corpus can make the same mistake.

A separate joint image and text comparison gained seven correct responses on 304 held-out written subtypes, yet lost four on 472 rare examples. For broad categories near numbers, the model with parallel text scored 126/416 against 137/416 for the literal local text. H32171 shifts from a human category to a ritual category. The parallel model got only 2 of 37 nearby human examples right. Neither category establishes a reading.

## Eight apparent matches for 召

Of 1,914 unassigned positions, 377 had usable views and context. The two image views and the joint visual score agreed at 85. Eighteen supplied a competing family and 17 included the component as an option. Fourteen prompted a change. For eight, all six models favored the change. Every one involved 刀 (*dāo*) and 召 (*zhào*). Those eight source groups cover six immediate neighboring patterns. **All eight failed the image check.**

| Held control | Recorded | Primary choice |
| --- | --- | --- |
| H20349 | 刀 *dāo* | 召 *zhào* |
| H33028 | 召 *zhào* | 刀 *dāo* |
| H33029 | 召 *zhào* | 召 *zhào* |
| H33033 | 刀 *dāo* | 召 *zhào* |

Three controls occur before 方 (*fāng*). Such a context can involve a group designation and cannot establish the ordinary sense “to summon” in an unrelated passage. Only one control was correct. The archive reader retains the comparisons without raising translation scores.

## H10307 and an earlier proposal

The last item in the hunt tally fits an animal followed by the number one. The animal category persisted across four held-label splits and when either neighbor was hidden. The drawing favored 由 (*yóu*), the rubbing 龜 (*guī*) and the combined image score 缶 (*fǒu*). This position did not yield a common visual input for the sound test.

The later form 𪊨 combines 鹿 (*lù*, deer) and 旨 (*zhǐ*) as a sound element. The [Ministry of Education variants dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=52888&la=1) and [CUHK character database](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E9%BA%82) help check the later spelling 麂 (*jǐ*, muntjac). The specific identification already appears in [Fù Qiáng's 2017 discussion of H10307](https://www.fdgwz.org.cn/Web/Show/4187). His note 7 cites Chén Mèngjiā, *Yīnxū bǔcí zōngshù*, 1988 edition, p. 553. The page reference is reported through Fù. We found the prior discussion before designing the spelling experiment and excluded it from success counts.

A comparison with [the lower volume of *Yīnxū shūqì hòubiān*, scan 3, figure 4](https://upload.wikimedia.org/wikipedia/commons/3/32/SSID-13354373_%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%BE%8C%E7%B7%A8_%E5%8D%B7%E4%B8%8B.pdf#page=3) locates the mark with 150 matching points across the figure and five in the target area. The local reader shows the two images side by side. The earlier print helps verify the position. Counting it as another occurrence would double-count one bone.

## Print controls

The GPU search compared the same 1,868 research plates against two early volumes. The known-location samples are checks on the method, with the lower-volume controls drawn from earlier work. They do not measure the recall of the entire archive.

| Collection | Known locations found | Plates located | Local alignment checks passed |
| --- | ---: | ---: | ---: |
| [*Yīnqì yìcún* I](https://commons.wikimedia.org/wiki/File%3ASSID-13352925_%E6%AE%B7%E5%A5%91%E4%BD%9A%E5%AD%98_1.pdf) | 21/25 | 40 | 32/49 |
| [*Yīnxū shūqì hòubiān*, lower](https://commons.wikimedia.org/wiki/Category%3A%E6%AE%B7%E8%99%9B%E6%9B%B8%E5%A5%91%E5%BE%8C%E7%B7%A8) | 14/14 | 64 | 70/86 |

The 102 passing positions are checks on image placement. Identifying a word would require independently readable shapes, grammar across different bones, good behavior on comparable controls and a check for existing interpretations. This repository contains aggregate results and source references. Local images and model weights remain in the private archive.
