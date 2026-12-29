# A numeral as a control for apparent changes of meaning

[Research guide](README.md) · [Notebook 43](../notebooks/43-neighbor-control.ipynb) · [Aggregate results](../results/V6-neighbor-control.json) · [Patch notes](../CHANGELOG.md)

**Four examples of a divided sign precede 犬 (*quǎn*, dog). Four similar forms occur in different settings.** The model picked that split out of all 35 equal divisions. A known numeral, 十 (*shí*, ten), shows how a change in the next word can create the same result without changing the meaning of the hidden sign.

## The known-sign test came first

We hid each target and used up to seven positions on either side within the same inscription. Training covered 11,540 examples of 281 spellings from 4,122 linked source groups. We kept the sources for training, grammatical contrasts, word retrieval and open examples separate. Held spellings were also masked in surrounding text. We removed 113 potential training examples with repeated context patterns.

Three positional encoders and three convolutional encoders learned to identify a hidden spelling and bring contexts of the same spelling closer. Each training step sampled four examples per spelling for 48 spellings. The models saw no plate numbers, images or published interpretations. The scores below use the mean of six cosine similarities.

| Task | Literal matches | Model average | Interpretation |
| --- | ---: | ---: | --- |
| Group a use of a known sign | 130 / 136 | 126 / 136 | Compare each case with other cases of each role |
| Recover the exact spelling | 35 / 158 | 46 / 158 | First place among 29 labels, four references each |

The first task uses grammatical cues to label two roles for each of 卯 (*mǎo*), 丁 (*dīng*), 伐 (*fá*) and 來 (*lái*). A method given the line boundaries alone scored 98 of 136. These tests reflect the cue definitions as well as the learned grammar.

For retrieval, 447 held-out groups supplied 116 references and 331 queries. Fifteen spellings supplied 173 queries for setting a margin. Fourteen other spellings supplied 158 final queries. We used the weakest winning margin across the six models and required it to exceed every calibration error, including trials with the answer removed.

All six models agreed on 17 correct answers and five errors. They still agreed in seven of 158 trials with the right choice removed. Only two answers survived the margin rule, both correct. With the right answer removed, none survived. This small number of acceptances gives little evidence about future reliability. 夢 (*mèng*, dream) ranked first 11 times in 12. The illness sign 疒 did not reach the top five in any of seven tests.

## The split on the disputed form

| Context | Plates |
| --- | --- |
| Before the archive label 犬 | H2585, H14331, H15600, H15603 |
| Other contexts | H17007, H17234, H17237, H17238 |

We treated the eight positions as an exploratory comparison. H17232 lacks the clear crossbar in the comparison drawings. H17248 has extra top strokes and a different sign later in the line. Neither supplied a vote. The animal on H15603 is uncertain. Dropping that plate left six of seven individual matches and two of 35 divisions scoring at least as well as the proposed split.

We used two scores. The **split score** subtracts the mean similarity of 16 cross-group pairs from the mean of 12 within-group pairs. The **individual score** compares each item with the other three members of its group and with all four members of the other group. Ties receive no credit. The final two rows are additional sensitivity checks.

| Inputs | Cases closer to their own group | Divisions scoring at least as well, including this one |
| --- | ---: | ---: |
| All surrounding text | 7 / 8 | 1 / 35 |
| Both immediate neighbors hidden | 5 / 8 | 8 / 35 |
| Neighbors and boundaries hidden | 4 / 8 | 15 / 35 |
| Line boundaries alone | 6 / 8 | 12 / 35 |

H17234 was the one exception in full context. Because the neighbor defined the groups and also entered the model, this result alone cannot establish distinct senses. The count of divisions is descriptive. It is unsafe to read it as a probability of discovery.

## A control with an unchanged numeral

H1345 uses 十牛 (*shí niú*, ten cattle). H32070 places 十 before 羌 (*qiāng*). The number remains ten. After observing the split, we used all six eligible examples before 牛 and ten elsewhere. All ways to select four per side produce 3,150 overlapping selections, drawn from **16 source groups**.

| Diagnostic on those selections | Full text | Neighbors and boundaries hidden |
| --- | ---: | ---: |
| Proposed split alone at the top | 3,148 | 38 |
| At least seven individual matches | 20 | 168 |

Only six selections met the seven-match criterion in both conditions. A stronger split and more individual matches are different requirements. No full-text numeral selection equaled the disputed sign’s separation in size. In another exploratory control, 小 (*xiǎo*) before 牢 (*láo*) reached that separation in 302 of 3,150 selections. These figures describe overlapping subsets, with no independent replications implied.

## Prior readings and the decision

[Song Zhenhao, pp. 12–13](https://www.xianqin.org/data/zhhsong_jibingyiliao_20070207.pdf#page=12) groups H17238 and H17232 with other forms and reports Zhong Baisheng’s interpretation 尳 (*gǔ*, a knee ailment). [The Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=56834&la=1) supplies the later word sense. Its application to the inscription remains disputed.

[Wang Ning](https://www.fdgwz.org.cn/Web/Show/1073) discusses 苦 (*kǔ*, suffering) in related contexts. [Liu Ying, p. 29](https://chinese.nccu.edu.tw/upload/35/doc/3651/%E9%97%9C%E6%96%BC%E7%94%9F%E8%82%B2%E5%8D%9C%E8%BE%AD%E7%9A%84%E5%B9%BE%E9%BB%9E%E8%A8%8E%E8%AB%96.pdf#page=3) reviews and questions Zhang Weijie’s interpretation involving 脘 (*wǎn*, stomach region) in another childbirth passage. Neither provides a second independent confirmation for H17238. We consulted the publications after scoring and kept them out of the model.

The earlier review flagged 30 possible participants and 49 uses needing comparison with published ritual readings. That left 196 positions from 275. We placed the four other contexts in this study on hold, retaining **192 positions on 178 plates**. The largest remaining provisional group has six linked sources. The discovery rule requires at least eight, at least three constructions, agreement across rubbing, drawing and grammar, and a separate check for earlier readings. No new translation passed.
