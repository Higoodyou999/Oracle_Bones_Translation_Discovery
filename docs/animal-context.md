# Reading the neighboring animal

[Research guide](README.md) · [Notebook 58](../notebooks/58-animal-context.ipynb) · [Counts](../results/V6-animal-context.json) · [Patch notes](../CHANGELOG.md)

**H15918 remains open.** The animal is legible enough to constrain the question, but three known actions can occur before an animal. The inscription breaks before the part that could distinguish them. No previously untranslated sign gained a modern translation in this study.

## Evidence at a glance

| Comparison | Observation | Limit |
| --- | --- | --- |
| Verb recovery | Showing the animal to a fixed grammar model raised exact answers from 18 to 26 of 54. | It missed all four known examples of 射 (*shè*, shoot). |
| Visual similarity | Of 18 possible comparisons with H15918, H30765 was the only direct match. | The deer comes earlier on H30765 and the sign follows intervening material. |
| Reference quality | A disputed example changed three of 688 first choices. | We identified it after testing. Only one of five known 兕 examples was recovered in either run. |
| Alternative reading | 乎 (*hū*, call or order) leads the grammar ranking. | This frequent answer after 貞 survives even when the animal is hidden. |

## One damaged ending

H15918 places the sign next to 兕 (*sì*, an animal term). The surviving end does not supply a result. H10398, H10412 and H10419 illustrate different actions before this term. H10265 and H10694 are a stronger warning. Hide the first verb and the local records have identical visible surroundings, but one supplies 逐 (*zhú*, pursue) and the other 射.

In the model with grammatical roles, 獲 (*huò*, capture) ranked tenth, 射 seventeenth and 逐 nineteenth among 33 choices. With an invented 獲 following the animal, 逐 moves to first place. We did not restore that word to the inscription. Without the preceding 貞 (*zhēn*, introduce the charge), the guess changes to 歲 (*suì*). Picking the most plausible of these outputs would conceal the dependence on missing material.

## Experimental design

- The archive provides paired rubbings, drawings and written labels. These are catalogue targets. Modern definitions and external readings never enter the learner.
- We keep physically linked objects together. For grammar, fitting and evaluation also exclude shared image crops, horizontal reflections and shared normalized contexts, including versions with animal terms removed. Evaluation uses one query per group. Earlier archive work informed the questions, so a plate can be familiar to the project while remaining unseen by a particular fit.
- A model receives an ordered window with up to seven signs on each side. It projects the visible tokens into 112 dimensions and learns ten mixtures of positions. The grammatical variant adds local relations involving negation, participants, commands, offerings, counts, direction and animals. An auxiliary task groups written labels into four broad families. A spelling can have several meanings. The family score does not measure translation accuracy.
- Three starts each compare ordered tokens, grammatical cues and the same cues without animal words. The development choice maximizes mean accuracy across written labels and uses total hits to break ties. We keep the selected model even where an alternative looks better on test.
- The visual experiment learns on 12,378 paired positions across 3,540 linked groups with 228 written labels. Different physical groups supply both members of a training pair. Three fits compare local features in the two views. The joint ranking combines the average relation score with a development-selected weight of 2.5 on the mean image similarity.
- For the stricter comparison we require the drawing, rubbing and combined scores each to exceed the maximum score for a mismatched pair on development. We use this as a screen, never as a probability that a reading is right. The pair test reuses individual signs many times.

## Known answers

| Model | Development, 105 | General, 211 | Animal followed the gap, 54 |
| --- | ---: | ---: | ---: |
| Ordered tokens | 48 | 85 | 17 |
| Visible tokens and grammatical roles | 52 | 85 | 26 |
| Animal words hidden throughout, selected | 54 | 82 | 18 |

The 1,983 training positions on 1,578 groups exclude any window containing 兕, 鹿, 虎, 牢 or 羊. The animal test has one of these immediately after the target. When the same grammatical model sees the animal instead of a gap, eight answers improve and none deteriorate. The gains include better recognition of capture. Tests of a particular verb are very small.

For the visual test, the nearest individual drawing gave 461 correct first choices out of 688. The combined relation score got 338. The stricter screen kept 105 of 1,445 same-label pairs with the same graphic subtype and just 3 of 619 across different subtypes. Seven of 200,208 different-label pairs slipped through on five query signs. Two errors concerned the same 鬯 (*chàng*, aromatic ritual drink) beside examples of 擒 (*qín*, seize). We kept the earlier ranking method.

## A reference conflict

For H20726, H20728 and H20729 the local label is 兕. Another index records 兔 (*tù*, rabbit). With all three withheld, the drawing comparison got 33 of 42 known examples right and the paired comparison got 35. The two views give opposite majorities for H20726 and H20729 across balanced selections of references. Neither vote can settle the catalogue dispute.

The disputed example on H20729 was one of three references for 兕 in [the earlier experiment](written-forms.md). Omitting it corrects H202 and H8208. H15 remains wrong. The original 486 of 688 and 89 of 115 stand. None of the reference omissions adds an accepted reading. The controlled check uses the original two other reference omissions as comparisons.

## Verification locations

- The [Academia Sinica concordance](https://xiaoxue.iis.sinica.edu.tw/obm/) links H15918 to 鐵 248.2, H15919 to 簠文 36 and H27339 to 掇二 77. The latter fragment forms the lower portion of figure 56172. Other editions of the same specimen count once.
- Compare [Tiānyǐtáng](https://eoracle.asia/) figures 20671–20672 and 56157 for the fragmentary lines, 1722, 1724 and 1725 for the disputed animal, and 56925 for a ritual contrast. Figure 16378 has competing records for H10268. We keep the local label unchanged.
- [Discussion of the animal term, example 20](https://jas.hkbu.edu.hk/site/YCY/upload/mw_data/file/mw_data_1931_5694c238d7e86.pdf#page=6). The labels in this study do not require a decision about modern species.

Notebook 58 recalculates aggregate comparisons. It does not retrain the models. Raw scans, catalogue exports, private alignments and model weights are outside this repository.
