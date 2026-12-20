# Project Oracle · Update log

[Project overview](README.md) · [Detailed research archive](docs/research-archive.md)

Major discoveries, new reader features and important corrections appear here. Related experiments are grouped into one update.

[All releases and archive identifiers](docs/releases.md)

## V4 Patch 5 · Catalogue gaps and uncertain readings

**Added**

- Separate lists for published readings, conflicts, tentative AI matches and positions needing a closer look.
- A comparison of published animal names and their sign images. A missing code is no longer treated as proof of an undeciphered sign.
- A test on 923 examples with explicit reading status. Appearance alone was too unreliable to assign scholarly status.

**Corrected**

- Four gaps in HD170.1 now have an edition-based comparison. The model suggested two of the readings before the comparison.
- The HD267 family hypothesis stays provisional. The sow and ewe interpretations remain visible.
- The optional contrast pass recovered four adjacent pairs during development. Held-out order stayed unchanged, so the default is preserved.

[Tests and limitations](docs/V4-Patch-5.md)

## V3 Patch 6 · The white animal · 19 December 2026

**Working readings**

- **HD142** may record a boar. The reader now flags a possible grouping error and keeps the original label visible.
- **HD267** looks more like a pig than a ewe. Published readings disagree, so both interpretations remain available.

**Added**

- Side-by-side comparisons of each disputed sign with the closest known drawings and rubbings.
- A pig-only test using eight published boar examples and eight sow examples. The paired model matched 13 of 16 held-out readings.
- A rankings filter for the two disputed inscriptions.

**Fixed**

- Reconnected a passage on H30359 while preserving the neighboring passages on H23705.
- Corrected three links that looked consecutive in the image data but crossed an unreadable catalogue position. The reader marks these gaps and withholds ranking credit.
- Kept a misleading sex prediction out of the rankings. The general classifier learned from female cattle but lacked female pig examples.

**Still open**

- The drawing and rubbing disagree on the sex of the animal at HD267. The pig-only test cannot settle the species.

[See the evidence and sources →](docs/animal-review.md)

## V3 Patch 4 and V3 Patch 5 · Reading across bones

- Added a searchable dictionary of 236 phrases with pinyin and English explanations.
- Compared 12 recurring forms across 131 objects. Two offering signs became candidates for more specific interpretations.
- Preserved earlier readings when the published parallels disagreed with model predictions.

[Dictionary](docs/dictionary.md) · [Recurring signs](docs/V3-Patch-4.md) · [Offering study](docs/V3-Patch-5.md)

## V2 · From broken lines to passages

- Used paired drawings to help read faint rubbings and distinguish neighboring divinations.
- Added reading-order comparisons and a way to inspect disputed links.
- Combined character shape, nearby words and repeated formulas to suggest meanings for unresolved signs.

[How the reader is evaluated](docs/evaluation.md)

## V1 · The first reader

- Brought whole inscriptions, predicted sign locations and translations into one view.
- Added English interpretations, traditional Chinese and pinyin.
- Introduced separate rankings for passages and uncertain signs.

[Earlier development history](docs/research-archive.md)
