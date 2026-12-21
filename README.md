# Project Oracle · 甲骨文

**Home** · [Patch Notes](CHANGELOG.md) · [Research](docs/README.md) · [Results](results/README.md)

Project Oracle is an AI research project exploring how to read the inscriptions carved into animal bones and turtle shells during China’s Shang dynasty. This early form of Chinese writing is known as **甲骨文** (*jiǎgǔwén*).

Our goal is to help decipher signs whose meanings are still unknown. We start with the parts of an inscription that scholars can already read and use them to ask what an unfamiliar sign could mean.

## Why study whole inscriptions?

A sign’s shape offers one clue. Its place in a sentence offers another. When a sign appears on several bones, differences in the surrounding words can help us tell whether it names a person, describes an action or identifies an object. They can also rule out a reading that seems convincing on a single bone.

## How it works

1. **Read the surface.** Computer vision compares rubbings and drawings, locates signs and traces the reading order of separate passages.
2. **Interpret the text.** Language models use Shang grammar and recurring expressions to suggest meanings and compare them across bones.
3. **Test the ideas.** We hide known signs to measure what the models can recover. We then check new proposals against other inscriptions and published scholarship, keeping competing readings visible.

The project’s interactive reader brings the images, Traditional Chinese, Mandarin pinyin and English interpretations together. It distinguishes established readings from AI proposals.

## About this repository

This is the public research record. Browse the [studies](docs/README.md), [results](results/README.md), [research log](docs/research-log.md) and [sources](docs/sources.md). The working reader, image collections, full transcriptions and trained models remain in the local archive.
