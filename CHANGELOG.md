# Project Oracle · Update log

[Project overview](README.md) · [Detailed research archive](docs/research-archive.md)

Major discoveries, new reader features and important corrections appear here. Related experiments are grouped into one update.

## The white animal · 19 December 2026

**New discovery**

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

## Reading across bones

- Added a searchable dictionary of 236 phrases with pinyin and English explanations.
- Compared 12 recurring forms across 131 objects. Two offering signs became candidates for more specific interpretations.
- Preserved earlier readings when the published parallels disagreed with model predictions.

[Dictionary](docs/dictionary.md) · [Recurring signs](docs/v21.md) · [Offering study](docs/v22.md)

## From broken lines to passages

- Used paired drawings to help read faint rubbings and distinguish neighboring divinations.
- Added reading-order comparisons and a way to inspect disputed links.
- Combined character shape, nearby words and repeated formulas to suggest meanings for unresolved signs.

[How the reader is evaluated](docs/evaluation.md)

## The first reader

- Brought whole inscriptions, predicted sign locations and translations into one view.
- Added English interpretations, traditional Chinese and pinyin.
- Introduced separate rankings for passages and uncertain signs.

[Earlier development history](docs/research-archive.md)
