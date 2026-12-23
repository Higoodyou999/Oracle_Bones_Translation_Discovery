# Two forms beside the king

[Patch Notes](../CHANGELOG.md) · [Notebook 08](../notebooks/08-variant-pairs.ipynb) · [Pair measurements](../results/V5-Patch-65.json) · [Context measurements](../results/V5-Patch-65-context.json)

On several bones, an open sign occurs between 王 (*wáng*, king) and 叀吉 (*huì jí*). The last sign 吉 (*jí*) commonly marks a favorable outcome. The diamond in 王◇叀吉 marks the position under investigation. It carries no proposed sound.

**We can locate a recurring position. Its reading is still open.** One of the strongest visual candidates scores poorly on the surrounding words. The best contextual candidate looks very different. We kept the original forms and passage rankings.

## From 17 marks to seven families

We grouped records of related fragments, editions and views before counting. A rubbing, drawing and photograph of the same inscription provide three ways to check the strokes. The object gets one vote.

| Material | Positions | Distinct family groups |
| --- | ---: | ---: |
| Form A | 6 | 5 |
| Form B | 11 | 9 |
| Both forms combined | 17 | 13 |
| Exact four-position frame | 9 | 7 |

One family appears on both sides. Setting it aside leaves four families for A and eight for B. Only two on one side and four on the other have the full frame. Of the three strongest pairings across the two forms, only one has the complete phrase on both sides. A comparison restricted to the phrase cannot supply three disjoint pairings.

H30528 is a useful warning. One mark carries an existing label for 不 (*bù*, negation), but its shape differs from other marks with that label on the same plate. We preserved the catalogue entry and excluded that occurrence from fitting and queries. Removing the whole family is a separate sensitivity check.

## Test on known signs

We held 54 character labels apart from fitting and used family boundaries to separate fitting, comparison and query objects within each experiment. The first gallery contained 99 labels. The expanded gallery contained 248, with 12 to 24 reference families per label. Its larger footprint left fewer families for fitting. Each model used three independent initializations, with 12 epochs per training run.

The first test asks whether two written forms share a catalogue label. It uses a score weighted 75% toward shape and 25% toward context. It looks for three strong links on disjoint families. The second searches labelled reference images for a particular word. A first-place guess can fail the stricter publication rule.

| Panel | Pairs compared | Equal labels | Correct pairs among proposals | Correct first word | Correct in first three |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial gallery | 2,040 | 26 | 12 / 12 | 39 / 60 | 48 / 60 |
| Expanded gallery, same queries | 2,040 | 26 | 12 / 12 | 44 / 60 | 53 / 60 |
| Expanded gallery, 657 additional families | 2,240 | 26 | 10 / 12 | 58 / 68 | 67 / 68 |

The gain on the first 60 forms came from labels that were missing from the smaller gallery. Among the 48 forms covered by both, five answers improved and five got worse. In the additional panel no first-place word passed the full publication rule. The additional families are new to this comparison. Some may have been used in older projects.

### Two errors that survived ordinary checks

The two false pairs were 戌 (*xū*) with 戊 (*wù*), and 禱 (*dǎo*, pray) with 來 (*lái*, come). Both outscored the proposed pair beside 王. Each still matched after we removed any one supporting family.

We reproduced all 4,766 comparable scores, then tried a harder check. We withheld all six families behind the three strongest links at once and compared each side again with every remaining alternative. Both errors lost their mutual first place. Of the ten correct matches, six retained it, one lost it and three lacked enough evidence for a retest. Both open pairs also had too few reserve families. This diagnostic was designed after the errors were known. It needs an independent test before use as a rule.

## Restoring nearby words

The first language experiment hid all 54 test labels wherever they appeared. This also hid 王, 叀 and 吉 in the phrase of interest. We reran the language comparison twice with matched initializations and unchanged image scores, once under the original masking scheme and once restoring 48 words as neighbors. The target and its repetitions stayed hidden. We checked the input sequence at all nine full-frame positions.

| Reused panel | Grammar alone, masked | Grammar alone, visible | Combined, masked | Combined, visible |
| --- | ---: | ---: | ---: | ---: |
| Development, 30 forms | 7 | 3 | 20 | 20 |
| Main, 60 forms | 7 | 10 | 44 | 45 |
| Additional, 68 forms | 9 | 14 | 60 | 60 |

These are correct first choices. Compare the two columns for each method within this diagnostic. The fresh language runs differ from the original gallery experiment. The repeated panels do not constitute another unseen test.

| Candidate | Shape rank | Grammar rank with neighbors visible | Families placing it in both top threes |
| --- | ---: | ---: | ---: |
| 亦 (*yì*, also) | 1 | 128 | 0 / 13 |
| 舞 (*wǔ*, dance) | 2 | 36 | 0 / 13 |
| 夢 (*mèng*, dream) | 96 | 1 | 0 / 13 |

The pooled view asks what would happen if both forms wrote one word. It does not establish that assumption. In particular, a model can rank a familiar expression after 王 highly even when the strokes are wrong.

## Evidence still needed

A proposed word requires at least eight usable family groups, at least three contexts, agreement in the top three on at least two thirds of the families and a stable result when each family is removed. No proposal met these conditions. Even passing would justify review. Establishing a decipherment requires further independent evidence.

The next useful evidence is a parallel on another family with legible strokes and a different surrounding phrase. The [source register](sources.md) explains which additional photographs and rubbings can help inspect a sign and which inputs are excluded from training.
