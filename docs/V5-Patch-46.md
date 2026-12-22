[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-46.json)

# A name recovered and four animals in dispute

**V5.7.5** · The archive left a blank in 王□ (*Wáng …*) on H30447. The strongest restoration is **王亥** (*Wáng Hài*). We saved that prediction before checking the published reading of the inscription. It recovers a known name in the archive. The study establishes no new word.

## Reading the name

| On the bone | Modern reading | English |
| --- | --- | --- |
| H30447 · 其告于高祖王亥三牛 | *qí gào yú gāo zǔ Wáng Hài sān niú* | Should a report be made to High Ancestor Wang Hai with three cattle as offerings? |
| H30447 · 其五牛 | *qí wǔ niú* | Or might five cattle be offered? |
| H32088 · □亥…四羊四〔豕〕五羌 | *… Hài … sì yáng sì shǐ wǔ Qiāng* | … Hai … four sheep or goats, probably four pigs, five people designated Qiang. |

The first line in contemporary Traditional Chinese is **是否向高祖王亥稟告，並獻三頭牛？** (*Shì fǒu xiàng Gāo Zǔ Wáng Hài bǐng gào, bìng xiàn sān tóu niú?*) The offering is inferred from the setting. The text does not say what the report was about. The three signs in the second line may suggest an alternative count. Adding the numbers to get eight cattle would go beyond the evidence.

The archive uses 且 in the title. H32083 gives a parallel with an ordinary 亥. Compare [Wáng Zhènzhōng, figure 1.2 and the discussion of H30447](https://www.zywhyj.cn/Uploads/PdfFile/2023-04-11/6434e64ce0ef9.pdf#page=13). He reads the additional detail as a hand holding a bird. The neural networks consistently retrieved the **bottom** of the sign. The upper predictions were wrong.

On H32088 the same base appears near a broken edge. 王 is unavailable and a further break may precede the list. [Tiānyǐtáng](https://eoracle.asia/) entries 60004 and 50984 provide the two transcriptions. Entry 50984 identifies H30448 and H32088 as the same inscription. Counting the two catalogue numbers separately would duplicate the evidence. One labelled drawing of a related form was seen during exploration and kept out of training. This is a record of how we recovered the reading, with the direct edition checked afterwards.

## Four pigs or four dogs?

The local label is 犬 (*quǎn*, dog). The alternate reading 豕 (*shǐ*, pig) gives 四頭豬 (*sì tóu zhū*, four pigs). The tail extends below the leg. A dog can also have a straight tail. Compare [the two animal forms on a museum fragment](https://museum.sinica.edu.tw/exhibition/75/item/777/) and [the character analysis from CUHK](https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/oraclePiece.php?piece=%E8%B1%95).

The discrepancy between editions prompted the animal test. [Zhāng Bǐngquán, page 201, example 265](https://www1.ihp.sinica.edu.tw/storage/w2_file/3982HEUzYdw.pdf#page=21) has four pigs at Kù 1064 and leaves a gap after five. Entry 50984 gives 羌 (*Qiāng*) there, in agreement with the archive. The list alone supplies neither the fate of the people nor a connection with a present-day community.

| Test with related bones withheld | Correct | What that tells us |
| --- | ---: | --- |
| Recognize any of 18 known labels | 1,260 / 1,399 | Five splits by connected object family, using both drawings and rubbings. |
| Choose dog or pig on known dogs and pigs | 172 / 193 | The same examples give 161 correct with all 18 choices. |
| Choose dog or pig on other numbered drawings | 40 / 54 | Drawings alone, from another collection. A different catalogue number can repeat a bone. |
| Withhold H30000–H34999 and related families | 16 / 33 | The model found only 12 of 27 dogs and four of six pigs in this overlapping test. |

Six fits chose pig for H32088, including the one trained without that entire range. They share training examples. The result also survived changes to the crop. H32674 has both animals and both were recognized. The two dogs on H32698 were called pigs in the harder test. The reader lets you switch between the two interpretations. H1214 was excluded as an exact textual parallel because editions differ on the order and the number of sheep or goats.

## How much came from grammar?

- Adding calendar information raised the number of correct first choices from 8,720 to 8,737 over 21,316 masked known positions from 2,598 families. The offering subset rose from 471 to 487 of 1,425. In 29 dated royal examples the score fell from nine to eight. On H30447 the rank of 亥 fell from seventh to thirteenth.
- A narrower search found eight other families with 王 followed by a name sign, a number and a counted group. All eight have 亥. Six involve cattle. Just one example remains when two common rites are excluded. This test has no competing name in the narrow pattern. The wider comparison includes **王恆** (*Wáng Héng*), a real alternative for the name following 王. Compare [the discussion of early ancestors](https://history.nccu.edu.tw/upload/24/publication_file/202/2.%E8%B6%99%E6%9E%97%20%E5%95%86%E4%BB%A3%E7%9A%84%E5%AE%97%E5%BB%9F%E8%88%87%E5%AE%97%E6%97%8F%E5%88%B6%E5%BA%A6.pdf#page=6).
- The lower-part test recovered 亥 in 25 of 25 known plain names and in 31 of 32 further held signs. Three of 562 other signs were mistaken for 亥. On real compounds the expected base was found in 62 of 80 local drawings and 28 of 47 additional ones.
- A second model trained without birds over 亥 found the combination in 47 of 64 simulated examples made from 32 bases. It got the specific bird right in 37. It also gave five false matches on 1,365 plain drawings. Among 1,491 archive candidates, a combined score placed H32088 first and H30447 third, even though both failed the strict two-part test. A ranking cannot verify a new reading.
- One earlier training process stopped after saving its weights. The saved predictions were checked again. For the revised comparison, double-precision CPU and GPU first choices agreed on 1,764 known comparisons and 918 query comparisons.

## In the reader

There are eight ranked cases, 19 passage drafts, 111 positions on 17 objects and 35 new dictionary entries. The local reader preserves the original catalogue forms and translation order. The two views of each graph and the pinyin support comparison. Pinyin gives a modern reading, without reconstructing Shang pronunciation.
