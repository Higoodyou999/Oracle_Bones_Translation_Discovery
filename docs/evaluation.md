# Methods and evaluation through V3 Patch 5

[Overview](../README.md) · [Version history](../CHANGELOG.md) · [Aggregate results](../results/summary.json) · [Source files and verification](sources.md)

The project measures three distinct tasks. A sign can be placed in the right sequence, assigned the wrong reading and still have a plausible contextual gloss. Each test below supplies different information.

## Recent comparisons

The [V3 Patch 5 offering experiment](V3-Patch-5.md) reports familiar and unfamiliar vocabulary, role precision, numeral removal and order sensitivity. The [V3 Patch 4 study](V3-Patch-4.md) tests recurring forms on different objects. Both build on the V3 Patch 3 methods below. The repeated 994-object benchmark is useful for tracking regressions. Repeated inspection limits its value as a fresh test of generalization.

V3 Patch 5 gives no ranking bonus for a published gloss. Where a boar candidate conflicts with a sow reading, its model component is cancelled. The old candidate, original score and prior translation remain available for review. Six proposal scores changed and 84 moved. The separate ranking of 17,150 passages keeps its existing formula.

## 1. Reading order from whole images

The image benchmark uses 10,077 archive objects, with 8,084 for fitting, 999 for validation and 994 for testing. Different views of an object stay together. Of the test rubbings, 412 contain multiple passages and 987 have scorable reference links. This benchmark has been consulted repeatedly during development. The results describe internal progress on this collection.

V3 Patch 3 compares rubbing predictions with automatic paths from the drawing and from the paired view. A pair of detection boxes must be mutual best overlaps with intersection over union of at least 0.32 to transfer path information. Three link classifiers trained for 15 epochs each on an NVIDIA GeForce RTX 5070 Ti, with 548,529 training pairs and 67,292 validation pairs. A second check examines the paths on both sides of proposed edits.

| Measure | V3 Patch 2 | V3 Patch 3 |
| --- | ---: | ---: |
| Correct consecutive links out of 7,045 | 4,724 | 4,739 |
| Unnecessary splits among 5,227 placed neighbors | 245 | 227 |
| Direct links crossing passages | 92 | 92 |
| Completely ordered passages out of 1,569 | 591 | 596 |
| Completely ordered pages out of 994 | 273 | 275 |
| Correct links on multi-passage pages out of 4,428 | 2,843 | 2,853 |
| Splits on multi-passage pages | 164 | 153 |
| Completely ordered multi-passage pages out of 412 | 49 | 49 |
| Correct sign readings out of 8,903 known signs | 6,478 | 6,481 |
| Correct faint sign readings out of 2,288 | 1,672 | 1,672 |

**A rejected trial.** The first drawing-assisted version reduced splits to 221 but increased crossings to 103. The selected version reunited 21 split neighbors and introduced three splits. It corrected one crossing on H16860 and introduced one on H12936. The same test set informed the decision to revisit the rule. A separate collection is needed to measure generalization.

**How to read the [CSV](../results/reading-order.csv).** A link is a directed connection between neighboring signs. A split occurs when both reference neighbors were placed but assigned to separate paths. A crossing joins signs from different reference passages. Changes in detection and placement affect the number of scorable pairs. V2 Patch 9 through V3 Patch 3 share the same 5,227 placed neighbors.

| Columns | Unit |
| --- | --- |
| `hit_links`, `true_links` | Correct direct links and total reference links |
| `splits`, `placed_neighbors` | Split pairs and reference neighbors placed on main paths |
| `cross_edges` | Direct cross-passage links |
| `exact`, `sequences` | Fully ordered passages and scorable passages |
| `exact_page` | Pages with all passage paths correct |
| `multi_hit_links` | Correct direct links on multi-passage pages |

## 2. Recognizing a known sign with supplied context

In a separate test, V3 Patch 1 received a known bounding box and the surrounding catalogue signs while the target label was hidden. Of 8,398 targets, 97 lay outside the vocabulary. The model selected the reference class first for 7,881 of the 8,301 in-vocabulary targets and within the first three for 8,157. Supplying the box and surrounding transcription makes this task easier than reading a whole rubbing.

## 3. Inferring meaning without the sign

Eight context networks trained for 12 epochs each. Three used all eligible training types. Five withheld rotating sets of normalized written types and also masked them when they appeared as neighbors. Each network read up to ten positions on each side of the hidden center with a gated recurrent unit. The context model received no target image, spelling or translation.

The targets are 61 glossary families and a separate animal-use task. The labels simplify words that can serve multiple historical functions. The animal-use training labels came from nearby ritual, hunting and counting cues. Known tests ran before inference on the unresolved positions.

| Narrower glossary family | Correct | Rate |
| --- | ---: | ---: |
| Known sign types allowed, broad category supplied | 5,126 / 6,003 | 85.4% |
| Sign type withheld, broad category supplied | 2,040 / 6,001 | 34.0% |
| Sign type withheld, broad category inferred | 1,600 / 6,001 | 26.7% |

The first two rows require at least two surviving context signs. Always choosing the most common family within the supplied category gave 2,807 and 941 matches respectively. The final row uses V3 Patch 2 category predictions as inputs to V3 Patch 3 and is the closest of these checks to the intended use.

### What survives a stricter review

The stricter diagnostic required the independently predicted local category to agree with the pooled prediction. The reader can also display weaker analogies supported by parallel wording or repeated forms. The following counts are for selected subsets of known signs.

- **Calendar positions.** The model correctly distinguished a stem or branch in 1,262 of 1,278 retained cases. The test checked the family, leaving the exact day unresolved.
- **Other wording comparisons.** Only 43 of 250 matched the narrower reference label. These comparisons remain visible for investigation.
- **Animal uses.** With the animal category supplied and the sign type withheld, 49 of 56 selected cases matched the working interpretations. Without that hint and under strict review, only two uses were proposed. Both matched, and 54 received no suggestion. The 56 examples were selected before training and lack independent expert adjudication.

### How rankings change

The reader ranks 196 proposals separately from 17,150 catalogue passages. A calendar candidate can gain or lose one point when the adjacent sign makes a compatible or conflicting cycle pair. An alternative outside the cycle receives no adjustment from that check. Conditional animal uses and weak wording comparisons receive no additional points.

V3 Patch 3 changed five proposal scores, three from compatible date pairs and two from rubbing evidence. This moved 36 proposal ranks. Across all passages, 34 scores rose and 10 fell, shifting 6,771 ranks. Ties and nearby score changes can move an entry even if its own evidence is unchanged. The rank is a review priority, not a probability of correct translation.
