# Rare signs in passages with real gaps

[Research guide](README.md) · [Notebook 25](../notebooks/25-rare-readings.ipynb) · [Measurements](../results/V6-rare-readings.json) · [Patch notes](../CHANGELOG.md)

**H4493 remains unresolved.** Two similar drawings led us to compare two possible readings. A change to the spacing before the month alters which reading the grammar model favors. The shape of the disputed sign is a poor match for either proposal.

## The question behind the two readings

A modern translation may take several characters. The same graph can also represent different words in different contexts. For example, the [Chinese University of Hong Kong dictionary](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E8%87%AA) describes three uses of 自 (*zì*). H11506 uses it for 鼻子 (*bízi*, nose). On H24951 a king acts 親自 (*qīnzì*, in person). On H24228 it means 從 (*cóng*, from). In a separate practice, a scribe can combine multiple units in one space, called 合文 (*héwén*). See the [Academia Sinica discussion of combined writing](https://www11.ihp.sinica.edu.tw/storage/w2_file/3752EgTTjTw.pdf#page=15).

On H4493 the proposals compete for the **same position**. No evidence establishes that the scribe meant both. The text mentions a date and the eighth month. On H8032 a visually similar graph occurs in a different sentence with a reference to ten cattle. We tested [宜 (*yí*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%AE%9C) in the sense of presenting meat in a rite and [尞 (*liáo*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%B0%9E), compared with modern 燎, burning an offering.

| Test on H4493 | 宜 | 燎 | What changes |
| --- | ---: | ---: | --- |
| Grammar on one object | 9 | 13 | The date and nearby passages are visible |
| Drawing | 560 | 607 | Only the drawn form is visible |
| Rubbing | 714 | 592 | Only the impression is visible |
| Joint model | 505 | 646 | A possible second source can contribute |
| Grammar with H8032 | 5 | 1 | A separate model assumes a common word |
| Same pairing with a possible gap before the month | 2 | 3 | The missing position changes the preferred reading |

Ranks run from 1 to 841. The first and last language tests use different models. In the paired experiment the training material contained 29 groups for 宜 and 127 for 尞. We repeated the fit with equal label weights, removed four influential groups and tried both changes. All four fits missed all four hidden 宜 pairs at first choice. The primary fit recovered 7 of 14 尞 pairs. A forced choice between only two alternatives conceals the other possible readings.

[吳俊良 and 黃競新, p. 24, note 31](https://yuzhen.weebly.com/uploads/3/0/0/9/30093497/%E7%BE%BD%E7%8F%8D%E7%94%B2%E9%AA%A8%E5%8F%A4%E6%96%87%E5%8C%96%E7%A0%94%E7%A9%B6%E5%AD%B8%E6%9C%83%E5%B9%B4%E5%A0%B1%E7%AC%AC%E4%B8%80%E5%8D%B7%E7%AC%AC%E4%B8%80%E6%9C%9F.pdf#page=36) raise the possibility of a personal name. This interpretation entered the review after the first prediction. It supplied no training labels. [Yáng Yùyàn’s classification table](https://cdp.sinica.edu.tw/zip/temp/yyuyen.pdf#page=84) places H4493 in 賓三 (*Bīn sān*) and [H8032](https://cdp.sinica.edu.tw/zip/temp/yyuyen.pdf#page=131) in 賓一 (*Bīn yī*). Both belong to period I. These are writing groups. A catalogue number cannot establish a tomb or a scribe.

## Shape evidence across objects

The two drawings retrieved one another first in a search of 51,764 positions. Their rubbings ranked one another 26th and 31st. Removing overlap with neighboring boxes preserved the drawing result and moved the rubbing ranks to 57 and 103. A similar second unknown can help locate another example without identifying its meaning.

For each proposed word we then retrieved a labelled training example. Its rubbing and drawing had to be from the same occurrence. We applied exactly the same retrieval to known controls. In the next table a large fraction means the disputed image has **weak visual support**. The controls may share source groups.

| Disputed position | Label compared | Known examples with stronger image matches | Limiting evidence |
| --- | --- | ---: | --- |
| H4493 | 宜 *yí* | 26 / 26 | The pair depends on a disputed word boundary |
| H4493 | 燎 *liáo* | 57 / 57 | The rubbing and the drawing are both poor matches |
| H32742 | 燎 *liáo* | 55 / 57 | The drawing ranks fourth and the rubbing ninth |
| H3140 | 祼 *guàn* | 32 / 33 | Grammar ranks this wine-offering reading 405th |

The image library uses 35,427 positions in 5,106 training groups after withholding a disputed group. It selects up to three different source groups per label. For the closest-match column the drawing weight is 0.65 and the rubbing weight 0.35. The paired models can also compare the hidden-word context of that exact example. Source codes and external translations cannot vote for a reading.

## Tests before ranking

The original 496 spellings grew to 841. Rare labels are fixed to the original words seen in three to ten training groups. The broader training set contained 35,447 positions across 5,107 groups. We split 792 development groups into 554 for second-stage fitting and 238 for selection. The first test had 8,082 positions from 1,175 other groups. Earlier studies have used this test panel.

On the original rare subset, recovery progressed from 270 to 284, then 291 and finally 292 of 363. The last step gained three answers and lost two. The number of distinct rare spellings recovered fell from 140 to 139 of 163. The top-five count improved from 332 to 337. Of 66 forms unseen in training, both recovered 28.

The cross-bone model searches by drawing and rubbing alone, with weights of 0.8 and 0.2. It can then use the two masked contexts. We found that an opening marker had been hidden on just one of H35459 and H35536. This had made repeated wording look different. The filter now checks aligned words in the archival and visible versions. That removed 467 of 3,293 test pairs. With a shared word supplied as an assumption, the learned grammar combination recovered 14 of 87 rare pairs. A simple average recovered 16 and a mismatched second context recovered three.

In Huayuanzhuang East, rare recovery rose from 30 to 35 of 43. Connecting the source groups through retrieved images placed 42 positions, including all five gains, in one connected set. Searching only across collections gave 32 of 43, compared with 33 with the second input disabled. The [notebook](../notebooks/25-rare-readings.ipynb) repeats these checks on the original groups and on the linked sets.

## Tests beside actual unresolved signs

We reserved a further 1,153 groups containing gaps, kept them out of fitting and hid a known sign in the same line as a real gap. The separate test covers 8,171 positions. Original, reflected and repeated image checks were applied. Some underlying plates had appeared in earlier archive work. We fixed the evaluation and model selection rules before scoring these positions.

| Method | All correct / 8,171 | Rare correct / 371 | Rare in first five / 371 | Wrong rare calls across all positions | Unfamiliar form / 176 |
| --- | ---: | ---: | ---: | ---: | ---: |
| One plate | 7,479 | 269 | 332 | 145 | 75 |
| Cross-bone comparison | 7,500 | 270 | 335 | 157 | 79 |
| Library with extra rare weighting | 7,453 | 283 | 342 | 200 | 75 |
| Library at observed frequencies | 7,492 | 262 | 339 | 130 | 82 |

Wrong rare calls count incorrect rare guesses even when the correct word is common. No model improved rare recovery without a tradeoff under the recorded rule. The reader shows the joint model as a comparison. It cannot promote a translation.

Among 29 hidden 宜 and 尞 examples from 21 groups, the joint model recovered 28 and grammar alone recovered two. The model read 尞 as 朱 (*zhū*) on H30299. Thirteen of 14 宜 examples belong to Huayuanzhuang East. All 15 尞 examples come from the other collection. These tests cannot isolate writing style from the choice of word.

## New words

There are **no confirmed translations** in this study. Nine preliminary matches in 1,914 unresolved positions reduced to eight source groups and six form families. Only one position had enough context. None of the selected partners passed the preliminary tests from its own side. A strict filter retained 533 of 8,171 gap-line controls without a mistake but included no rare or unfamiliar forms.

The local reader ranks H32742 first and H3140 second for further inspection. A label must hold up across different wordings and independent objects. The reader presents each drawing with its rubbing and identifies the plate, passage and sign. Each plate is checked for grammar, drawing, rubbing and sufficient text. H4493 stays outside the ordinary-word list. No catalogue transcription has been replaced.

The [aggregate measurements](../results/V6-rare-readings.json) contain enough information to repeat the arithmetic and group resampling. Raw images, full readings and fitted weights stay in the local archive. See [source restrictions](sources.md).
