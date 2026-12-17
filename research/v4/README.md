# Research and methodology
[Project home](../../README.md) · [Data and evidence catalogue](DATA.md) · [Research essay (PDF)](../../docs/research/essay/manuscript.pdf) · [Design case study](design/README.md)

## Research question

How does Depeche Mode retain a recognizable sonic identity across creative change — and what can acoustic measurements, listening activity and personal preferences actually tell us about that identity?

This exploratory single-artist study spans fifteen studio albums (1981–2023). It separates measured archival descriptors, computational comparisons and interpretation from lived meaning.

## Six analytical laboratories

[Open the hosted research library](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/). Each lab title below opens its interactive experience directly in your browser; the original HTML source files are also available in the repository. Each is an analytical instrument, not a confirmatory experiment.

| Laboratory | Question | Evidence |
| --- | --- | --- |
| [01 — Sonic Architecture of Albums](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-01_Sonic_Architecture_of_Albums_v0.1.html) | How consistent are recordings within an album? | [Album statistics](ra02/lab01_album_statistics.json) |
| [02 — The Beautiful Exceptions](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-02_The_Beautiful_Exceptions_v0.1.html) | Which songs depart from their album, catalogue or nearest neighbours? | [Evidence](ra02/LAB-02_evidence.json) |
| [03 — The Sound of Success](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-03_The_Sound_of_Success_v0.1.html) | How do acoustic features relate to observed listening activity? | [Evidence](ra02/LAB-03_evidence.json) |
| [04 — The Shape of Change](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-04_The_Shape_of_Change_v0.1.html) | How do album-level acoustic profiles change across time? | [Evidence](ra02/LAB-04_evidence.json) |
| [05 — Reach Is Not Resonance](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-05_Reach_Is_Not_Resonance_v0.1.html) | How does the author's declared preference compare with measured listening reach? | [Evidence](ra02/LAB-05_evidence.json) |
| [06 — Your Architecture of Feeling](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/labs/LAB-06_Your_Architecture_of_Feeling_v0.1.html) | How can a listener explore acoustic neighbours without predicting liking? | [Reproduction results](ra02/RA02_results.json) |

## Evidence assurance and research boundaries

| Research stage | Report and machine-readable record |
| --- | --- |
| RA-01 — Evidence integrity | [Report](ra01/RA01_Evidence_Integrity_Report.md) · [Recording register](ra01/RA01_recording_register.csv) · [Coverage](ra01/RA01_album_coverage.csv) |
| RA-02 — Independent computational reproduction | [Report](ra02/RA02_Research_Assurance_Report.md) · [Claim register](ra02/RA02_claim_register.csv) · [Results](ra02/RA02_results.json) |
| RC-01 — Recording provenance | [Report](rc01/RC01_Provenance_Report.md) · [Recording-level provenance](rc01/RC1_recording_provenance.csv) |
| RC-02/03 — Experience assurance | [Report](rc0203/RC0203_Experience_Assurance_Report.md) · [Validation](rc0203/RC0203_validation.json) · [Journey results](rc0203/RC0203_journey_results.json) |

The studio-core analytical set has 146 eligible candidates out of 166 entries; the hierarchy adds one eligible edition extension. Fifteen albums are in scope, but *Memento Mori* lacks eligible acoustic observations. Raw archived bytes were not independently rehashed or studio masters verified. RA-02 is an independent implementation using the same frozen inputs, not a new-sample replication. Weight sensitivity results are scenario frequencies, not confidence intervals. Listening data capture activity among observed ListenBrainz users, not all fans. The author's preferences do not generalize to the population. The six labs and named families are exploratory. RC-02/03 documents conditional Chromium validation (378 repeated scripted assertions); physical-device, screen-reader, full accessibility and cross-browser evaluation remain open.

## Reproduce the calculations

From the repository root:

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
python -m pip install numpy pandas scipy scikit-learn
cd research/v4/ra02
python RA02_reproduce.py
```

[Read the script](ra02/RA02_reproduce.py) · [Frozen input checksums](ra02/SHA256SUMS.txt) · [Archived results](ra02/RA02_results.json)

This uses the frozen RA-01 register and laboratory inputs, not fresh audio. For figure reproduction see the [essay source package](essay/AOF_Research_Essay_v1/README.md). Some historical browser/build scripts require private original HTML and Chromium; the original is not included in the support directory, so this is not a guarantee of a complete environment rebuild. Original recorded hashes are historical receipts rather than newly verified raw hashes. Reports retain the statuses and limitations recorded at their original gates.

## Companion publications

- [Research manuscript (Markdown)](essay/AOF_Research_Essay_v1/essay.md) · [PDF](../../docs/research/essay/manuscript.pdf) · [Word source](essay/manuscript.docx)
- [Information design case study (Substack author-review draft)](design/article.md)
- [Earlier V3.2 listening-reach methods](../../docs/V3_2_LISTENER_REACH_METHODS.md) and [Measured Evidence Lab documentation](../acousticbrainz/docs/MEASURED_EVIDENCE_LAB.md)

The repository is an evidence record; publication drafts are labelled. No original protected audio or lyrics are included. Author-supplied photographs appear in the standalone V4 exhibition.
