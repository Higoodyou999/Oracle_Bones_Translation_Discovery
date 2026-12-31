# Source audit for the shared-collection experiment

[Research](README.md) · [Study](shared-sources.md) · [Methods notebook](../notebooks/69-shared-sources.ipynb) · [General source register](sources.md)

**Access review on 31 December 2026.** We checked [Liu et al., AlphaOracle](https://doi.org/10.1016/j.xinn.2026.101462), its [supplement, particularly Table S3 and the training description](https://arxiv.org/html/2607.17849v1), and the authors’ [versioned list of sources](https://github.com/Yuliang-Liu/AlphaOracle/blob/8ee5c2d5df15661306a26806362e974db76e39b5/README.md#data-sources). A shared title is weaker evidence than the same edition, and a shared edition still leaves the train/test assignment to establish.

## The thirteen rows in Table S3

| Source named by the authors | Use in Project Oracle | What the check establishes |
| --- | --- | --- |
| [HUST-OBC](https://github.com/Pengjie-W/HUST-OBC) | Controlled image training, search and omissions | Local [release](https://figshare.com/articles/dataset/HUST-OBS/25040543) indexed by subfolder. X and L were eligible for fitting. Only labelled forms entered the training bank. |
| [EVOBC](https://github.com/RomanticGodVAN/character-Evolution-Dataset) | Historical visual training and reference | The local study used 2,017 bronze training tiles across 80 headings and a 15,203-image bronze gallery. We did not train on all historical scripts. |
| [OBIMD](https://huggingface.co/datasets/KLOBIP/OBIMD) | Main paired images and local passages | 10,077 plate records available locally. Related views travel together. A catalogue heading can have multiple contextual uses. |
| [Anyang detection data](https://jgw.aynu.edu.cn/home/down/detail/index.html?sysid=3) | Locate and check positions | 9,306 annotations contain 52,429 boxes. The 853 overlapping annotated images were byte-identical to the local counterparts. There were 4,203 mutual box matches, 156 at unmapped positions. No extra independent witness was awarded. |
| [Jiaguwen Heji](https://jgw.aynu.edu.cn/home/zl/index.html) | Partial, through existing plate records | 9,913 H records in OBIMD. The other 164 HD records are separate. Our coverage is smaller than the authors’ complete catalogue. |
| [Classical-Modern](https://github.com/NiuTrans/Classical-Modern/tree/4e746ea9fa99c3c0d7051c45397330bef7b0962d) | Catalogue and title matching | We checked 2,360 chapter records across the 24 titles, then used attributed local text editions. We did not import their modern translations or assume identical segmentation. |
| Shuowen Jiezi | Alternative [Wikisource edition](https://zh.wikisource.org/wiki/說文解字) | The repository cited in Table S3 was unavailable. The alternative supplied 9,348 extracted entries under 9,334 headings. Counts differ from the cited resource. |
| [Jiaguwen Moben Daxi](https://eoracle.asia/) | Locating and visually checking printed pages | OCR helps locate records. The site cautions about rare signs. A sheet, its OCR and a drawing copied from that sheet are one source chain. |
| [Jiaguwen Jiaoshi Zongji](https://rwsk.zju.edu.cn/2009/1103/c2039a170333/page.htm) | Bibliographic identification | No reproduction of the authors’ annotated digital collection. |
| Jiaguwen Jingcui Shiyi | Bibliographic identification | No alignment of the authors’ modern translations and no use as training targets. |
| [Oracle-bone studies papers](https://jgw.aynu.edu.cn/home/wx/index.html) | Selective prior-work checks only | The catalogue returned a maintenance notice. The paper collection and search index in the authors’ system were unavailable. |
| Guwenzi Gulin | Bibliographic identification | The original digital book collection was unavailable. No crops or assigned labels were claimed from it. |
| Jiaguwenzi Gulin | Bibliographic identification | The original digital dictionary was unavailable. The alternative Shuowen material remains a separate resource. |

The versioned README also names individual books, image websites and later scripts. Some are upstream of released image collections. Counting them again as independent evidence would inflate support. The software licence of a repository does not confer permission to redistribute underlying books or scans.

## The image audit

We found 140,053 image records in the local HUST-OBC release. The local layout yielded 77,064 labelled images and 62,989 unlabelled images. Table S3 reports 77,075 and 62,978. The total agrees and the partition differs by eleven. We preserved local labels and handled nested headings explicitly. We did not move eleven records to force agreement.

- X denotes the New Compilation of Oracle-Bone Inscriptions. L is the six-digit index. H and Y denote HWOBC and Yinqi Wenyuan. They share one vote in the last agreement test.
- We screened byte duplicates, reflected high-similarity pairs, conflicting headings and plate references. The final comparison omitted another 12,212 G drawings from Guoxue Dashi because historical shelf marks can point back to objects under study. The resulting search used 57,277 drawings under 1,761 headings. It cannot guarantee that every surviving book is independent.
- The unlabelled side retained 60,696 comparison images in 7,274 catalogue bins. A bin is a source identifier. It does not establish that every item is one ancient sign or that its reading is unknown in the literature.
- Across two printed-page checks, 228 pages were directly reused, 62 matched bytes we already held and 21 new scans were retained. The local reader links 43 plate records to 41 separate sheets. Nineteen plate locations were checked on the sheet. Other pages are clearly marked as search leads. No scan supplied an automatic label.

## Transmitted texts and sound

The 24-title comparison used the corpus list from AlphaOracle. Eleven titles already had local text. We acquired 369 distinct, attributed sections for thirteen further titles and the later dictionary. A pre-existing Shijing source supplied a 25th comparison title. The corpus includes texts much later than the oracle bones. A revision, linked history, rights statement and source hash accompany acquired sections. Wikisource contributions are subject to [Wikimedia terms](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use) and their [attribution and share-alike conditions](https://creativecommons.org/licenses/by-sa/4.0/).

After normalization, 465 of 480 text records supplied 909,730 unique three-character sequences. Multiple editions and editorial notes can share material. Adding later context to four known-sign checks fixed one first choice and lost five. It has zero weight in production. The dictionary displays the later comparison with its source and keeps Mandarin pinyin separate from Old Chinese reconstruction.

## What can be compared with published work

[AlphaOracle](https://arxiv.org/html/2607.17849v1) reports 23.1% top-one for its 88-character simulated morphology task, 56.1% for restoration and 95.2% for contextual reranking. The tasks differ in which clues and candidates they supply. We could not establish the exact same held membership and candidate lists. We used the source collections without importing its predictions or claiming a model win.

[Wang and Liu](https://www.nature.com/articles/s40494-026-03164-5) report 31.6% per image and 52.4% after pooling a character’s images. Their [protocol](https://www.nature.com/articles/s40494-026-03164-5_reference.pdf#page=4) uses a frozen encoder, 37,068 gallery images and 16,081 held-out queries. Our trained encoder, sampling procedure and images differ. Some label families were familiar during training. Pooling assumes that someone has already assigned the images to the right groups.

| Local HUST-OBC comparison | First choice | Interpretation |
| --- | ---: | --- |
| Per image, main partition | 10,532 / 16,055 | 36,169 reference images, 1,781 possible labels. The gallery retains at most 30 images per heading. |
| Same partition outside training families | 8,224 / 12,681 | The answer still appears in the gallery. |
| Grouped queries, known membership | 1,498 / 1,699 | Eighty-two labels lacked a separate query. |
| Cross-edition search with answer present | 15,906 / 31,050 | Reference images come from H or Y. Queries come from X, L or G. |
| Cross-edition search including missing answers | 15,906 / 39,048 | 7,998 queries could not have a correct answer in this gallery. |

This cross-edition comparison is an earlier known-label diagnostic. The final open-sign comparison excludes G. Object overlap can remain even when edition names differ. The [aggregate tables](../results/V7.7-pairs.json) also give two alternate hash partitions and screened subsets. None of these figures measures the probability that a proposed translation is correct.

## Public material

The public release contains methods, references, aggregate test results, anonymous count patterns and small verification programs. Images, source texts, object-level model outputs, local file locations, weights and the private reader remain outside this repository. We applied the more restrictive terms where release notices differed.
