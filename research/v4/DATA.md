# Data and evidence catalogue
[Project home](../../README.md) · [Research methodology](README.md) · [Design case study](design/README.md)

Start with the recording provenance table for a track-by-track view. GitHub can display CSV and JSON files; use **Download raw file** to save them for analysis. The tables are frozen results of this specific exploratory study, not a live feed.

## Core datasets

| File | Grain / purpose | Key fields |
| --- | --- | --- |
| [Catalogue register](../catalogue/data/full_catalogue_167.csv) | Earlier catalogue inventory, including scope and archival lookup policy. Not the final V4 analytical population. | `track_id`, `title`, `album`, `year`, `scope`, archive URL |
| [V4 recording register (RA-01)](ra01/RA01_recording_register.csv) | Candidate and missing/flagged recording rows, joined with frozen features, listening observations and preference markers. | `local_id`, `source_track_id`, `evidence_status`, `acoustic_mbid`, `listening_join`, `z_1`–`z_10` |
| [V4 album coverage](ra01/RA01_album_coverage.csv) | Studio-album coverage and eligible source-quality counts. | `studio_tracks`, `eligible_lossless`, `eligible_lossy`, `missing_or_flagged`, `eligible_pct` |
| [V4 recording provenance (RC-01)](rc01/RC1_recording_provenance.csv) | Enriched recording-level source and identity receipts. Recommended for provenance review. | `canonical_id`, `runtime_id`, `archive_metadata_status`, `raw_bytes_reverified`, `master_identity_verified` |
| [Listening reach provenance](../popularity/data/v32_listener_reach_147_provenance.csv) | Selected acoustic vs displayed listening recording IDs, exact/proxy observations and reuse notes. | `acoustic_recording_mbid`, `display_recording_mbid`, `display_unique_listeners`, `display_total_listens`, `display_status` |
| [Sonic DNA crosswalk](../popularity/data/sonic_dna_147_crosswalk.csv) | Earlier crosswalk from catalogue IDs to provisional recording identifiers and source attributes. Includes unqueried statuses. | `track_id`, `recording_mbid`, `source_category`, `codec`, `source_lossless` |
| [Personal preference evidence](essay/AOF_Research_Essay_v1/data/LAB-05_preference_evidence.csv) | Evidence for the author's declared favourites and reach/resonance comparison. | Consult the accompanying [LAB-05 evidence](ra02/LAB-05_evidence.json) and research report. |

## Analytical results

| Dataset | Use |
| --- | --- |
| [LAB-01 album statistics](ra02/lab01_album_statistics.json) | Album-level dispersion and coverage |
| [LAB-02 exceptions](ra02/LAB-02_evidence.json) | Distances and unusual recording profiles |
| [LAB-03 listening comparison](ra02/LAB-03_evidence.json) | Acoustic/listening associations |
| [LAB-04 album change](ra02/LAB-04_evidence.json) | Album centroid distances and projected structure |
| [LAB-05 reach vs resonance](ra02/LAB-05_evidence.json) | Preference and listening comparisons |
| [RA-02 independently reproduced results](ra02/RA02_results.json) | Full calculations, scenarios, family membership and reproduction outputs, including LAB-06 |
| [Research claim register](ra02/RA02_claim_register.csv) | Claim-by-claim support classifications and publication boundaries |
| [RA-01 reconciliation](ra01/RA01_reconciliation.json) | Historical reconciliation and integrity checks |
| [RC-01 source reconciliation](rc01/RC01_source_reconciliation.json) | Recording-provenance resolution record |

## How to interpret the columns

- **Identifiers:** `source_track_id` (catalogue identity), `canonical_id` / `runtime_id` (RC-01 reconciliation), and MusicBrainz recording MBIDs identify different aspects of the data. Join only on documented identifiers, not song titles alone. Keep edition extensions distinct.
- **Eligibility:** `evidence_status`, `source_flags`, `codec` and `archive_metadata_status` describe available archive evidence. Lossless-tagged does not imply a verified master. Missing/flagged rows must not be filled with zero or fictitious features.
- **Acoustic features:** `z_1`–`z_10` are the fixed normalized descriptor vector used by the research; consult the [RA-02 report](ra02/RA02_Research_Assurance_Report.md) and [reproduction script](ra02/RA02_reproduce.py) for descriptor order, normalization and weighting.
- **Listening:** unique listeners and total listens are observed recording-ID-linked counts. `listens_per_listener` is a derived ratio; exact-ID and labelled alternate-ID proxy observations remain distinct. Missing values are not zero counts.
- **Interpretation:** `author_favourite` is a personal selection. `named_family_balanced` is the editorial name of an exploratory grouping under the balanced configuration, not a genre or emotion label.
- **Provenance:** `source_reference`, `raw_source_sha256`, `raw_bytes_reverified` and `master_identity_verified` are receipts/statuses, not a claim that archived source bytes or mastering were independently validated.

## Reproduce, cite and reuse responsibly

The frozen calculation and requirements are documented in [Research and methodology](README.md). [RA-02 evidence checksums](ra02/SHA256SUMS.txt) identify frozen inputs; prior-stage files and scripts are preserved rather than silently rewritten.

Sources include MusicBrainz recording metadata, AcousticBrainz archive descriptor submissions, ListenBrainz listening observations, the artist's official discography and the author's personal preferences. Each upstream dataset retains its own reuse conditions. Check the source terms before republishing material. The project hosts no original protected music audio or lyrics and makes no blanket open-data licence claim.

When citing an analysis, identify the specific filename, version or commit and any applicable source citation; report the eligibility filters and whether alternate-ID proxies were included.
