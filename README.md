# Project Oracle · 甲骨文

**Home** · **[Patch Notes](CHANGELOG.md)** · [Research](docs/README.md) · [Results](results/README.md)

**What can we learn about a sign we still can’t read?**

Project Oracle uses AI to study Shang oracle bone inscriptions (*jiǎgǔwén*). To suggest meanings for undeciphered signs, we compare their shapes, their roles in a sentence and similar passages on other bones.

## The ten-day question

> **旬亡□** · *xún wú* □
>
> “Will the next ten days pass without trouble?”

**旬** (*xún*) means ten days. **亡** (*wú*) means “without” here. The square stands for a visible sign with an uncertain reading. How much does the proposed meaning depend on those first two clues?

![The models supported a meaning related to trouble in 73 of 76 passages with both signs visible, 26 with the ten-day sign hidden and none with both hidden.](results/ten-day-context.svg)

Hiding “ten days” cut support for “trouble” from 73 passages to 26. In a separate test the models missed all nine exceptional spellings. The exact word and its pronunciation remain uncertain. [Read the evidence and exceptions](docs/V5-Patch-22.md)

## Explore the research

- [How do we read a whole rubbing?](docs/V5-Patch-21.md) Follow three wind divinations that the model mistakenly joined.
- [What changes a proposed reading?](docs/V5-Patch-16.md) See how a ritual calendar changed the interpretation of one offering.
- [How do we recognize a known sign?](docs/V4-Patch-5.md) Find out why a blank catalogue entry can be misleading.

[Sources and rights](docs/sources.md) · [Verify the results](results/README.md#verify-the-results)

The studies and aggregate results are public. Images, full transcriptions, model weights and the interactive reader stay in the local archive.
