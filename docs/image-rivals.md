# The image below the box

[Notebook 46](../notebooks/46-image-rivals.ipynb) · [Measurements](../results/V6-image-rivals.json) · [Check the totals](../tools/image_rivals.py) · [Patch notes](../CHANGELOG.md)

**H32673 remains open.** Seven of eight related image searches put 暮 (*mù*, dusk) first. The closest comparison on H32673 ends at a broken edge, exactly where a further mark is visible on another example. A larger catalogue and better checks for familiar signs still leave this reading unresolved.

## Three different questions about one gap

The passage on H32673 mentions 父丁 (*Fù Dīng*, Father Ding). The disputed sign sits between 佑 (*yòu*) and 于 (*yú*). The catalogue, a visual comparison and a proposed modern translation have different evidential roles.

| Evidence | Observation | Limit |
| --- | --- | --- |
| Earlier combined model | 告 (*gào*, announce) placed first among 374 spellings. | Removing a close text parallel moved it to eleventh. |
| Wider image search | 暮 (*mù*, dusk) placed first among 972 spellings in the drawing and the rubbing. | The lead over its nearest rival was too small for the image check. |
| Masked grammar | Two sets of models favored a ritual or report. | Both also gave that role to two examples indexed as 暮. |

The [earlier study](combined-evidence.md) explains the combined model. The wider search uses only images, so those ranks cannot be compared as scores on the same scale. The local reader now opens a wider area around each annotated box.

### A feature that can disappear at a break

- **H23208** is the closest reference. The surface ends at the lower box.
- **H24348** has more surviving material. Its indexed sign includes another element below the box.
- **H32673** has surviving material below the box and no comparable lower element.
- **H32742** is a second unassigned example with a similar short outline. Its meaning is also unresolved.

A broken reference cannot demonstrate that the shorter form was intentional. The longer and shorter examples might still be variants. The mark could also have different functions in different sentences. Neither the drawing nor the catalogue is an independent copy of the inscription.

## Testing the first choice against a rival

The gallery contains 9,420 paired positions on 3,995 linked source groups. Of 972 transcriptions, 455 were absent from the earlier comparison vocabulary. We capped each spelling at 40 sources and selected one example per source and spelling. No object bearing a disputed, unlabelled or unmapped main sign supplied a reference. The queries exclude direct and mirror duplicates of reference crops.

For each possible reference, six fixed image models provide similarities for drawings and rubbings, with and without pooling across mirror orientations. We average the mean and the lowest of the four similarities to penalize poor agreement. The best two distinct sources receive weights of 0.65 and 0.35. A spelling represented once can compete with a penalty of 0.05, but cannot clear the two-source requirement.

A review flag requires a unique overall leader among the image scores, a top-three rank on each view and two distinct reference sources. The rules below use that same first choice. They differ in when they hold back.

- The **earlier** rule retains its original absolute score cutoff.
- The **absolute** rule resets that cutoff on the new development split.
- The **gap** subtracts the second score from the first.
- The **relative gap** divides that difference by one minus the second score.
- The **learned** rule averages one linear model and two small neural networks. It uses numeric score, gap, support and rank features. Weights give each development object equal total influence. The estimated value only orders cases for review.

We trained the last rule on 1,819 positions from 295 development objects. We kept 105 previously protected groups out of training and cutoff selection and excluded 43 extra answer positions from fitting. On 169 different objects we hid the correct spelling, recorded relatives and shared reference codes. Of 1,047 positions, 714 still met the basic two-source and rank conditions. Each new rule had to exceed the 99.8th percentile of those wrong choices. We locked the rules before opening the final 753 objects.

## Results on one rare sign per source

Across three disjoint panels of 893, 774 and 753 objects, the chosen sign was the least frequent eligible spelling on each object, with deterministic tie breaking. The first two panels had appeared in earlier tests. All 2,420 queries enter the removal trial, including the 131 without an exact match in the catalogue.

| Rule | Flagged | Correct flags | Wrong when already absent, out of 131 | Wrong after removal, out of 2,420 |
| --- | ---: | ---: | ---: | ---: |
| Earlier | 96 | 89 | 0 | 14 |
| Absolute | 71 | 66 | 0 | 9 |
| Gap | 110 | 109 | 1 | 4 |
| Relative gap | 170 | 169 | 1 | 8 |
| Learned | 226 | 223 | 1 | 19 |

The last two columns are separate trials and can overlap. The learned rule flagged 98 correct matches on the final 753 objects and made six errors after answer removal. The gap rule flagged 47 correct matches there and made one removal error.

**The improvement is concentrated in familiar signs.** On 1,362 queries outside visual training, both the earlier and learned rules flagged six correct spellings out of nine flags. Hiding the answers produced three earlier errors and eight learned errors. A high success rate on familiar forms cannot certify an unfamiliar reading.

## Two ways the evidence can look stronger than it is

**Repeated shapes.** In the first two panels, 93 queries lacked a matching label. Thirty still kept the same wrong leader after withdrawing the closest two comparison objects individually and together. Fifteen of those also ranked first in both views. Among the seven original dusk leaders, five kept first place when both comparison objects were removed. A different query switched to dusk, bringing the new total to six of eight.

**Repeated phrasing.** We trained six separate language models to classify the missing position as time, ritual or report, another action, offering, or connecting word. The target itself was hidden. The second set also withheld selected comparison words during training. They recovered 436 and 430 of 642 known role labels. These labels are approximations derived from spellings. A scholar may interpret a given occurrence differently.

We reserved every indexed instance of 暮. Before 歲 (*suì*, possibly a sacrifice here), each set chose time in two of eight indexed cases. A preference for ritual language in the gap on H32673 therefore provides weak evidence against a time expression.

## Consequence for new words

The learned rule flagged 80 of 2,502 positions for inspection. The larger pool includes damaged signs and missing catalogue entries. None of the 176 positions in the focused ordinary-word search passed. No labels were assigned automatically. A step toward resolving H32673 would be a complete short form in contexts where a time expression and a ritual verb can be distinguished by their grammatical positions.

The public files contain aggregate counts and catalogue references. The original images, sign coordinates, training rows and weights remain local.
