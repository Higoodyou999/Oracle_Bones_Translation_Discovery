# V5 Patch 8 · Who received the offering on H33348?

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-8.json)

**The leading interpretation is 受祭者 (shòu jì zhě), the recipient of an offering.** A ritual location, 祭祀地點 (jì sì dì diǎn), remains plausible. The model often mistakes ritual places for recipients. The gap stays open.

A cautious reading is “On Xīnsì day, should a burnt offering be made? The gap may name the recipient or indicate where the rite should take place.” The Mandarin glosses describe the hypotheses. The missing sign has no assigned pronunciation.

## What the grammar test measured

The expression after 于 (yú) can identify a place or the target of an act. [Qiu Xigui discusses these uses](https://www.fdgwz.org.cn/Web/Show/1227). The model saw up to six preceding and five following signs as grammatical cues. We hid the target expression, including compound ancestor names and associated day stems. A place and a recipient were the only two choices.

Four splits held out entire sign families. We grouped known joins and shared plates, excluded candidate objects and removed matching masked wording from training. Each split combined a linear model with three small neural models on an RTX 5070 Ti. We saved blind decisions and model hashes before scoring known cases. We scored candidates only after that check. The known labels use reviewed site terms, kin titles and divine names as proxies. Some of these expressions admit more than one function.

| Held-out examples | Places correct | Recipients correct | Balanced accuracy |
| --- | ---: | ---: | ---: |
| All 469 examples across 416 object groups and 21 families | 39 / 70 | 337 / 399 | 70.1% |
| With a ritual cue | 1 / 8 | 263 / 276 | 53.9% |
| Remaining contexts | 38 / 62 | 74 / 123 | 60.7% |

Balanced accuracy gives the two roles equal weight. Overall the model got 376 of 469 right. Always guessing recipient gets 399 right, illustrating the imbalance. Only eight place examples carried a ritual cue, so this study gives weak evidence for resolving a ritual case. We also ran variants excluding ambiguous site anchors, restricting training to ritual contexts and excluding matching grammatical patterns.

## Three catalogue parallels

A score of 0 favors a place and 1 favors a recipient. These scores measure model preference. They do not estimate the chance that a translation is correct.

| Bone | Mean score | Range across splits | Interpretation |
| --- | ---: | ---: | --- |
| H33348 | 0.756 | 0.374–0.989 | Recipient favored in the burnt offering |
| H30681 | 0.669 | 0.303–0.987 | Recipient favored in another offering |
| H30178 | 0.316 | 0.046–0.962 | Place favored in a rain context |

All three ranges cross 0.5. Only H33348 passed the separate image screen. Assigning the other two to the same form remains provisional. Their agreement cannot establish a reading.

The last two signs matter. Keeping 即尞 (jí liáo) yields 0.756. Hiding the ending yields 0.415, switching the preference to a place. Reversing it to 尞即 (liáo jí) yields 0.971. The reader retains the archive order. In a separate literature check, [Zhou Zhongbing groups these forms as a ritual recipient](https://www.sohu.com/a/381551647_488717) and prints the ending in the reverse order. That provides a scholarly argument for the role. It does not identify the name or resolve the ordering dispute.

## Looking for new signs

We screened 83 positions after yú with 49 catalogue labels. The local comparison view shows all 306 occurrences of those labels across 261 catalogue records, including examples outside the model’s scope. We kept three new leads in catalogue review. A repeated label can cover variants, different uses or a catalogue error. No form gained a verified reading.

1. **H8246 and H8249 · a possible destination.** Positive and negative charges use 往于 (wǎng yú, “go to”) and 勿往于 (wù wǎng yú, “do not go to”). H8247 and H8248 show similar wording with less certain shapes. All four favor a place. Hiding the motion verb on H8246 changes the score from 0.062 to 0.825. The model recognized eight of 11 known places in that construction but also misread all three named ancestors as places. The four passages may repeat one event. Three more examples on [HD178 use different wording](https://fdgwz.org.cn/Web/Show/314), and H24419 lacks readable neighbors. A destination fits these travel questions. The place name and the status of the sign remain open. [Yu Suisheng examines the range of uses](https://wxs.swu.edu.cn/info/1024/1415.htm). [HUST-OBC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11379903/) provides an image comparison.
2. **H14349 and H14348 · a group receiving a rite.** The gap may modify 示 (shì). The classifier scores the phrase as a whole and cannot define the modifier. [Tsai Che-mao, example 30](https://www11.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=15) already discusses a group reading.
3. **HD291, HD280 and HD220 · the person praying.** The parallel 子祝 (zǐ zhù) suggests an actor before 祝 (zhù, “pray”). A separate classifier recovered the expected category on 1,122 of 2,114 withheld examples, 12 of 26 before this verb and zero of eight in the local Huayuanzhuang subset. We withheld its guesses. The local drafts describe a possibility from parallel wording and commentary. See [Schwartz on HYZ 291.4](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=294) and [the Palace Museum discussion](https://www.dpm.org.cn/Uploads/pdf/5004/T00035_00.pdf#page=1). This gap on HD280 differs from the earlier dance candidate.

## Reading order on paired rubbings

We compared predicted directed links with projected catalogue links. These are reference alignments. A misplaced projection can count against a good link. We used the same 46 held-out regions in several trials, so the changes are exploratory.

| Trial | Correct | Proposed | Reference | Decision |
| --- | ---: | ---: | ---: | --- |
| Patch 7 | 233 | 290 | 311 | Default |
| Additional training on other bones | 232 | 287 | 311 | Rejected after losing a link on H12968 |
| Lower-score endpoints | 233 | 290 | 311 | No improvement |
| Paired detector views | 235 | 294 | 311 | Optional comparison |

The paired model uses detector boxes from another aligned scan to extend existing paths at their ends. It preserves every earlier link. For this exploratory trial we relaxed the required precision for additions on 48 calibration regions from 75% to 60%. At a cutoff of 0.56, three of five additions matched there.

On the held-out comparison, the model recovered links on H6661 and H8154. Additions on H4087 and H10194 disagreed with the reference. Recall rose from 74.9% to 75.6%, precision fell from 80.3% to 79.9%, and F1 edged up from 77.5% to 77.7%. The gallery offers 45 changed overlays across all partitions. Gold marks proposed links. The default path stays unchanged.

## Reader and rankings

H32277 and H32278 now lead the four research priorities as a possible stopping place. That pair repeats one short formula. H33348 moves to second because the focused test exposed the model’s bias. H33042 and HD280 remain third and fourth. These are priorities for investigation.

Eleven provisional passages have revised Traditional Chinese, Mandarin pinyin and English. All 17,150 passage completeness scores, ranks and verification levels remain unchanged. The next useful tests are independent ritual-place controls and unrelated contexts for the possible destination.

[← V5 Patch 7](V5-Patch-7.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 9 →](V5-Patch-9.md)
