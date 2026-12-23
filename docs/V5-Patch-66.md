# A misleading neighbor

[Patch notes](../CHANGELOG.md) · [Notebook 09](../notebooks/09-neighbor-transfer.ipynb) · [Aggregate results](../results/V5-Patch-66.json)

When a repeated question contains a gap, finding ten copies narrows the possible grammar. The ten copies might still leave the word unidentified. This study measures how the model behaves when the missing word is known.

## The sign after the king

In 王◇叀吉 (*wáng ◇ huì jí*), the diamond marks the open position. An expanded search through the entire catalogue group found 12 instances on ten source families. The previous inventory contained nine on seven families. Two additions preserve the sequence but lack enough visible detail for a reliable shape comparison.

A model with 248 comparison labels put 夢 (*mèng*, dream) first from the surrounding text. Fifteen of its sixteen examples of 夢 followed 王 (*wáng*, king). We tested whether it could distinguish genuine dreams from other phrases mentioning the king.

Of 1,460 held-out positions, 210 immediately followed 王. Just three of these contained 夢. We kept the answer hidden in every run. The last row also hides the immediate left neighbor in every comparison example.

| Previous sign | Correct 夢 out of 3 | False 夢 out of 207 | Any word correct out of 210 |
| --- | ---: | ---: | ---: |
| Visible | 2 | 52 | 65 |
| Hidden in query | 0 | 4 | 49 |
| Hidden on both sides | 0 | 2 | 54 |

Removing the cue stopped most false guesses, but the model missed all three true examples. Its performance on the full set of 210 also fell. This is a reason to examine alternatives in the same grammatical position. It does not justify dropping the previous sign everywhere.

## An unfamiliar way to write a familiar word

The second experiment trained image and text models from scratch under three random seeds. The 14,132 training positions came from 4,164 families. A family keeps related source objects and views together. Each of the 60 withheld forms had a known reading available through a different written form in the training set. We withheld the test families and excluded overlapping boxes and repeated image content from the image fit.

The 2,968 test positions belong to 929 families. A single family can illustrate several forms. The 2,298 distinct form and family combinations are therefore a larger number. Each form receives one final rank, independent of how many copies survive.

| Evidence | First choice correct | Correct among first three |
| --- | ---: | ---: |
| Rubbing | 40 / 60 | 48 / 60 |
| Drawing | 42 / 60 | 52 / 60 |
| Both images | 42 / 60 | 52 / 60 |
| Text with neighbor masking during fit | 13 / 60 | 20 / 60 |
| Both images and that text model | 42 / 60 | 48 / 60 |

The combined model corrected two image errors and introduced two others. Its 213 possible outputs exclude 夢. This experiment cannot confirm or reject the dream reading.

## Where confirmation failed

Forty-three of the 60 forms had at least eight family groups. We counted how often the true label placed in the first three for at least two thirds of those groups.

| Evidence required | Forms that met the threshold |
| --- | ---: |
| Shape | 25 / 43 |
| Text | 1 / 43 |
| Shape and text on the same groups | 0 / 43 |

The strict rule declined all 60 known forms. It also declined all 136 forms whose labels were outside the available vocabulary. These two sets can share families. The test provides no estimate of precision among accepted readings because the rule never accepted an answer.

The open search contained 217 positions across 160 families, grouped into 21 recurring forms. Six forms had at least eight groups. None passed. The current word rankings remain comparisons for inspection. The next test should measure whether context can distinguish the leading visual alternatives when a familiar phrase is present.

## Checking the photographs

The [Cambridge University Library collection](https://cudl.lib.cam.ac.uk/iiif/collection/wongavery) supplied 526 additional first views. We reused three earlier photos. The [catalogue study by Peichao Qin](https://doi.org/10.17863/CAM.135732) provided identifiers to match against the local graphic index. We kept published interpretations outside the model.

| Check | Observation | Consequence for the word search |
| --- | --- | --- |
| [CUL66](https://cudl.lib.cam.ac.uk/iiif/MS-CHI-BONES-CUL-00066) and UK78 | The step along the edge and the narrow tip correspond. The photograph shows writing across much of the empty middle in the drawing. | Require visible strokes in the same area before comparing individual signs. A blank in a drawing can be an omission. |
| [CUL149](https://cudl.lib.cam.ac.uk/iiif/MS-CHI-BONES-CUL-00149) and UK163 | Six visible forms can be compared with part of a longer entry. The lower-left figure resembles the disputed sign on HD420 and HD391. The legs are longer and the top is more widely spaced. | Keep a single provisional graphic comparison. Avoid assigning every repetition from a proposed join to this one fragment. |

These observations leave a real disagreement. The photograph supports a graphic resemblance. The local sequence does not repeat the king formula, and the characters on either side have yet to settle the verb. No ranked reading or translation changed. The sources remain available for private inspection in the local Reader.
