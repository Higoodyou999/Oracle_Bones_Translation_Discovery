# Research log

[Home](../README.md) · [Patch Notes](../CHANGELOG.md) · [Research](README.md) · [Results](../results/README.md)

This log records work in progress, including tests that failed. Entries use China Standard Time (UTC+8), newest first. [Patch Notes](../CHANGELOG.md) covers changes adopted by the project.

## 21 December 2026

### 16:57 · A missing grain name and a test of reading order

The reader now separates a published interpretation from the model’s own proposals on five lines. On three bones, the visual evidence suggested grain while the grammar model favored an action. [Schwartz’s edition](V5-Patch-23.md#the-missing-grain) reads **黍 (*shǔ*, millet)**. Removing the tested words from training dropped the cereal score from 21 to 1 correct out of 39.

- **Released in [V5 Patch 23](../CHANGELOG.md).** Added the millet comparison, a reconstruction of H16876 and a viewer for 1,510 shuffled pages. The 17,150 exported passages matched the local report in all 126 columns.
- **Kept out of the reader.** A detector experiment cut crossings from 105 to 75 but increased unnecessary splits from 232 to 1,108.
- **In progress.** With passage boundaries supplied and order hidden, a new model recovered 2,004 of 2,184 complete sequences, up from 1,986 with the same constraint. In both test sets the uncertainty interval for the gain includes zero. Seven possible changes survived screening. [HD132](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=182) already shows why each needs inspection. A second line and the edition support keeping its original order.

### 16:00 · Continuing the investigation

Two questions carry over from the previous session.

- **Unknown signs.** HD218 and HD379 share a recurring sign in a request. HD416 has two more occurrences under the same catalogue code. Do the shapes and sentence patterns support treating them alike?
- **Reading order.** An experimental model joined too many separate passages when it used automatically detected signs. The current reader kept its earlier order. The next comparison will test the models trained on real detection errors.

The [latest published study](V5-Patch-22.md) and [benchmark results](../results/README.md) remain available for comparison.
