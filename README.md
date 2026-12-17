# The Architecture of Feeling
### Depeche Mode, Decoded · Christopher Hayes

**An interactive exhibition about four decades of music, creative reinvention and the things data cannot explain about how music feels.**

[Enter the exhibition (V4.0)](https://chrisdhayes.github.io/the-architecture-of-feeling/) · [Research essay](https://chrisdhayes.github.io/the-architecture-of-feeling/research/essay/) · [Design story](https://chrisdhayes.github.io/the-architecture-of-feeling/design/) · [Explore the data](research/v4/DATA.md)

![The Living Sonic Universe: a radial hierarchy of Depeche Mode recordings, colour-coded acoustic families and an interactive recording inspector.](research/v4/design/images/03_sonic_universe.jpg)

*The Living Sonic Universe — one of the signature exhibits in the expanded V4 experience. Development screenshot; the group names are interpretations of calculated acoustic similarity.*

## Why this project exists

I have been listening to Depeche Mode since I was fourteen. My first Toronto concert was in 1988; decades later, the music became something I could share with my family. As a data and AI practitioner with a passion for information design, I wanted to investigate how a band's musical identity can change so profoundly and yet remain recognizable.

The project brings together **music information retrieval, exploratory data analysis, narrative visualization, interaction design and personal memory**. It asks:

- What remains familiar as the band's sound evolves across fifteen studio albums?
- Can acoustic similarity reveal connections between recordings from different eras?
- How does observed listening reach differ from personal resonance?
- Where should the data stop and the listener's own experience begin?

The ambition is to use data as a way of listening more attentively, not to reduce music or emotion to a score.

## Choose your path

| Start here | What you'll find |
| --- | --- |
| **[Interactive exhibition](https://chrisdhayes.github.io/the-architecture-of-feeling/)** | The complete expanded V4 narrative, guided discovery, measured sonic exploration and the personal finale, *Home*. |
| **[Expanded V4 exhibition — open in browser](https://chrisdhayes.github.io/the-architecture-of-feeling/releases/v4.0/)** | The complete versioned exhibition; [standalone HTML source](docs/releases/v4.0/index.html) is available to download. |
| **[Research essay](https://chrisdhayes.github.io/the-architecture-of-feeling/research/essay/)** · [PDF](docs/research/essay/manuscript.pdf) · [Readable manuscript](research/v4/essay/AOF_Research_Essay_v1/essay.md) | *The Architecture of Feeling: What data reveals about Depeche Mode — and what it cannot.* Methods, findings, references and four original frameworks. Author-review manuscript. |
| **[Illustrated design article (Substack draft)](https://chrisdhayes.github.io/the-architecture-of-feeling/design/)** · [Markdown draft](research/v4/design/article.md) · [Design background](research/v4/design/README.md) | *Designing the Architecture of Feeling: When Data Visualization Becomes an Experience.* The illustrated story of the design decisions and iterations; not yet published on Substack. |
| **[Interactive research laboratories](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/)** · [Research and methodology](research/v4/README.md) | Six laboratory questions, evidence assurance, provenance, robustness tests, limitations and reproduction instructions. |
| **[Data and evidence catalogue](research/v4/DATA.md)** | Browse downloadable CSV/JSON files, recording identifiers, listening observations, results and claim boundaries. |

## What the research explores

All fifteen studio albums (1981–2023) define the project scope. The frozen V4 analytical core consists of 166 studio-track entries; 146 have eligible archival acoustic candidates, plus one edition extension for the 147-recording hierarchy. Missing evidence stays missing.

| Evidence layer | Interpretation |
| --- | --- |
| Acoustic structure | Ten normalized recording-level descriptors across rhythm, timbre, harmony and dynamics; an exploratory, weighted similarity model. |
| Continuity and departure | Variation within albums, differences between albums, and recording-level exceptions. |
| Reach and resonance | ListenBrainz observations joined by recording identifier (144 exact matches and three explicitly labelled alternate-ID proxies across the 147 candidates); reach is not liking or global popularity. |
| Lived experience | The author's declared favourites, memories and photographs; personal testimony, not a representative audience sample. |

The research paper's four frameworks make these distinctions explicit: [Layers of Musical Identity](docs/research/essay/figures/F01_Layers_of_Musical_Identity.png), [Continuity and Departure](docs/research/essay/figures/F02_Continuity_and_Departure.png), [Reach–Resonance Divide](docs/research/essay/figures/F03_Reach_Resonance_Divide.png), and [The Architecture of Feeling](docs/research/essay/figures/F04_Architecture_of_Feeling.png). The first and fourth are conceptual; the second and third encode reproduced empirical results.

## How the experience was designed

The expanded edition deliberately returns to the V3.2 visual identity — its animated sigil, typography, crimson palette and editorial rhythm — while retaining V4's analytical engine. The goal is to make the story approachable without sacrificing evidence or exploration.

- **Guided discovery:** establish a question, teach the visual language, reveal a finding, invite exploration, interpret, and return to the narrative.
- **Connected exploration:** a recording selected in one view can become the context for another; alternative family, search and neighbour views make the hierarchy navigable.
- **Progressive evidence:** essential caveats beside the visuals, detailed receipts when needed, full assurance records in the research library.
- **Memory and meaning:** the author's 2023 Toronto concert photographs precede *Home*, where personal experience takes over from measurement.

[Read the illustrated design case study](research/v4/design/article.md) · [See the design choices and development screenshots](research/v4/design/README.md)

## Research transparency

This is an independent, exploratory, single-artist study, not a peer-reviewed publication or a claim to measure emotional attachment. AcousticBrainz archive submissions are not independently verified studio masters. The 2023 *Memento Mori* album lacks eligible acoustic observations in this archive. The named acoustic families depend on the model's feature weights and are not established musical genres. Listening proxies are labelled, and listening counts do not enter acoustic clustering. No original recording audio or copyrighted lyrics are hosted; the proposed Listening Layer is deferred. [Read the evidence and limitations](research/v4/README.md).

## Editions and publication status

The public Pages root opens **V4.0**. V3.2 and earlier editions remain preserved. Explore the [hosted essay](https://chrisdhayes.github.io/the-architecture-of-feeling/research/essay/), [hosted design case study](https://chrisdhayes.github.io/the-architecture-of-feeling/design/) and [research laboratory portal](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/).

- [V3.2 archived preview](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-2-listener-reach/) — original measured narrative baseline
- [V3.1 measured Sonic DNA](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-1-measured-dna/) — acoustic similarity research
- [V3.0 research beta](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-measured-beta/) — measured evidence investigation
- [V2.9 creative edition](https://chrisdhayes.github.io/the-architecture-of-feeling/archive/v2-9/) — preserved illustrative baseline
- [Original Measured Evidence Lab](https://chrisdhayes.github.io/the-architecture-of-feeling/research/acousticbrainz/Measured_Evidence_Lab.html) — source quality and limitations

Technical and historical notes: [V3.2 interaction design](docs/V3_2_INTERACTIVE_RECEIPTS_AND_REACH.md) · [Listening-reach methods](docs/V3_2_LISTENER_REACH_METHODS.md) · [Catalogue evidence atlas](docs/CATALOGUE_EVIDENCE_ATLAS.md) · [Pages setup](docs/GITHUB_PAGES_SETUP.md) · [Release manifest](release/pages-release.json).

## About the author

Christopher Hayes — independent researcher, data and AI leader, information design practitioner and lifelong Depeche Mode devotee. AI-assisted development and drafting supported the process; the research and design decisions are the author's.

Suggested attribution: Hayes, C. (2026). *The Architecture of Feeling: Depeche Mode, Decoded* [Interactive research exhibition]. GitHub.

This independent project is not affiliated with Depeche Mode or its rights holders. Source datasets retain their respective terms; no blanket licence or permission to redistribute third-party material is implied.

> Data can reveal the architecture of music. Only the listener can reveal the architecture of feeling.
