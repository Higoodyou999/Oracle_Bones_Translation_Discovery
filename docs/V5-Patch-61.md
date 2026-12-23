[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-61.json)

# V5.10.2 · A recurring shape inside an enclosure

**The inner shape resembles 酉 (*yǒu*) in three drawings, but only one independent rubbing agrees.** The whole-sign model favoured 牢 (*láo*) in all three families. We kept the discrepancy as a visual clue. Neither an exact reading nor a meaning has been established.

## Repeated forms across bones

We tested known signs first. Each family contributed at most one example of a given form, so additional views could not multiply its votes. Among 322 recurring known forms, images alone recovered 303, language alone recovered 121 and the combined model recovered 301. On 80 ordinary word forms, images recovered 72 and the combined model recovered 71. All three methods missed the two recurring forms absent from training.

The search covered 1,914 unmapped positions. We found 114 forms in at least three families with at least one occurrence in the longer material. Only 13 had eligible longer examples in three or more families.

## Testing the inside of a sign

An early selection rule could admit blank or partial labels. We discarded that trial before scoring held-out signs. The corrected model trained on 5,312 examples of 34 single characters. We then tested whether it could also recognise the expected part inside six types of compound sign.

| Held-out task | Examples | First choice matched | Match in first three |
| --- | --- | --- | --- |
| Single characters | 1,745 | 1,666 | 1,735 |
| Expected parts of compound signs | 213 | 107 | 163 |

The second row uses proposed component labels. Individual spellings can vary. Among 99 known examples of 牢 (*láo*), the first choice was 牛 (*niú*) in 54, 羊 (*yáng*) in 36 and 酉 (*yǒu*) in zero. All five examples of 奠 (*diàn*) returned 酉. That comparison is too small to identify the unknown sign.

## Comparing the three families

We tested five slightly different crop windows. The table reports the leading shape in each view. H15821 and H15822 belong to one family.

| Family | Drawing | Rubbing |
| --- | --- | --- |
| H471 | 酉 (*yǒu*) | 网 (*wǎng*) |
| H15821 + H15822 | 酉 (*yǒu*) | 受 (*shòu*) on H15821 and 辛 (*xīn*) on H15822 |
| H15823 | 酉 (*yǒu*) | 酉 (*yǒu*) |

Only H15823 agrees across both views. A reading connected to wine or ritual would require independent evidence from the wording and additional rubbings. No new word was promoted.

## Reader and research notes

The six reader tabs are **New words**, **Reader**, **Rankings**, **Dictionary**, **Progress** and **Patch notes**. Candidate characters and passage translations have separate rankings. The [four research notebooks](../notebooks/README.md) cover archive preparation, reading order, longer context and character evidence.
