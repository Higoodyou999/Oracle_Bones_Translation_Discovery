# Shape checks in the reader

[Reader guide](neighbours.md) · [Counts](../results/shape-controls.json) · [Coverage](../results/shape-coverage.json) · [Check the results](../tools/shape_controls.py)

**H32673 is still open.** The full sentence suggests a ritual action. The sign in that position looks unlike the usual written form. The reader now shows both observations together, with access to the strongest counterexamples.

## Inspect a sign locally

1. In **New words**, open H32673 and select **Compare nine forms**. Choose a second plate from the row of drawings. The catalogue groups them under one code. Their shapes and contexts differ.
2. Select a rubbing or drawing to open **Detail**, **Nearby** or **Full plate**. Switch views without moving the selected area. **Show parts** marks the upper and lower image regions used by the separate checks.
3. In **Grammar**, compare the full wording, records outside the local catalogue range, the shorter phrase with Father Ding, and records excluded from the count.
4. From **Rankings**, open **Shape ranking**. Search by plate, position, comparison character or pinyin. The ranking orders cases by the checks they pass, then by the smaller lead over the runner-up. It never changes the order of passage translations.
5. In **Progress**, open **Shape tests**. The examples include both corrected answers and lost matches. The source images are available in the local archive only.

## Why the gap stays open

The reader preserves the gap in the line. Mandarin pinyin identifies the transcribed characters.

**丁未卜其佑□于父丁祼一牢**

*Dīngwèi bǔ qí yòu □ yú Fù Dīng guàn yī láo.*

A divination on the dīngwèi day considers performing a rite for Father Ding. That is a paraphrase of the setting. It leaves the unknown action unspecified.

| Evidence | Observation | Limit |
| --- | --- | --- |
| Full wording | 11 known one-sign occurrences reduce to 10 linked groups. All use 歲 (*suì*), a possible offering rite in this setting. Eight groups remain outside H32600–H32699. | The same grammatical pattern repeats. The full graph for 歲 ranks 81st of 472. |
| Recipient alone | The shorter phrase with Father Ding gives 伐 (*fá*) four times and 歲, 尞 (*liáo*) and 匚 (*fāng*) once each. | The recipient alone cannot pick an action. |
| Drawing and rubbing | The original paired comparison favoured 叀 (*zhuān*) on all nine forms. With the stroke checks it led on none. All five labelled 叀 on those plates still led. | The reader preserves the earlier comparisons for inspection. |
| New first match | 早 (*zǎo*) led on six forms. Removing H11500–H11599 and linked records displaced it on all six. On H32673 it fell to seventh. | This range supplied 9 of 17 available references. No known 早 followed 佑 (*yòu*) in the 43 examples examined. |
| Lower mark | The lower square resembles two known 丁 (*dīng*) on H32673. | 94 of 815 unrelated shapes passed the earlier cutoff. A resemblance cannot decide whether the word should be split. |

H32447 and H32449 count together. The comparison also preserves one two-sign insertion, a drawing-only record, another unassigned sign and H32673 itself outside the 11 labelled occurrences. Catalogue proximity provides a way to test dependence. It does not establish a common writer, period or object.

## Recognition on known signs

The whole-sign model uses local paired OBIMD images. It compares an original rubbing and drawing with 21,485 reference examples under 472 literal written headings. Each candidate uses three distinct linked source groups. The models learn visual similarity from known training objects. Two later checks penalize differences in connected ink and enclosed spaces, then differences in stroke tips and junctions. The weights of 0.18 and 0.24 were selected on 14,213 development queries.

| Query set | Paired images | Add enclosures | Add branches | Total |
| --- | ---: | ---: | ---: | ---: |
| Held objects | 8,616 | 8,964 | 9,235 | 12,186 |
| Additional objects | 9,552 | 10,030 | 10,403 | 14,493 |
| Combined | 18,168 | 18,994 | 19,638 | 26,679 |
| Of these, families excluded from fitting with a reference available | 5,104 | 5,520 | 5,882 | 9,156 |

The last row is a subset. Another 955 queries had no correct reference and stay in the combined denominator. Training examples include hard alternatives used in pairs. The exposure audit checks those alternatives for withheld families. Exact normalized drawings and their reflected copies are screened across sets. One target per linked group and written heading is eligible.

The final ranking fixed 2,060 errors and lost 590 answers. The net change was +5.51 percentage points. Of 3,407 linked groups, 1,248 improved, 295 declined and 1,864 tied. In 4,096 paired group resamples, the middle 95% of gains ranged from 5.13 to 5.91 points. These are internal checks on a previously examined archive. The interval describes that sample and cannot account for annotation mistakes, missing historical links or later design choices.

## Deliberately remove an answer

For each query, find the hundred-number catalogue range supplying the most top references. Break ties with the first reference. Remove all objects linked to that range from every candidate and rerank. Check the unadjusted rubbing and drawing independently. Require the smaller of the two combined winning margins to exceed the largest development error, including trials with the correct heading deliberately suppressed.

| Requirement | Passed / 26,679 | Correct | Wrong | False passes with answer removed / 25,724 |
| --- | ---: | ---: | ---: | ---: |
| First place survives source removal | 21,312 | 17,869 | 3,443 | 14,923 |
| Both images also agree | 12,597 | 11,835 | 762 | 4,807 |
| Both winning margins pass | 431 | 431 | 0 | 2 |

The final column reports a separate experiment restricted to queries whose answer was available. Both remaining errors read 夕 (*xī*, evening) as 月 (*yuè*, moon or month). The 431 successes cover only 14 headings. Just 71 of 9,156 withheld-family targets passed. The strict rule often withholds a correct match.

The reader includes 1,913 unassigned positions from 1,324 linked groups. Three lack a usable image pair. Of the rest, 822 retained the same match and 145 also agreed in the individual image checks. None passed the margin threshold. Their ranking is for image review. A catalogue gap may still be a known sign, a name or damage.

## Extra image sources

- On HUST H and Y drawings, the whole-sign model recovered 4,452, 5,060 and 5,416 literal headings across the three steps. Only 12,986 of 32,477 queries had a literal reference. No HUST drawings were used to fit that model.
- A separate classifier for 未 (*wèi*) and 尞 used HUST X and L alongside local images. Including 17,756 additional unrelated X/L examples reduced false foreground choices on local controls from 637 to 217 of 26,345. Hits on the two target signs fell from 290 to 284 of 317. On the external set, false choices fell from 935 to 410 of 32,342 and hits from 61 to 58 of 66.
- The two tests have different tasks and overlapping sources. They cannot be added. An edition may reproduce the same historical object in a different form. The [source register](source-audit.md) lists the access limits.

## Verify the totals

Run these commands at the repository root with standard Python.

```shell
python tools/shape_controls.py
python tools/shape_controls.py --family withheld
python tools/shape_controls.py --family absent
python -m unittest tools.test_shape_controls
python tools/check.py
```

The [tests](../tools/test_shape_controls.py) check counts, paired gains and losses, missing answers, filtering, repeated contexts and source groups. The public files contain aggregates. Replaying training and checking the image rectangles requires the local archive. No passage score, catalogue label or translation changed.
