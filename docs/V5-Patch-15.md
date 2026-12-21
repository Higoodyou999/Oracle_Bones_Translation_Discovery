# V5 Patch 15 · Five lookalikes and the reading of H22698

[← Patch Notes](../CHANGELOG.md) · [Research guide](README.md) · [Study data](../results/V5-Patch-15.json)

**H22698 likely concerns an ancestral rite. The precise word remains open.** All five runs ranked 祭 (jì, to make a sacrificial offering) first among ten familiar signs. Only one accepted the reading after both checks. H22698 moved from third to fourth in the research ranking. Its catalogue entry stays open.

## What changed?

In a question dated Bǐngshēn, Lǚ asks whether the king’s rite for an ancestor would pass without harm. The working interpretation ends there. A reading as jì would connect the form to a known word. The archive has yet to rule out another ritual term.

| Check on H22698 | Runs out of five |
| --- | ---: |
| Ranked jì first | 5 |
| Passed the calibrated model score | 2 |
| Had enough visual support from known jì examples | 4 |
| Passed both in the same run | 1 |

One run passed the model score but lacked visual support. Three passed the visual check alone. Four passes out of five are required for a strong flag. The runs share training examples. These counts cannot be interpreted as probabilities.

The prior model accepted H22698 in four of five runs under a different rule. The new result was one of five both before and after the five difficult examples entered the fit. The change cannot be attributed solely to learning those examples. H22706, H23038 and H4104 received zero accepted votes for jì.

## How the five earlier errors behaved

The first test excluded the five objects from fitting and calibration while allowing examples of the same written signs on other bones. All five were rejected as jì. The harder test removed an entire competing sign type and every associated object each time.

| Earlier false positive | Patch 14 votes with its type hidden | Patch 15 votes with its type hidden |
| --- | ---: | ---: |
| H25246 | 4 | 0 |
| H25140 | 5 | 0 |
| H25355 | 5 | 2 |
| H22818 | 5 | 4 |
| H35474 | 5 | 0 |

**H22818 is the remaining false positive.** Across all nine withheld competing types, strong false calls fell from 5 to 1 among 1,016 positions. These are previously examined challenge cases. They helped motivate the new model, so even the held-out result is a regression test.

The separate visual check alone would have reduced the original five errors to two and cut correct calls from 43 to 42. The new classifier combines evidence from drawings, rubbings and masked context. It gives eligible hard negatives four times the ordinary training weight. A second check compares each crop with its three closest known jì examples. Its cutoff comes from the lower tenth percentile of within-label similarity, leaving each reference out of its own comparison.

## What did the stricter decision cost?

| Test | Correct jì calls | False jì calls |
| --- | ---: | ---: |
| Patch 14, held objects with familiar labels | 43 / 51 | 0 / 1,016 |
| Patch 15, held objects with familiar labels | 41 / 51 | 0 / 1,016 |
| Additional objects outside the visual benchmark | 7 / 9 | 0 / 185 |

The additional 194 positions came from 163 objects separate from the visual training, comparison, reference and target objects. Only nine carried a known jì label. In the withheld-type tests the same nine examples were checked repeatedly. Depending on which competing label was hidden, the model retained five to seven of the nine. The test with H25246’s sign type hidden retained five. The lower false-positive count comes with real missed readings.

In a diagnostic exchange of wording, the first-choice label followed the image in both directions in all five runs. H22698 still favored jì with H25246’s wording, and the H25246 image still favored its own sign with H22698’s wording. These pairings were synthetic and did not enter the reader as historical text.

The RTX 5070 Ti ran training. Control scores, thresholds and model files were recorded before retesting the forked signs. The reader provides the previous interpretation, the five score and shape checks, and the drawings and rubbings for each comparison.

## Rubbing order

Ten models reviewed proposed changes to the earlier paths, with one fifth of the training object groups omitted per model. The rule selected on 48 calibration regions was conservative. It kept reroutes with strong support and withheld proposed extensions.

| Optional layer on the same 46 comparison regions | Correct links | Proposed links | F1 against 311 reference links |
| --- | ---: | ---: | ---: |
| Patch 14 | 238 | 295 | 78.55% |
| Patch 15 | 238 | 293 | 78.81% |

The check retained the corrections on H11885 and H35636 while withholding unsupported links on H5756 and H10194. It also dropped three correct additions on calibration regions. The comparison regions have been examined previously, and the stricter layer remains optional.

## Daily recap · 20 December 2026

- **Verification.** Added five evidence levels and separated catalogue omissions from genuinely unresolved signs. The review of 66 suggestions found 33 supported, 24 partly supported, three contradicted and six without a secure match.
- **Translation and archive.** Revisited 1,998 passages with generic interpretations. Added 717 historical plates and 11 photographs, consolidated duplicate images and matched 622 regions. The 19 possible geographic groups remain on hold.
- **Names.** H9051 and H9037 share two constructions. No date, title or independent event on those records establishes the same person.
- **Ritual signs.** Compared 39 positions, separated four forked examples for review and narrowed the jì hypothesis to H22698. The HTML reader now uses the broader ritual interpretation at that position. The 17,150 passage ranks, source readings and verification levels are intact.

**What would move this forward?** A clear example of the same form in a different grammatical setting could help distinguish jì from its closest alternatives. Independent evidence linking the form to that specific rite is still needed. No new word was verified today.

[← V5 Patch 14](V5-Patch-14.md) · [All V5 patches](patch-guide.md#v5) · [V5 Patch 16 →](V5-Patch-16.md)
