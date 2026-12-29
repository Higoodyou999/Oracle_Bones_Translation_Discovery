# Independent examples

[Notebook 38](../notebooks/38-independent-examples.ipynb) · [Measurements](../results/V6-independent-examples.json) · [Checks](../tools/independent_examples.py) · [Patch notes](../CHANGELOG.md)

**HD39 contains a useful counterexample.** In two short lines, both the drawing and rubbing models put 羊 (*yáng*, sheep) first. In a third, the drawing suggested 豕 (*shǐ*, pig) and the rubbing suggested 亦 (*yì*). All three text predictions became 于 (*yú*) when the model could consult neighboring passages. That character appears twice elsewhere on the plate. The three predictions failed their acceptance checks.

The earlier edition distinguishes **母羊** (*mǔyáng*, ewe) in [39.6 and 39.20](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=129) from **長毛豬** (*chángmáo zhū*, a pig with long hair) in [39.13](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=130). The Mandarin expressions are our paraphrases of the proposed senses. The visual models only suggested broader labels. Their agreement cannot establish the animal’s sex or coat.

## Correcting the discovery list

A new translation would give an existing modern Chinese expression for a use of an oracle-bone sign that lacks an established modern interpretation. A blank archive label can have a history of published interpretations.

We reviewed all 50 positions from Huayuanzhuang East still in the previous screen of 403. These span **49 passages on 35 plates and 32 linked source groups**. We consulted Adam C. Schwartz’s [edition](https://doi.org/10.1515/9781501505294) after saving the predictions. The project had consulted this edition in earlier work. We kept its interpretations out of the training targets and vote counts.

| Reason to set a position aside | Positions | Example |
| --- | ---: | --- |
| Earlier word proposal | 36 | HD267 has an earlier ewe reading |
| Possible personal name | 9 | The subject of the survival question on HD157 |
| Uncertain correspondence | 5 | The phrase after “already” on HD35 may span several written units |

HD490 has two gaps in one line. A proposed name and a word describing a jade object need different treatment. See [490.2 and note 589](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=392). Four matches required changing the local line number when looking up the edition. We used the date, adjacent words, participants, objects and counts to identify the passage.

| Local plate and line | Edition entry | Reason for the match |
| --- | --- | --- |
| HD157.9 | [157.8](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=197) | Repeated full question and prediction |
| HD198.12 | [198.9](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=223) | Day, jade gift and outcome |
| HD203.9 | [203.11](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=226) | Presentation of jades, with the individual sign boundary still open |
| HD449.5 | [449.6](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=369) | Day, ancestor and aromatic wine |

The original pig suggestion on **HD267** remains in the experiment history. [267.4 and 267.5](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=273) already propose a ewe. The two entries share one object. [421.1 and 421.2](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=357) carry the same proposed animal sense. One neighboring sign there differs between editions. We preserved local labels and excluded the reviewed positions individually.

The working screen now contains **353 positions in 300 linked groups**, including 255 positions on longer lines. Of 157 archive codes, six have at least eight independent groups. Five show at least three patterns of surrounding words in the first selected eight. One method passed on one sample. No candidate survived the wider test. The remaining positions still require source checks.

## The cost of relying on other passages

Three networks learned to compare the masked line to other usable passages on the same object. We removed duplicate and overlapping lines. Each companion supplied at least five assigned signs. The systems could use topic information and copy a likely label. We used identical weights and held the local line fixed while switching the other input off, supplying the real lines or substituting lines from another source.

| Exact first choice | Trials | Line alone | Same plate | Different plate |
| --- | ---: | ---: | ---: | ---: |
| Any qualifying other line | 2,209 | 751 | 952 | 711 |
| Answer visible in another line | 993 | 400 | 628 | 395 |
| Long lines, no answer or spelling variant visible | 513 | 164 | 152 | 147 |
| Rare answers in that last group | 38 | 1 | 1 | 1 |

Rows overlap. In the 513 harder cases, the change recovered 29 answers and lost 41. A paired resampling of linked groups gives a 95% interval from −5.70 to +0.87 percentage points. The effect in this subset is uncertain. A second line can suggest where to inspect an inscription. It supplies no additional independent witness.

## Repeating the rare-sign result

We retrained twelve networks from fresh initializations. Two new folds held out the previous training roster in turn, grouping related views together. Each fit used the other fold and the earlier test partition. The 3,655 calibration positions remained separate. Earlier settings were reused. These are repeated checks inside one collection.

| Method | All 23,326 | Rare 2,110 | Rare in top five |
| --- | ---: | ---: | ---: |
| Fill the center | 7,520 | 158 | 322 |
| Predict neighbors | 6,850 | 250 | 473 |
| Combine with frequency | 8,190 | 133 | 293 |
| Balance by character | 7,923 | 217 | 429 |

Rare means one to fifteen training examples in the corresponding fold. The balanced model recovered 71 rare answers that the direct model missed and lost 12. The outward score alone recovered 133 and lost 41. That larger net gain comes with a loss on the overall sample. Among 563 positions with only one to three training examples, the outward score passed its threshold five times and all five were wrong.

## Varying the references

A separate comparison withheld entire spelling families from central answer training. The masked examples could still contain those signs elsewhere. Three context encoders learned from 15,382 positions in 3,972 groups. The reference set had 3,249 positions for 347 labels. Of 5,355 test positions, 625 had no available exact answer.

For 1,544 unfamiliar but available answers, four references per label gave 154 correct first choices. Expanding to four through twelve per label gave 184. Literal matching of the words around the gap gave 200. For labels with only four examples, the larger competing sets cut correct results from 10 to 4 of 62.

We then required eight reference groups per label. This left 235 labels and covered 66 of 70 unfamiliar answers with eight query groups. The model improved from 17 to 21 correct first choices when the budget rose from four to eight. Literal matching gave 24. Requiring a different matching reference for every query gave 15 for the model and 25 for literal matching. These are comparisons of archive labels. A best match cannot settle the modern reading.

## A strong image result with a known history

The project previously discussed the recorded form 𮁧. The new whole-image test compared it with 冊 (*cè*) among 334 labels. The comparison came first for 8 of 9 drawings and 3 of 9 rubbings. The combined score put it first nine times. Two marks belong to H30674 and two views are incomplete. On only H30674 and H30683 did both component tests pass with two different cuts. With known compounds, the tests detected a 冊 (*cè*) component in 8 of 12 examples of 典 (*diǎn*) and a 示 (*shì*) component in 3 of 14 examples of 祀 (*sì*).

The grammar comparison ranked 冊 176th of 347 for the form and 231st for the reserved known examples. Five of the eight available references shared the preceding word 爯 (*chēng*). Adding a known close parallel after inspection could move the result up to 21st. That substitution measures sensitivity to reference choice.

[Guo Jingyun, p. 33](https://schina-publication.hkust.edu.hk/sites/default/files/pubs/Jour-08.2.A01.pdf#page=33) treats the form as a 祭冊 (*jìcè*), a ritual record. [Feng Shengjun, examples 8 and 10](https://www.fdgwz.org.cn/Web/Show/1236) discusses a prescribed ritual procedure. [Cai Zhemao](https://www.fdgwz.org.cn/Web/Show/536) also reports the contrast between older and current ritual practice. The test cannot distinguish those senses. This is a retrospective comparison.

## Replaying H5280

An adjusted outward score favored the recorded comparison label **𣍦** (*kuàng*) after the source audit. The model had seen that label only once, on H17928. It appeared among the top five in six of the first eight groups. Across eleven groups the first choice changed in three of four tests that omitted a wording pattern.

We tried every selection of eight from those eleven groups. The same candidate passed 35 of 165 times. Allowing different representatives of one linked group yielded 55 passes in 405 checks. These selections share material, so their fractions measure sensitivity.

The stricter rule requires the same answer to pass on the original eight, on all available groups and on at least three quarters of the smaller sets. We tested all selections up to 192 and sampled 192 unique selections for larger families. For the balanced method on 112 known families, the earlier rule kept 39 results, 34 correct. The stricter check kept 15, all correct. With the answer family deliberately removed, false passes fell from 17 to 3. This rule was designed after observing a failure and needs a fresh test. **No new translation was confirmed.**

The [previous study](words-around.md) describes the original scores. The aggregate file contains counts and ranks. Source images, full transcriptions, private verification records and trained weights stay in the archive.
