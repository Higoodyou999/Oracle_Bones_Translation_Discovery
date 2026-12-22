# Sources, scope and verification

[Home](../README.md) · **[Patch Notes](../CHANGELOG.md)** · [Research](README.md) · [Results](../results/README.md)

## What is tracked

The repository contains a retrospective history, selected case analyses, aggregate measurements, a chart and small Python tools to reproduce and check those measurements. The local archive holds the underlying material and the working inscription reader. This repository can be checked without access to the archive.

The original source labels, modern reference mappings, model predictions and editorial interpretations are separate layers. Position IDs identify occurrences. A catalogue form ID groups occurrences for comparison. Similarity clusters remain provisional. A missing ID does not establish a new form.

## Research materials

These links identify sources recorded in the archive. The table distinguishes the primary inscription collection from other resources catalogued during acquisition. Inclusion in the inventory does not imply that a resource trained every model.

| Material | Role and handling |
| --- | --- |
| [OBIMD](https://huggingface.co/datasets/KLOBIP/OBIMD) | Primary paired inscription material. The archive records conflicting research-only and CC BY terms. The source material remains local pending clarification. |
| [HUST-OBC](https://figshare.com/articles/dataset/HUST-OBS/25040543) | Isolated glyph reference material. Some samples share origins with other collections. |
| [EVOBC](https://huggingface.co/datasets/HaisuGuan/EVOBC) | Historical glyph references. Language and organization variants overlap. |
| [OBWX](https://zenodo.org/records/20037584) | Additional reference collection. Check provenance and duplicates before combining sources. |

The archive keeps an item-level source register and a separate record of terms. This documentation repository includes no source image collection, bulk transcriptions, trained weights, private paths or credentials. No redistribution rights to external collections or models are granted here.

## Published readings

[V5.8.4](V5-Patch-54.md) checks [Liu Ying on Fu Hao, pp. 28–30](https://chinese.nccu.edu.tw/PageDoc/Detail?fid=5997&id=3651), [Lin on dividing lines](https://chinese.nccu.edu.tw/upload/35/doc/21095/%E8%BE%A8%E6%9E%90%E7%95%8C%E7%95%AB%E5%B0%8D%E9%87%8B%E8%AE%80%E5%8D%9C%E8%BE%AD%E7%9A%84%E9%87%8D%E8%A6%81%E6%80%A7.pdf#page=11), [Wang on a ritual involving dogs](https://www.fdgwz.org.cn/Web/Show/1073), [CUHK on the curled form](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%F0%A3%8E%86&sub=1), [Du on body terms](https://wxs.swu.edu.cn/__local/C/CF/DC/A81A00F35BF27F0709599ABBF67_FFA36616_77C26.pdf?e=.pdf#page=2) and [paired charges concerning illness](https://www11.ihp.sinica.edu.tw/storage/w2_file/3096YyKzMCS.pdf). The journal issue links to Liu’s article. [Tiānyǐtáng](https://eoracle.asia/) supplies other editions of the same specimens. Compare 09668, 19380, 19387, 19390, 20417, 20418, 21555 and 21610.

[V5.8.3](V5-Patch-53.md) checks [Ochiai’s printed table A](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=61), [the unfilled cell on H35574](https://www.ritsumei.ac.jp/acd/cg/lt/rb/577pdf/ochiai.pdf#page=62), [Peng on H35749](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7), [Eno’s ancestral names](https://scholarworks.iu.edu/iuswrrest/api/core/bitstreams/878d1381-140f-4697-8888-960705250eb8/content#page=17), [Su on an ancestor’s name](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/24_03.pdf#page=5) and [Wang on the cycle of rites](https://www.fdgwz.org.cn/Web/Show/2989). Compare [Tiānyǐtáng](https://eoracle.asia/) entries 42803, 42866, 42876, 42889, 42898 and 42900. The readings refer to the same objects and do not increase the witness count.

[V5.8.2](V5-Patch-52.md) checks [Tsai’s examples 30–36](https://www1.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=15), [plate 33](https://www1.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=49), [the title interpretation](https://www1.ihp.sinica.edu.tw/Publications/Bulletin/153/Article/763), [Liu’s competing interpretation as reported by Tsai](https://www.fdgwz.org.cn/Web/Show/536) and [Wang on H30391](https://www.fdgwz.org.cn/Web/Show/1483). [Tiānyǐtáng](https://eoracle.asia/) records 05072, 16269, 19394, 59956 and 60725 provide comparisons. These texts include the same objects. Published agreement cannot increase the count of independent bones.

[V5.8.1](V5-Patch-51.md) compares [CUHK on sacrificial 南](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=141), [the dictionary entry for 豰](https://dict.variants.moe.edu.tw/dictView.jsp?ID=71790&la=0&powerMode=2), [Zhao Cheng on 吳](https://www.cuhk.edu.hk/ics/clrc/scl_8/zhao_1.pdf#page=11), [Wang Ziyang on 以](https://www.ctwx.tsinghua.edu.cn/__local/9/E2/4B/64730A9110294F48D3B954288E0_3162DF66_941E6.pdf?e=.pdf#page=1) and [Zhang Weijie on royal service](https://www1.ihp.sinica.edu.tw/storage/w2_file/2818edwNiXV.pdf#page=66). [Tiānyǐtáng](https://eoracle.asia/) records 08979, 52080, 52632 and 51532 are especially relevant. The word 豰 comes from the index. Applying the name 吳 to the granary order is a separate proposal.

[V5.7.9](V5-Patch-50.md) compares [Adam Schwartz, HYZ 142.3–5 and note 262](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=188), [CUHK on H34296](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/ancient.php?start=91), [Cai Yunzhang on H34615](https://www.cssn.cn/skgz/bwyc/202405/t20240531_5755934.shtml) and [Yao Zhihao, pp. 37–39](https://s3.ap-southeast-1.amazonaws.com/web-content.fcu.edu.tw/wp-content/uploads/sites/43/2024/10/17151228/%E4%BA%BA%E6%96%87%E7%A4%BE%E6%9C%83%E5%AD%B8%E9%99%A2%E7%AC%AC15%E6%9C%9F.pdf#page=40). [Tiānyǐtáng](https://eoracle.asia/) records 51496, 51543, 51622, 51825, 51915, 53882 and 33648 distinguish possible matches from conflicting transcriptions. The short graph is indexed as T1. Its pronunciation and exact meaning remain unsettled.

[V5.7.8](V5-Patch-49.md) uses [Qiu Minwen, p. 135](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/13_06.pdf#page=7) on collective rites, [Cai Zhemao](https://www.fdgwz.org.cn/Web/Show/1223) on sequences of ancestors and the [Chinese University of Hong Kong entry for 乇](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E4%B9%87) on a possible reading as 磔. [Tiānyǐtáng](https://eoracle.asia/) identifiers 33332, 33356–8, 37971 and 42618–21 are the main comparison records. The proposed alternate spelling in [the H22648 discussion](https://www.bsm.org.cn/forum/forum.php?mod=viewthread&tid=4322) conflicts with that index.

[V5.7.7](V5-Patch-48.md) compares [Zhang Weijie, H2954, example 18](https://ejournal.press.ntu.edu.tw/index.php?act=Article%2Fpdf%2F9204%2Fdownload#page=15), [Li Zong-kun, examples 9–14](https://www1.ihp.sinica.edu.tw/storage/w2_file/3096YyKzMCS.pdf#page=8) and [Song Zhenhao on H13628](https://www.xianqin.org/data/zhhsong_jibingyiliao_20070207.pdf#page=3). The contrast in two questions about the eye depends on the reading of H6016, [Tiānyǐtáng](https://eoracle.asia/) record 13121. Compare [Zhang Yujin on 其](https://brill.com/view/journals/bcl/13/2/article-p365_4.pdf#page=1) and [the structure index](https://www.babelstone.co.uk/CJK/IDS.TXT).

[V5.7.6](V5-Patch-47.md) compares [HD416.4–5](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=354), [HD39.2–3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=128), [HD363.3](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=326) and [HD48.1](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=134) in Adam C. Schwartz’s edition. Check the grain marks against [forms 668 and 672](https://www.unicode.org/L2/L2015/15280-n4687-oracle-bone.pdf#page=77) and [CUHK’s entry for 登](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E7%99%BB). [The Palace Museum paper](https://www.dpm.org.cn/Uploads/pdf/4711/T00053_00.pdf#page=1) discusses Ding as the source. [Tiānyǐtáng](https://eoracle.asia/) uses 蒸 in entry 51938.

[V5.7.5](V5-Patch-46.md) checks the H30447 reading against [Wáng Zhènzhōng, figure 1.2](https://www.zywhyj.cn/Uploads/PdfFile/2023-04-11/6434e64ce0ef9.pdf#page=13), [the Heji concordance](https://eoracle.asia/) entries 60004 and 50984, and [Zhāng Bǐngquán, example 265](https://www1.ihp.sinica.edu.tw/storage/w2_file/3982HEUzYdw.pdf#page=21). [Academia Sinica](https://museum.sinica.edu.tw/exhibition/75/item/777/) and [CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E8%B1%95) illustrate why the belly and tail matter when comparing 犬 (*quǎn*) and 豕 (*shǐ*).

[V5.7.4](V5-Patch-45.md) compares [Wáng Ēntián on the eye under a cap](https://www.fdgwz.org.cn/Web/Show/2551) with a [competing interpretation as counting](https://www.academia.edu/145772528/), [Honold-Qi on a possible group name](https://edoc.ub.uni-muenchen.de/15316/1/Honold-Qi_Shaohua.pdf#page=157), and [a possible later addition to H6313](https://img.dpm.org.cn/Uploads/file/2025/03/12/1741766025TDXnRgWAk260.pdf#page=6). The closest parallels for the military wording are discussed by [Zhāng Yǔwèi](https://www.cl.ntu.edu.tw/uploads/root/%E8%87%BA%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%B8%E5%A0%B1/%E7%AC%AC%E5%85%AB%E5%8D%81%E5%85%AB%E6%9C%9F/01%E5%BC%B5%E5%AE%87%E8%A1%9B%E5%85%88%E7%94%9F.pdf#page=32) and in [the discussion of archers](https://case.ntu.edu.tw/blog/?p=46047).

[V5.7.3](V5-Patch-44.md) compares [the NTU reading of H29700](https://case.ntu.edu.tw/blog/?p=42916) with [Tiānyǐtáng](https://eoracle.asia/) entries 59138 and 56433, an [image index for 束](https://zidian.odict.net/zh-tw/857041251/jiaguwen/), and a [discussion of ancestral groups](https://www.fdgwz.org.cn/Web/Show/2589). The harvest proposal comes from [Schwartz’s translation of HD371, note 507](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=331). A [review of alternate readings for the looped form](https://nccur.lib.nccu.edu.tw/retrieve/79336/013101.pdf#page=104) concerns a related question.

[V5.7.2](V5-Patch-43.md) compares [HD195](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=219), [HD198](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=223) and [HD296](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=298) with [Chén Jiàn’s analysis](https://www.fdgwz.org.cn/Web/Show/902). For the proposed modifier in [HD490.2](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=392) compare [Shí Bīng](https://www.fdgwz.org.cn/Web/Show/310). The Ministry of Education supplies the dictionary readings of [琡](https://dict.variants.moe.edu.tw/dictView.jsp?ID=63650) and [瑦](https://dict.variants.moe.edu.tw/dictView.jsp?ID=92499&la=0).

[V5.7.1](V5-Patch-42.md) compares the readings on [HD35](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=122), [HD295](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=297) and [the joined fragments](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=342) with [Shí Bīng on 刊](https://www.fdgwz.org.cn/Web/Show/538) and [Qián Wéizhēn, p. 12](https://clc.thu.edu.tw/download.php?dir=personal_seminar&filename=8b62df8338f0e93fc6c6a2be423fd52b.pdf&title=#page=12). [Yù Suìshēng](https://wxs.swu.edu.cn/info/1024/1416.htm) discusses the grammatical roles of 田 in these hunts.

[V5.6.9](V5-Patch-41.md) compares [HD241](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=253), [HD467](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=378) and [Schwartz’s note on the written form](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=91). [Zhāng Wéijié, p. 36, note 3](https://wszg.xmu.edu.cn/pdf/%E5%8E%A6%E5%A4%A7%E4%B8%AD%E6%96%87%E5%AD%A6%E6%8A%A5%EF%BC%88%E7%AC%AC%E4%B8%89%E8%BE%91%EF%BC%89.pdf#page=43) cites Yáo Xuān on a reading 瘥. Compare [Chén Niánfú on 紐](https://fdgwz.org.cn/Web/Show/866). The Mandarin aids follow the dictionary entries for [瘥](https://dict.variants.moe.edu.tw/dictView.jsp?ID=64230), [瘳](https://dict.variants.moe.edu.tw/dictView.jsp?ID=64282&la=0) and [繆](https://dict.revised.moe.edu.tw/dictView.jsp?ID=1207&la=0&powerMode=0).

[V5.6.8](V5-Patch-40.md) compares [HD264 in Schwartz](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=270) with the [CUHK account of 𢓊 and 延](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%BD%B3), [a competing tradition for 徙](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%E5%BE%99) and [the dictionary entry for 㢟](https://dict.variants.moe.edu.tw/dictView.jsp?ID=84640). [Dù Fēng](https://wxs.swu.edu.cn/__local/C/CF/DC/A81A00F35BF27F0709599ABBF67_FFA36616_77C26.pdf?e=.pdf#page=18) discusses duration in medical expressions. [Wáng Zǐyáng](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=29) discusses the possible title on H3250. The travel transcription is from [Tianyitang](https://eoracle.asia/), entry 50515.

[V5.6.7](V5-Patch-39.md) compares [the six horse questions](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=217) with [Schwartz’s interpretation of the final sign](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=218). The named image search returned 震 and [䟴](https://dict.variants.moe.edu.tw/dictView.jsp?ID=104951). The [bronze index form](https://www.unicode.org/charts/PDF/U2B820.pdf#page=32) and the [dictionary comparison 䟔](https://dict.variants.moe.edu.tw/dictView.jsp?ID=104838) supply possible comparisons. None independently verifies the word.

[V5.6.6](V5-Patch-38.md) compares [the prediction on HD180](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=208), [Luó Huìjūn on ritual vocabulary](https://la.nccu.edu.tw/upload/35/doc/3602/%E5%8D%9C%E8%BE%AD%E3%80%8C%E5%8F%88%E3%80%8D%E5%AD%97%E5%8F%A5%E7%9A%84%E9%80%A3%E8%A9%9E%E7%94%A8%E6%B3%95.pdf#page=24) and [Wèi Cídé on the crossed figure](https://www.dpm.org.cn/Uploads/pdf/5004/T00034_00.pdf#page=1). The scan located 雨 (*yǔ*) before comparison with this passage. The edition prompted the search for 叀 (*huì*) on HD220.

[V5.6.5](V5-Patch-37.md) checks [Schwartz on the form of 金](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=89), [the two millet requests](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=232) and [Cài Yījìng on the role of the diviner](https://nccur.lib.nccu.edu.tw/retrieve/82389/102001.pdf#page=59). The eight labelled drawings all come from one series. The archive has no local positive control labelled 金.

[V5.6.4](V5-Patch-36.md) compares [Peng’s edition of H35749](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=7), [Su’s examples for 陽甲](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/24_03.pdf#page=5) and [CUHK’s food offering entry](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php?word=%F0%A9%9B%A5). Two drawings connected to H32663 shared an alternate title. The study tests source exclusions and the effect of reducing the number of references.

[V5.6.3](V5-Patch-35.md) compares [Schwartz on HD280](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=282), [Wang Ziyang on the figures](https://www11.ihp.sinica.edu.tw/storage/w2_file/3643WTGacxg.pdf#page=31), [Hong Yang on HD293](https://fdgwz.org.cn/Web/Show/294) and the [Ministry of Education entry for 娻](https://dict.variants.moe.edu.tw/dictView.jsp?ID=82318). One drawing restores damaged strokes. The registered image and the drawing are views of the same object.

[V5.6.2](V5-Patch-34.md) compares [CUHK’s normalization of the prayer graph](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%B1%AE), [an Academia Sinica study of ancestral groups](https://www11.ihp.sinica.edu.tw/storage/w2_file/3248gPFdjxZ.pdf#page=18), [the Palace Museum commentary on day names](https://www.dpm.org.cn/Uploads/pdf/4711/T00057_00.pdf) and [Li Fa’s study of a diviner’s name](https://wxs.swu.edu.cn/__local/4/7D/1C/2F7B2B29E56DC21F174C2E2039F_9229F6E6_1A04B4.pdf?e=.pdf#page=1). An index spelling and a scholarly discussion of the same object count as one physical witness.

[V5.6.1](V5-Patch-33.md) compares the [Yin Ruins concordance, figure 61](https://www.unicode.org/irg/docs/n2107r2-UK_2015_sub_evidence.pdf#page=23) with H575, [Zhang Yuwei’s example 141](https://ccsndb.ncl.edu.tw/nclccs/pdf/01_040_003_01_05.pdf#page=15) with H33114, and the [HKBU study, pp. 87–89](https://scholars.hkbu.edu.hk/ws/portalfiles/portal/55053724/OA-0565.pdf#page=97) with H15816. [EvoBC](https://arxiv.org/abs/2401.12467) supplies additional comparison drawings. An encoded form, a normalized transcription and a translation are separate claims.

[V5.5.4](V5-Patch-32.md) compares [H177 in Lin Xiao’an’s study](https://upload.wikimedia.org/wikipedia/commons/e/e2/%E8%80%83%E5%8F%A4%E5%92%8C%E5%8E%86%E5%8F%B2%E8%AF%AD%E8%A8%80%E5%AD%A3%E5%88%8AVol._3.pdf#page=38) with the archive. The [calendar](https://www.hko.gov.hk/tc/gts/time/stemsandbranches.htm) constrains possible pairs. It cannot identify a damaged mark on its own.

[V5.5.3](V5-Patch-31.md) compares [Sun Yabing, examples 10–18, 20, 46 and 72–76](https://www.aisixiang.com/data/190945.html) with [Schwartz on HD391](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=339) and [Zhang Guo’an on H5250 and H5280](https://tsla.ecnu.edu.cn/CN/article/downloadArticleFile.do?attachType=PDF&id=366#page=9). The proposals differ over word boundaries and whether the sign denotes an activity or people. The [HD181 comparison](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=210) was designed after consulting the published readings. Neither proposal was used as an answer key for the disputed position.

[V5.5.2](V5-Patch-30.md) compares [the early forms of 月 and 夕](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%9C%88&sub=1) with [Chen Mengjia’s grammar of 今](https://www.ritsumei.ac.jp/file.jsp?research%2Fshirakawa%2Ffile%2F8-11.pdf=#page=10). [Luo Wei’s comparison 4](https://www.ctwx.tsinghua.edu.cn/__local/E/12/7D/724CF26AAA4D2910068EC4329D7_60C4A2EC_D8607.pdf?e=.pdf#page=2) supplies a rain parallel on H10389. [Jia 0959](https://museum.sinica.edu.tw/collection/7/item/1214/) illustrates consecutive evening inquiries. [National Taiwan University’s weather discussion](https://case.ntu.edu.tw/blog/?p=45509) helps interpret a sky clearing on H13124. For H22356, compare [Tianyitang entry 63304](https://eoracle.asia/) and [Ishikawa, section 8](https://www.ritsumei.ac.jp/acd/cg/lt/rb/679/679PDF/ishikawa.pdf#page=10). The database code B004 supplies no pronunciation.

[V5.5.1](V5-Patch-29.md) compares [Li Fa’s analysis of diviner names](https://wxs.swu.edu.cn/info/1024/1410.htm) with the catalogue entries for H16769 and H16695. [Li Rui’s examples](https://ejournals.lib.hkbu.edu.hk/index.php/sinohumanitas/article/download/2157/2123/2523#page=11) and [Liu Yuan’s discussion](https://img.dpm.org.cn/Uploads/File/2020/12/04/u5fc9d2fc14338.pdf#page=6) help check the counts. [Example 92 in the study of 于](https://journal.kci.go.kr/ksclc/archive/articlePdf?artiId=ART002932525#page=27) shows the related questions on H32277. The study separates proposed word identities from the grammatical roles.

[V5.4.6](V5-Patch-28.md) checks H32296 against [Wang Ziyang, examples 48–49](https://fdgwz.org.cn/Web/Show/1588) after the model comparisons. [Schwartz on the three related shells](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=36) explains why similar names do not provide three independent examples. [The HD467 discussion and note 568](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=379) help separate a short decision note from its neighboring column. The study links each alternative to its passage.


[V5.4.5](V5-Patch-27.md) compares [Huei-Shian Peng’s printed examples, pp. 62–63](https://lib1.ypu.edu.tw/var/file/21/1021/img/234974522.pdf#page=10) with [Jiang Boyi’s discussion of the ritual sign, figure 19](https://case.ntu.edu.tw/blog/?p=44785). The proposed relationship to hunting predates the model. The [Chinese University of Hong Kong entry on 夕 (*xī*)](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E5%A4%95) explains the visual ambiguity of evening and month. [Tianyitang](https://eoracle.asia/) entries 36278 and 36307 give parallel transcriptions for H24831 and H24846. [Academia Sinica’s introduction to the oracle bone calendar](https://museum.sinica.edu.tw/resources/category/4/item/60/) explains how a stem and branch specify a day.


[V5.4.4](V5-Patch-26.md) compares Schwartz’s readings for [arrival in HD276](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=279) and [offerings in HD39](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=128). [Tsai Che-mao’s 1987 study](https://www11.ihp.sinica.edu.tw/storage/w2_file/3445EcbYXeX.pdf#page=2) and [his later discussion](https://wxs.swu.edu.cn/info/1024/1380.htm) give one scholar’s interpretation of a turtle-shaped graph. A [printed example of H30444](https://www.xianqin.org/paper/czm20130423_shi_yinxu_buci_xiong_ji.pdf#page=4) is a parallel for a possible rain rite. We preserve discrepancies with the [Tianyitang concordance](https://eoracle.asia/).

[V5.4.3](V5-Patch-25.md) checks an ancestor in [HD226.2–4](https://www.degruyterbrill.com/de/document/doi/10.1515/9781501505294/pdf#page=237), a [ritual term in H35438](https://ccjournal.ccu.edu.tw/var/file/58/1058/img/173/13_06.pdf#page=7) and a [rare form in H35361](https://www.cuhk.edu.hk/ics/clrc/scl_10/jao.pdf#page=8). We used the [Tianyitang index](https://eoracle.asia/) to check for overlapping records. Shared references trigger a closer review. They do not establish that two fragments belong together.

[Adam Schwartz’s edition of the Huayuanzhuang East inscriptions](https://doi.org/10.1515/9781501505294) supplies a comparison for the [millet passages](V5-Patch-23.md). [Zhang Weijie, example 27](https://www11.ihp.sinica.edu.tw/storage/w2_file/2818edwNiXV.pdf#page=18), gives a different reading of an ending in a ten-day question. Source checks are recorded separately from the predictions.

[V5.4.2](V5-Patch-24.md) compares the two [day-name passages](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=178), [the invitation on HD446](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=367), [the dream discussion](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=179) and [HD132](https://www.degruyterbrill.com/document/doi/10.1515/9781501505294/pdf#page=182) in the same edition. A [quotation of H26](https://rc019.ndhu.edu.tw/var/file/56/1056/img/2548/285833929.pdf#page=10) provides a parallel to H27. The [CUHK discussion of H1205](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E6%97%A1&sub=1) illustrates a sacrificial use of a conventional sign. These comparisons were consulted after prediction.

## Calendar evidence

The project uses the sixty-day dating convention described in [Martin Kern’s chapter on early Chinese literature](https://mkern.scholar.princeton.edu/sites/g/files/toruqf2716/files/mkern/files/kern_cambridge_history_of_chinese_literature.pdf#page=15). The [Hong Kong Observatory table of stems and branches](https://www.hko.gov.hk/en/gts/time/stemsandbranches.htm) provides a check on possible pairs. Later directional and divinatory diagrams play no role in scoring.

In a local check of 395 adjacent stem–branch sequences directly before 卜 (*bǔ*) or 貞 (*zhēn*) on test objects, 394 matched the cycle. The exception is preserved. This tests visible pairs. A proposed date for a gap still depends on the reading of the neighboring sign and the date interpretation itself.

## Reproduce the aggregate snapshot through V3.1.5

From a fresh checkout with Python 3.10 or newer, run the following command. No model, network access or package installation is needed.

```sh
python tools/check.py
```

With authorized access to the original archive, compare the checked-in numbers with the stored reports. Replace the sample path with the local reports directory.

```sh
python tools/snapshot.py /path/to/reports/inscriptions --check
```

The [extractor](../tools/snapshot.py) reads these files and emits only the selected totals.

| Inputs in the local reports directory | Output |
| --- | --- |
| `vision11.json` through `vision22.json` | V2.1.2–V3.1.5 order metrics. V2.1.2 comes from the previous-model column of the V2.1.3 comparison. |
| `joint5-known.json` | Paired masked sign test |
| `meaning19-results.json`, `meaning20-known.json`, `meaning20-pipeline.json`, `meaning20-results.json` | Category coverage and known-sign comparisons |
| `unmapped-forms-v20.csv` | Counts of forms and positions, including forms with proposals on multiple objects |
| `comparison21.json`, `comparison22.json`, `ranks22.json` | V3.1.4 date counts and V3.1.5 movement in proposal and passage ranks |
| `offering22-known.json`, `offering22-results.json` | Role controls, sensitivity and aggregate published readings |
| `grammar22.json`, `offering22-paths.json` | Adjacent signs and rubbing order checks |
| `transfer21-known.json`, `profile21-known.json`, `recurring21.json` | Masked controls and recurring form summaries |
| `dictionary21.json` | Counts of phrases, examples and objects |

To regenerate the V3.1.5 files intentionally, omit `--check` from the snapshot command and run `python tools/check.py --render`. Review the resulting diff. For a new model version, retain the V3.1.5 baseline in history and extend the field mapping and checks first. These tools verify the report totals. Running the training or reader tests requires the separate local research environment.

## Chart and notebook provenance

The two SVG charts are intended for a browser. The reading-order plot (940 × 587) uses the CSV and the context comparison (940 × 362) uses `summary.json`. Both start bars at zero, print counts and have text alternatives. The charts are deterministic and require only Python’s standard library. Their bars describe the observed sample, without uncertainty estimates.

The [V3.1.5 case study](V3-Patch-5.md) links each published comparison to the relevant edition. The [offering notebook](../analysis/offerings-V3-Patch-5.ipynb) recalculates the role metrics and reading order changes.

The [V3.1.4 experiment notebook](../analysis/cross-bone-V3-Patch-4.ipynb) uses a Python 3 kernel, IPython and the tracked aggregates. Run from the repository root or the analysis directory. Notebook outputs are cleared in version control. The repository does not contain the individual predictions or the source image files.

## The white animal

The [case study](animal-review.md) gives edition references, competing readings and control sources. The [aggregate snapshot](../results/animal-review.json) contains counts only. To compare it with the local milestone reports, run `python tools/animal_review.py PATH_TO_REPORTS`. This check reads a fixed set of reports for this finding. New training runs do not replace the published snapshot automatically.

[Evaluation methods](evaluation.md) · [Experiment template](experiment-template.md)
