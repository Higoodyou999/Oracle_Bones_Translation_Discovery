[Research](README.md) · [Patch notes](../CHANGELOG.md) · [Measurements](../results/V5-Patch-48.json)

# Will Zi Shang recover?

**V5.7.7** · On H2954, a diviner asks about a man called Zi Shang. The AI isolated a shape like **求** (*qiú*) between two long strokes. The pair led us to two words already proposed in print. **瘳** (*chōu*) would mean getting better. **咎** (*jiù*) would put harm or trouble in view. The link with illness is stronger than either prediction about the outcome.

| Passage | Traditional reading to compare | Modern Mandarin | Possible English |
| --- | --- | --- | --- |
| H2954 | 子商其〔瘳〕，有憂？ | *Zǐ Shāng qí chōu, yǒu yōu?* | Will Zi Shang recover? Is there still cause for concern? |
| H2954, rival | 子商其〔咎〕，有憂？ | *Zǐ Shāng qí jiù, yǒu yōu?* | Might Zi Shang come to harm? Is there cause for concern? |
| H2955 | 子商其□憂 | *Zǐ Shāng qí … yōu* | Zi Shang may … concern. This shorter line leaves the relation uncertain. |

Brackets flag a proposed word. The punctuation and English questions are editorial. The two lines have the same day name, diviner and subject. We count them as **one family**. Only H2954 has 有 (*yǒu*) after the gap and a seventh-month date. Neither line explicitly names an illness.

## Why consider illness?

The project recorded its shape and language outputs before looking up the two lines. The most specific initial suggestion was a possible request or appeal. That was too narrow. The context model ranked 求 39th in both passages, and its first choice on H2954 depended on a single comparison.

[Zhang Weijie, example 18 and note 32](https://ejournal.press.ntu.edu.tw/index.php?act=Article%2Fpdf%2F9204%2Fdownload#page=15) discusses H2954 itself. He reads the disputed word as 瘳 and the later sign as 憂 (*yōu*, concern). On [the printed page of Li Zong-kun’s study](https://www1.ihp.sinica.edu.tw/storage/w2_file/3096YyKzMCS.pdf#page=8), example 9 shows the enclosed form in a question about the eye. Li accepts the component analysis but argues for 咎. [Song Zhenhao](https://www.xianqin.org/data/zhhsong_jibingyiliao_20070207.pdf#page=3) discusses the recovery interpretation. Some authors draw on the same earlier proposal. Counting citations would overstate the evidence.

Three additional records in [the transcription index](https://eoracle.asia/) use the same notation beside 疾 (*jí*, illness). H13628 mentions the eye. H13826 puts the negation after the illness word. H14022 repeats the graph before the illness word. Its two lines count once. These are comparisons selected from the literature, with one index checked across records. They do not supply further independent image tests.

## Where the readings diverge

[Li’s example 14](https://www1.ihp.sinica.edu.tw/storage/w2_file/3096YyKzMCS.pdf#page=9) depends on the back of H6016. If the same sign occurs there, the position of 其 (*qí*) in two opposing charges may favour an adverse outcome. The index writes 祟 (*suì*) there. It also prints 祟 in seven places where local records have 求 immediately before 雨 (*yǔ*, rain). We cannot use that editorial convention to identify the word. A readable view of the back of H6016 could change this analysis.

An exploratory check of 18 close positive and negative pairs agreed with the presumed less desirable alternative in **17**. Among nine with identical wording outside the contrast, **eight** agreed. The exception, H20786, depends on assuming capture was wanted. The other index omits 其 there. We kept the exception. Both Zi Shang lines contain 其, so the pair itself cannot resolve the reading. [Zhang Yujin discusses other uses of the particle](https://brill.com/view/journals/bcl/13/2/article-p365_4.pdf#page=1).

## What the models learned

| Test | Result | Consequence |
| --- | --- | --- |
| Known drawings with overlapping side strokes | 1,140 → 2,087 correct out of 2,865 | On 26 examples of 求, the change was 0 → 15. |
| Same drawings, unchanged | 2,530 → 2,542 | Cutting away both edges would have reduced the baseline to 968. Keep the originals. |
| Known rubbings | Drawing model 915 → 885. Rubbing model 1,976 → 2,018 with a three-model average. | The two line-augmented fits alone scored 1,967. The default recognizer stays in place. |
| Strict search | Two of 1,940 positions | The joined criteria were chosen after inspecting both signs. The uncut rubbing favoured 求 only on H2954. H2955 favoured 啟 (*qǐ*). |
| Artificial side strokes and damaged edges | 11 of 26 positives, one false hit among 2,839 alternatives | One altered example on H16846 fooled the test. All 26 plain positives failed the strict framing rule. |
| Known tokens of 求 and 奏 (*zòu*) | 122 of 139 in a forced choice, 19 of 139 first in the full vocabulary | The easier test cannot establish a word. |
| Withholding H4194 | 遭 (*zāo*, encounter) fell from first to 66th on H2954 | None of the four known examples of 遭 reached the first five choices. |
| Balanced reference search | 234 → 166 correct on 787 held rubbings | The possible link with the last sign in 旬亡□ (*xún wú …*) failed to hold up. |

The rare character U+275F7, **𧗷**, places 求 between 彳 and 亍 in [the structure index](https://www.babelstone.co.uk/CJK/IDS.TXT). The sides on H2954 were straighter than all but three of 125 local road forms and all 181 external comparisons. The two collections may overlap. [The dictionary entry](https://zdic.net/hant/%F0%A7%97%B7) gives no link to these inscriptions.

## In the reader

Compare the two translations, keep the blank or vary the width of the crop on the original rubbing and drawing. There are eight ranked cases, 132 reviewed positions across 21 passages on 17 records, and 31 new phrase entries. The 716-entry dictionary separates proposed phrases from exact catalogue matches. The source labels and passage order remain intact. No new decipherment is claimed.
