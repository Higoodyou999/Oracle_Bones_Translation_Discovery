[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-59.json)

# V5.9.1 · Matching each rubbing to its drawing

**Only 363 of 34,658 known positions received a word prediction.** All 363 matched the archive label. The rule covered just 1.05% of the test and returned 18 different words. None of the unlabelled forms met the evidence threshold.

## Testing the image pair

A drawing can preserve strokes that are almost invisible in a rubbing. To test whether the two views belong together, we trained a pair classifier on 40,596 original pairs and deliberately mismatched views. We drew substitutes from other bone families, excluding identical image copies. The hardest substitutions used another example of the same character.

| Held-out image comparison | Pairs tested | Pairs accepted |
| --- | --- | --- |
| Original archive pair | 10,699 | 7,314 |
| Rubbing from a different character | 10,699 | 46 |
| Drawing from a different character | 10,699 | 42 |
| Rubbing from the same character elsewhere | 10,393 | 110 |
| Drawing from the same character elsewhere | 10,393 | 123 |

The archive pairing is a working reference. Passing this test cannot establish that every stroke in the drawing is visible on the original.

## Testing the word decision

The full procedure checked both images, agreement among references from different families and the surrounding text. It withheld 34,295 answers. Relaxing the rule returned 665 answers, including four mistakes. When we replaced the rubbing or the drawing in each of the 363 accepted cases, neither experiment retained any answers.

An additional set yielded 69 correct answers from 4,539 positions. Across the 432 accepted cases, removing one reference family at a time left at least five supporting families on each of three comparison paths.

## Separating catalogue forms

We set aside 122 of 1,914 positions with missing, partial or already mapped catalogue information. Of 25 initial groups large enough for review, 12 mixed distinct written forms. Separating those forms left 19 groups under 18 parent codes with at least five eligible examples each.

A proposed grammatical role needed at least five supporting votes, 75% agreement among retained examples and two distinct contexts each repeated at least twice. At least half of the original families had to remain. No group reached even the five-vote minimum.
