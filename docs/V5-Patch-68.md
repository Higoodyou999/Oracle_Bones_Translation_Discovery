# Context clues and missing answers

[Home](../README.md) · [Patch notes](../CHANGELOG.md) · [Notebook 11](../notebooks/11-context-controls.ipynb) · [Measurements](../results/V5-Patch-68.json)

**V5.10.9** · A candidate can win on many different bones because the model lacks the right alternative. We saw this on a known sign before evaluating the open cases.

## The missing animal label

The local catalogue labels one written form 牡 (*mǔ*, male animal). The 213-word output list includes 牛 (*niú*, cattle) but lacks 牡 and 牝 (*pìn*, female animal). The four variants all put 牛 first for this form. With direct context markers, shape and grammar both placed 牛 in the top three in ten of fifteen families. This was enough to pass the full rule. The other variants had nine supporting families each.

This was the sole strict false call among 136 forms outside the vocabulary for the direct marker model. The reverse model with markers made no calls in that test, but it also accepted only one of sixty known forms. A filter with such low coverage cannot establish that a rejected idea is wrong.

HD223 shows why shape still matters. Its surrounding words are identical at one position labeled 牛 and two labeled 牡. The drawings of the latter have an extra upright and a short base on opposite sides of the central shape. Rubbing quality varies. We kept the three examples together as a diagnostic, with no extra independent votes.

## Matched experiment

A regular box in the archive can encode a group such as 祖甲 (*zǔ jiǎ*) or 十月 (*shí yuè*). Treating this position as a blank discards a clue. Reading its characters separately would invent positions on the object. The experiment retained one box and supplied a coarse ancestral or month category. The input excluded the actual day, number and characters inside that box.

Three pairs of text networks shared starting weights, batches, dropout and masking over 18 epochs. Each pair compared blanks with category markers. The focus and repeats of the answer were hidden. Context included the nearby text, other passages on the same plate and coarse directions and distances between consecutive signs.

The initial text fit contained a historical parallel for the arrow comparison on H7304. Its exact right neighbor was outside the vocabulary. We removed the entire connected families of H7304, H600 and H10870. H600 supplied the same labelled writing subtype and H10870 had a damaged comparison. None had contributed training images. The repeat used 19,411 text targets with zero-loss slots for the nine excluded rows.

## Hidden-word results

| Neighbor tests | Cases | First with blank | First with marker | Top three with blank | Top three with marker |
| --- | ---: | ---: | ---: | ---: | ---: |
| All | 227 | 49 | 64 | 86 | 100 |
| Ancestor formula | 181 | 29 | 41 | 63 | 74 |
| Numbered month | 46 | 20 | 23 | 23 | 26 |
| Ordinary lexical subset | 95 | 19 | 30 | 40 | 54 |
| Withheld writing forms | 61 | 13 | 13 | 18 | 15 |
| Excluding 于 and 歲 | 173 | 40 | 38 | 58 | 53 |

The 227 tests represent unique word and family pairs on 117 connected families. Subsets overlap. Giving equal weight to each family lowers the measured first-choice gain from 6.61 to 5.08 percentage points. In 4,000 whole-family resamples, the middle 95% of equal-family changes ran from −1.22 to +11.46 points.

Excluding 于 (*yú*) and 歲 (*suì*) was a sensitivity check chosen after inspecting the errors. The two words contributed 17 gains on balance. All the other words combined lost two. This limits the case for changing general rankings.

## Withheld writing forms

A second test masked familiar words written in forms withheld from training. The networks combined drawings and rubbings with context. The reverse check substituted each candidate, one at a time, and measured its ability to predict the neighboring words. Images kept an 80% weight. These are internal comparisons on the same archive. Earlier experiments have examined some of the same forms.

| Model | Context first | Context top three | Combined first | Combined top three |
| --- | ---: | ---: | ---: | ---: |
| Blank | 15 | 27 | 42 | 52 |
| Marker | 15 | 25 | 42 | 53 |
| Blank and reverse | 17 | 32 | 43 | 54 |
| Marker and reverse | 16 | 29 | 43 | 54 |

All four models saw the same 60 test forms in 2,945 positions on 926 families. Only 43 forms reached eight families. The strict reverse checks each accepted the calendar sign 辰 (*chén*). None accepted a common lexical item. These counts measure sign recovery. Sentence translations require separate evidence.

## Open cases

The broader set contained 223 positions on 165 families across 21 forms. The following ranks use the reverse model with markers. An agreement requires both shape and grammar to rank the same word in the top three within a family. Family totals here can overlap earlier tests and cannot be added to them.

| Comparison | Shape rank | Grammar rank | Joint rank | Families agreeing |
| --- | ---: | ---: | ---: | ---: |
| Arrow and 至 (*zhì*, arrive) | 8 | 15 | 6 | 0 of 8 |
| Forecast and 禍 (*huò*, misfortune) | 52 | 1 | 8 | 0 of 9 |
| Figure after the king and 亦 (*yì*, also) | 4 | 42 | 3 | 0 of 12 |
| Animal and 羊 (*yáng*, sheep) | 1 | 4 | 1 | 1 of 10 |

No open form passed all checks. The HD267 material remains a diagnostic for the incomplete answer list. None of these results identifies a new word.

## Reader and source records

All 695 Cambridge records are searchable in the private Reader. Of these, 575 have larger photographs and 120 have previews only. An additional 21 views show other angles. The museum index groups 95 views into 54 sources, including eight projections of four British Library models. Fifteen H plates have local comparisons. These materials add no votes and supplied no model labels.

[Sources and use](sources.md) · [Reproduce the measurements](../notebooks/11-context-controls.ipynb) · [Previous study](V5-Patch-67.md)
