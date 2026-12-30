# Eight sources for one word

[Notebook 55](../notebooks/55-eight-sources.ipynb) · [Counts and ranks](../results/V6-eight-sources.json) · [Check the arithmetic](../tools/eight_sources.py) · [Previous study](picture-index.md)

**The combined method recovered 27 of 51 hidden words in sets of eight passages.** A text comparison recovered 19. A repeat test also exposed a weakness in one apparent result for H22698. The model tends to pick 祭 (*jì*, sacrifice) for different rites when the correct answer is missing. We kept the translation open.

## Source independence

The [Tiānyǐtáng catalogue](https://eoracle.asia/) includes a drawing for H3158 in figure 28316. The same fragment appears in a larger assembly in figure 13648 under H6477 and H16964. The older reference 乙1192 helps locate the overlap. Seeing the same stroke in both editions can help check a drawing. It only contributes one observation.

We checked 70,659 index records against earlier references and explicit combinations. Among 2,815 chains of linked entries, 116 touched more than one local source group. Together with the other shared references the exclusions reduced 16,611 groups to 16,487. These are conservative units for splitting data. They can include separate fragments recording the same event. The new links left the training, reference and evaluation partitions in this experiment disjoint.

## Learning from context

The target and all other occurrences of the 38 challenge words were hidden within the input windows. Each window covered up to seven positions on either side. No image, plate number, outside edition, previously proposed reading or title entered the comparison.

Nine GPU training runs used 9,455 positions from 2,457 groups. The task was to associate different contexts of the same known word across 204 target labels. Three random seeds tested each of three representations. The simplest ignored position, the next retained it and the last added grammatical clues, including time expressions, animal words, kin terms, numbers and negation.

After training, each held word received eight labelled examples. These used 304 separate reference groups. A dozen development words guided the choice of method. The other 26 served as test options. This tests recovery from examples even though a genuinely unresolved sign may have **no matching reference word**.

| Correct first choices | Text | Grammar | Combined |
| --- | ---: | ---: | ---: |
| Earlier test, 40 sets of eight | 19 | 19 | 28 |
| Other sources, 31 sets of eight | 12 | 12 | 16 |
| Further passages, 507 singles | 88 | 84 | 110 |
| Same pool, 157 triples | 43 | 48 | 55 |
| Same pool, 51 sets of eight | 19 | 23 | 27 |

Grammar won the development comparison. After seeing the first two test rows we chose an equal average of text, explicit categories, position and learned grammar. We froze it before evaluating the last three rows. The follow-up excluded 4,344 groups from this study. It used 507 additional groups from an archive already familiar to the project.

The last row draws on 408 of the 507 passages. It covers 20 of the 26 possible words. Relative to text, the combination gained nine sets and lost one. When we averaged the accuracy of each word equally, grammar scored 47.25% and the combination 44.83%. The improvement in total correct answers favors frequent words. Grouping by the known answer is an advantage we lack for actual unknown signs.

## A missing answer

A high score had to survive dropping each source and clear a gap set on 23 development triples with the right answer removed. For the combination that gap was 0.0761 on the similarity scale. It does not measure the probability of a translation.

With the correct option removed from the original eight-source tests, the combination still accepted a substitute in five of 40 and one of 31 cases. Four errors chose 祭. On the further 51 sets, two passed with the answer available and both were right. None passed with it removed. That pool contained only four individual instances of 祭, so it could never supply a full set of eight for this word.

## H22698 and the repeated royal formula

Of 1,184 positions screened, 1,030 qualified across 712 groups. Eighteen of the 349 provisional sign families had at least eight usable examples from different groups. Only the family containing H22698 cleared the combined score and stability checks.

| Context within seven earlier positions | Individual votes for 祭 | Leader after pooling | Score gap |
| --- | ---: | --- | ---: |
| All retained contexts | 13/20 | 祭 (*jì*) | 0.0849 |
| Contains 賓 (*bīn*) | 11/13 | 祭 | 0.1092 |
| Excludes 賓 | 2/7 | 祭 | 0.0397 |
| Excludes both 賓 and 王 (*wáng*) | 0/5 | 宜 (*yí*) | 0.0329 |

Only H22698, H22706 and H23038 belong to the forked subset in this comparison. The three share similar syntax. Twenty windows cannot count as twenty confirmations of this form. The earlier food-offering proposal [𩛥 (*zài*)](V5-Patch-16.md) was outside the choice list.

## Another candidate with earlier evidence

H575 has opposing questions with and without 勿 (*wù*, do not) before the mark. That supports an action. A broken surface on H8132 gives too little visual detail to settle the word. On H40550, also indexed as 英1288, [example 27 in 説甲骨文中的“豕”](https://www.ctwx.tsinghua.edu.cn/__local/5/E9/8C/B422919A698C5E75E803730B6B2_2267EFB8_486A56.pdf?e=.pdf#page=5) gives 誅 (*zhū*, put to death). The printed form matters because search text can misread it. We recorded this as a previous proposal for that passage. We did not apply it to every similar sign.

**No translation passed review.** Future comparisons need to hold out whole constructions, separate different shapes and admit the possibility that every offered answer is wrong.
