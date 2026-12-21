# V5 Patch 11 · A possible name and a test of the libation reading

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-11.json)

**H9055 plausibly names a person. H22698 describes an ancestral rite, but the evidence for a libation weakened.** Neither case has a verified new reading. The reader now lets you compare strokes on both the drawing and the rubbing.

## H9055 · Who is the subject?

A cautious interpretation asks whether someone would fail to bring something. The proposed role is 人名 (rén míng, a personal name). H9055 repeats the same question twice. We treated the two carvings as separate visual examples and one grammatical context.

- **Shape.** In 48 repeated comparisons, the first carving favored 行 (xíng) 45 times and the second 44 times. The same graph ranked first for 24 of 25 carvings under this provisional label. The classifier also applied that label to similar shapes. Only 83 of 126 known cases called xíng in the repeated test were correct.
- **Components.** The upper, lower and left regions each favored xíng in the first carving. The right favored 延 (yán). The second carving also had a different right-hand match. A follow-up count found a row with at least five separate stroke runs in the lower band of 12 of 25 drawings in this group, compared with 2 of 84 controls for xíng. We chose this check after noticing an extra bend. A variant, a different sign and drawing conventions remain possible.
- **Grammar.** H674 has a graph catalogued as xíng before 弗其以 (fú qí yǐ). H9025 uses 畢 (Bì) in that position. Three of four model splits favored a name in H9055. All four did so when we masked negation and qí. Among 20 known examples before fú qí, the model selected a name 18 times. Only 11 of those choices matched the assigned role. A title, group or pronoun remains possible.

A similar shape on H10403 appears in a hunt. The grammar models there favored an action. We did not give all 25 occurrences the same identity. Mandarin pinyin describes a modern comparison. It cannot recover the pronunciation of a Shang name.

## H22698 · Was wine poured?

The working interpretation concerns an ancestral observance by the king and the hope of avoiding harm. We removed a preference for a specific offering method.

The initial comparison ranked 祼 (guàn, ritual libation) fifth of ten. **None of 48 resampled reference sets selected it.** The most frequent match was 祭 (jì, sacrifice) in 29 sets. A second ritual graph led in 15, and 登 (dēng) led in four. The outline has a stacked center and a separate fork on the right. The nearest reference changed with the area being compared.

For a positive comparison, 43 of 48 sets recovered guàn on H30920. The [Chinese University of Hong Kong’s character entry](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%A5%BC) describes that example and discusses a vessel and ancestral tablet, with hands and droplets omitted in some forms. A missing detail alone cannot rule out the rite. We did not train on that commentary.

The grammar model favored a libation in three of four splits with the full wording. **All four chose another rite** after words associated with harm and fault were hidden. In known passages with 王賓 (wáng bīn) and a gap before 亡禍 (wú huò), it chose libation in 77 of 81 cases. Only 45 carried that label. The closing formula exerted a strong influence.

The wider label covers 39 examples. Several resemble different signs. A generic offering interpretation is more defensible here than an exact identification as either guàn or jì.

## What the tests measured

Two networks trained on 22,539 paired examples across 302 catalogue types on an RTX 5070 Ti. Inputs included the image, thinned strokes, endpoints and junctions. Training alternated the complete sign with overlapping upper, lower, left and right regions. Scoring gave the complete sign half the weight and the average across the four regions half. The regions are geometric comparisons. A stroke endpoint can also come from damage.

We withheld 20 complete types from visual training. Each of two ten-way comparisons had five known examples per type from 100 separate reference objects. The 1,800 test positions were on other objects. Joined fragments and shared plates were grouped. The two research groups stayed outside training and the reference gallery. We scored and recorded known results before applying each model to the target positions.

| Visual test | Correct | Total |
| --- | ---: | ---: |
| Whole sign alone | 1,598 | 1,800 |
| Whole sign plus regions | 1,601 | 1,800 |
| Name and action candidates with regions | 696 | 783 |
| Ritual candidates with regions | 905 | 1,017 |
| Most frequent choice after reference resampling | 1,647 | 1,800 |

The first two rows use the same network and differ in scoring. Adding regions gained three correct decisions overall and lost three in the ritual subset. The resampling check drew five references per type from a larger pool while excluding the object being judged. Its 48 comparisons reuse examples. They measure sensitivity to the reference set and are not independent votes or probabilities of decipherment.

For grammatical roles, the model held out whole target families and scored 1,768 of 3,841 masked examples correctly. For the single libation label, we held out objects and exact masked contexts while retaining other known examples of that label. The model classified 1,085 of 1,236 ritual slots correctly, compared with 1,064 for always choosing another rite. These labels are proxies for function and can be ambiguous. We kept comparisons of shape and grammar separate so conflicting evidence remains visible.

## Rubbing order

The link models added local ink density, stroke transitions, distance and direction along a path. Eight GPU networks learned from 34,328 candidate links on 255 training plates. We selected a rule on 48 calibration regions. The 46 comparison regions have been reused across patches. Projected catalogue order supplies the reference.

| Layer | Correct | Proposed | Reference |
| --- | ---: | ---: | ---: |
| Patch 7 default | 233 | 290 | 311 |
| Patch 10 conservative | 234 | 291 | 311 |
| Patch 11 raw | 236 | 294 | 311 |
| Patch 11 with existing paths kept separate | 236 | 293 | 311 |

The raw model gained links on H4087, H20208 and H542 over Patch 7. It also joined two paths on H4087 incorrectly. We then preserved Patch 10 links and prohibited connections between already established paths. That removed the wrong bridge on this comparison. **The rule was introduced after inspecting the error.** It needs a fresh test and remains an optional layer. There are 73 changed overlays across all partitions.

## Reader changes

Eight provisional translations changed in Traditional Chinese, Mandarin pinyin and English. H9055 remains third in the 15-lead review. H22698 moves from fourth to sixth and is listed by ritual function only. No change was made to the strict list of four unresolved forms, the original catalogue, the 17,150 passage completeness ranks or their verification levels.

[← V5 Patch 10](V5-Patch-10.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 12 →](V5-Patch-12.md)
