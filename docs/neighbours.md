# Comparing a line and checking its source

[Patch notes](../CHANGELOG.md) · [Aggregate counts](../results/V7.8.json) · [Source register](source-audit.md) · [Shape checks](shape-controls.md)

The V7.8 reader lets us see whether a suggested reading depends on a single bone. **H3140** illustrates the problem. All six searches returned **叀** (*zhuān*, the reference heading). They all used H32331. With that group removed, just one kept 叀. The first drawing now pointed to **祼** (*guàn*, pour a libation). Neither comparison supplies a translation for the gap.

## In the local reader

1. Open **New words** for three reading priorities. They remain open. Each has a link to compare the images before and after removing a source.
2. In **Rankings**, choose **V7.8 · 20 sign comparisons**. Search for H3140. The filters also cover all 1,913 unassigned positions, including names, gaps and previously explained signs. The numbers next to the notes indicate review order. Passage scores stay separate.
3. In **Reader**, search for `H3140` and select the crossed shape. The left side shows the rubbing, drawing and surrounding signs. Open a cell on the right to check a labelled match on its own bone. Group numbers are local to that comparison.
4. Open the H3139 rubbing. Toggle the boxes to check the crossed shape and **牡** (*mǔ*, male animal) against the surface. The broken numeral on H3140 must stay unresolved. Search `ANYANG` for the image index and `SCANS` for the separate collection of printed volumes.
5. In **Progress**, change the matching requirement and the collection. Only the first result from each search counts in these tests. The examples in the reader use an extra check of visible neighbours to select a useful line to inspect.

## What the project uses

The target is a position in a passage. We keep connected objects together, mask the heading and search on a different object. The trained passage comparison used 6,578 windows and 330,676 selected pairs. It used the local visual encoders and a comparison trained with the additional HUST drawings. We evaluated the known targets before opening the unresolved search. A known neighbouring word may recur.

| Task on known positions | First choice used for comparison | Hits | Counted positions |
| --- | --- | ---: | ---: |
| Correct target only | Target image alone | 1,493 | 2,366 |
| Correct target and at least one neighbour, in recorded order | Model with HUST images | 792 | 1,356 |
| Same three signs in recorded order | Average similarity | 386 | 519 |

For the last two rows we counted positions that had a suitable reference. With all 2,366 queries included, the middle row gives **792 of 2,366**. The local model found 782 comparable passages. Adding HUST fixed 63 and lost 53. The separate Anyang box check uses the same known questions and overlapping objects. Only 170 queries have a suitable match there. It cannot supply another independent test population.

For single signs we trained on 1,980 positions in 1,533 groups. The context model receives nearby words from a fixed list of 54 common headings. Its target slot is hidden. On 575 additional known positions with rare headings, only 374 have a matching label in the gallery. Drawings found 126 of 575, compared with 106 for the context model. We therefore use the drawing to start a single-sign search. The context remains useful for finding other passages.

## Why we still inspect a match

Remove every record in the group behind the first drawing match. Rebuild the references, recalculate the correction for common shapes and repeat all six searches. The drawing, rubbing, two paired comparisons and two trained comparisons share evidence.

| Known check | Unanimous before | Wrong before | Unanimous after | Wrong after |
| --- | ---: | ---: | ---: | ---: |
| Earlier targets | 1,478 | 43 | 1,290 | 16 |
| Additional targets | 124 | 45 | 77 | 24 |

On the additional check this removed **21 wrong** and **26 correct** matches. Even after removal, **24 of the 77** remaining matches were wrong. On the 1,913 positions without assigned headings, 165 unanimous matches fell to 100. Those 100 have no answer key. They remain comparisons for review.

The lead on H32673 is a ritual action. Four comparisons retained **尞** (*liáo*, a burning rite), while the rubbing and the lower strokes leave the word boundary open. H4493 and H6734 change their first drawing matches after removal. The prayer reading **禱** (*dǎo*) near H14874 is an earlier identification. No new ordinary word was accepted.

The later [whole-sign comparison](shape-controls.md) examines the original images under 472 headings. The full form of 尞 ranks 334th for H32673. The full grammatical frame favours 歲 (*suì*), which ranks 81st. These two results address different questions. The modern translation stays open.

## Check the counts

The following commands run offline from the repository root using Python's standard library.

```shell
python tools/neighbours.py
python tools/neighbours.py --task exact
python tools/neighbours.py --bank reboxed --all-queries
python -m unittest tools.test_neighbours
```

Each `methods` row in the [data file](../results/V7.8.json) stores three hit counts. The four `withExtraImages` cells count joint outcomes against the model with HUST for the target-and-neighbour task. The group counts are positive, negative and unchanged net outcomes. The individual-sign lists give hits, total positions and positions with a reference, in that order.

The public checks reconstruct totals from recorded outcomes. Replaying image training requires the local archive and its source permissions. The repository contains no private scans or model weights.
