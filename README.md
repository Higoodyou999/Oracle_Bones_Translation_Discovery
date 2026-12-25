# Project Oracle · 甲骨文

**Home** · [Notebooks](notebooks/README.md) · [Patch Notes](CHANGELOG.md) · [Research](docs/README.md) · [Results](results/README.md)

Project Oracle is an AI research project exploring how to read the inscriptions carved into animal bones and turtle shells during China’s Shang dynasty. This early form of Chinese writing is known as **甲骨文** (*jiǎgǔwén*).

Our goal is to connect an undeciphered sign to a word and, where the evidence allows, to a Chinese character still in use. We start with the parts of an inscription that scholars can already read.

## Whole inscriptions

A sign’s shape offers one clue. Its place in a sentence offers another. When a sign appears on several bones, differences in the surrounding words can help us tell whether it names a person, describes an action or identifies an object. They can also rule out a reading that seems convincing on a single bone.

## How it works

1. **Read the surface.** Computer vision compares rubbings and drawings, locates signs and traces the reading order of separate passages.
2. **Interpret the text.** Language models use Shang grammar and recurring expressions to suggest meanings and compare them across bones.
3. **Test the ideas.** We hide known signs to measure what the models can recover. We then check new proposals against other inscriptions and published scholarship, keeping competing readings visible.

The project’s interactive reader brings the images, Traditional Chinese, Mandarin pinyin and English interpretations together. It distinguishes established readings from AI proposals.

## Research notebooks

The [seventeen Jupyter notebooks](notebooks/README.md) trace the work from building the archive to testing candidate readings. Start with [the enclosed sign on H471](notebooks/04-character-evidence.ipynb) to see how a plausible reading can run into trouble on the very same bone. [Comparing unfamiliar characters](notebooks/05-comparing-characters.ipynb) shows how we check the same idea on other bones.

## About this repository

This is the public research record. Browse the [studies](docs/README.md), [results](results/README.md), [research log](docs/research-log.md) and [sources](docs/sources.md). The working reader, image collections, full transcriptions and trained models remain in the local archive.
