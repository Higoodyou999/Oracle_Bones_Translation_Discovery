[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-43.json)

# Jade gifts and the sign beside a hand

**V5.7.2** · Two missing character labels led us to **琡** (*chù*), a ceremonial jade. The best evidence is the choice of gift on HD198. One proposal names a disc, 璧 (*bì*). Another puts the unknown sign in exactly the same position. Its drawing looks like a hand beside a two-part object.

We recorded 琡 as the candidate for both HD198 and HD195 before looking up these passages. [Chén Jiàn, examples 24–26](https://www.fdgwz.org.cn/Web/Show/902) had already connected the forms and proposed that they could refer to the same object as a simpler jade sign. His argument for the word 琡 draws on the physical shape of a jade axe and the history of words for these objects. The model had examples labelled 琡. It helped recover an existing interpretation. The precise kind of jade and its Shang name are still debatable.

## A choice of gifts

| Passage | Suggested reading | Meaning in context |
| --- | --- | --- |
| [HD198.9](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=223) | 惠〔琡〕肇丁 · *huì chù zhào Dīng* | Choose a jade tablet for Dīng. This proposal was set aside. |
| [HD198.10–11](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=223) | 惠璧肇丁 · *huì bì zhào Dīng* | Choose a jade disc for Dīng. A differently worded disc proposal is marked as used. |
| [HD195.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=219) | 肇婦好〔琡〕 · *zhào Fù Hǎo chù* | Give Lady Hao a jade tablet. A separate travel note may follow. |
| [HD296.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=298) | 入〔琡〕 · *rù chù* | Would a contribution of ceremonial jade please the recipient? |

The tablet charge is twelfth in our HD198 archive record. The printed translation numbers it 198.9, although an earlier note points to 198.12. The wording and images identify one occurrence. On HD195 the use mark may belong with a proposal to escort Lady Hao inside. [HD37.20](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=125) offers a parallel with three objects and travel. It is a published comparison outside the local paired images.

The character is pronounced *chù* in the [Ministry of Education dictionary](https://dict.variants.moe.edu.tw/dictView.jsp?ID=63650). Other modern character lists give [*shū*](https://www.hanyuguoxue.com/zh-hant/zidian/zi-29729), as in the earlier archive entry. Both are modern reference readings. This study does not reconstruct the Shang pronunciation or apply a later size standard to the finds.

## The hand and the bird

In the drawings, each hand form found the other ahead of any named candidate. The entire image resembled 啟 (*qǐ*, open or clear). When the two sides were separated, the left part contained two spaces like a form labelled 琡. An early rival was 酉 (*yǒu*). Its strongest example on H13124 included a line running out to the edge of the fragment.

| Record | Left part, original gallery | Excluding edge cases | Also exclude HD490 | Grammar rank of jade |
| --- | ---: | ---: | ---: | ---: |
| HD198 | 1 | 1 | 9 | 1 |
| HD195 | 2 | 1 | 3 | 10 |
| HD296 | 1 | 1 | 1 | 4 |

The first three columns give ranks of **琡** in the drawing comparison. Lower is better. HD490 supplies the best reference for both hand forms, so the two matches share a weakness. The earlier rubbing-only comparison ranked 琡 85th and 61st. A modern drawing may reflect a prior interpretation.

HD296 was a **follow-up after reading the study**. The local archive labels the sign 雇 (*gù*). The printed edition transcribes it as 瑦 (*wǔ*) and interprets it as 琡. [The later word 瑦](https://dict.variants.moe.edu.tw/dictView.jsp?ID=92499&la=0) can denote a stone resembling jade. Its left part matched H32420, a different reference. The right part ranked 隹 (*zhuī*, bird) third. We have kept all three written forms separate.

To check the method we added bird drawings beside 2,175 known forms. After filtering, the correct left label came first 1,285 times. There were 8 correct calls among 11 examples of 琡 and one false call on 黹 (*zhǐ*). The combinations are artificial. A comparison with [HD180.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=208) also matters because a disc and a tablet are named together. [HD427.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=359) gives another example with the recipient explicit.

## Thickness or material?

The modifier in [HD490.2, note 589](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=392) permits two readings. **厚璧** (*hòu bì*) describes the thickness of the disc. **玗璧** (*yú bì*) would describe the stone, following [Shí Bīng](https://www.fdgwz.org.cn/Web/Show/310). Both fit the grammar. A near match on H19723 was reciprocal in the drawing and combined searches, but that inscription ends at the sign. We cannot infer the stone’s origin.

On HD180.3 the short ring with projections can be expanded as **牙璧** (*yá bì*, toothed disc). The [published comparison](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=68) carries most of the weight. Searching for the ring inside larger drawings put 璧 only thirtieth. In a reverse search with 425 known parts, a related compound came first 45 times and in the first five 174 times. The model is weak at finding a whole sign from one part.

## What the tests ruled out

- Two neural networks learned to separate touching forms. Of 963 simulated pairs, 618 actually touched. On the touching subset, mean accuracy on distinct ink pixels was 98.79% against 89.35% for a centre cut. Across all pairs the rates were 99.21% and 91.34%. On real horizontal compounds an expected part ranked first in only 186 of 598 comparisons.
- Two image encoders compared separated pieces with 12,818 examples from 1,045 labels. On 2,177 simulated contacts, the edge filter recovered 26 and lost 22 correct answers, for 1,272 correct. It lost nine correct answers overall on isolated signs. It remains an experimental check.
- Fifteen text models tested 78,300 masked positions in five folds separated by object family. They recovered 47,564 categories. The jade category had 8 correct among 30 known positions and 48 false calls. Only two folds chose jade first on HD198. Covering 往 (*wǎng*, go) on HD195 raised jade from tenth to eighth.
- The same-shell search retrieved the known disc on HD198. On other bones it missed all 22 known jade tests. Just one had a suitable jade option in the comparison pool. Both competing readings need stronger evidence.
- We rechecked 5,447 unaltered decisions before changing the context. Three [HD203 cattle questions](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=225) flipped from animal to jade when a count was hidden. Inserting ten in the HD198 wording flipped the answer the other way. The model overuses a clue. These altered inputs are never counted as inscriptions.

With supplied boxes and the disputed positions hidden, both rubbing and combined views recovered all three gift lines on HD198. Both skipped two boxes on HD195. The reader retains the checked order.

## In the reader

Eight ranked cases cover 65 positions, 13 passage drafts and 25 new dictionary phrases. The dictionary now has 551 entries. The comparisons show the original labels, modern pinyin and the English consequence of each reading. All 17,150 base rankings remain available. No newly deciphered sign has been claimed.
