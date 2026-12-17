# The Architecture of Feeling — RA-01 Evidence Integrity Report
Christopher Hayes | 7 December 2026 | Research assurance working record

**Disposition: CONDITIONAL PASS — internal reconciliation passed; source-level and release issues remain open.** Creative milestone Beta 2.6 unchanged; no GitHub write or release authorized.

## Scope and methods
Inspected locked HTML, milestone archive and manifest, six standalone labs and available JSON evidence files. Read the published V3.2 `docs/index.html` via the GitHub connector (blob `ff897e122c946d094ec44620f91394b66b160265`), extracting its `AOF_V3_EVIDENCE`, `REACH32` and `ALBUM_PROXY32` objects. Independently recomputed median/IQR normalization from source values in the connector execution environment; compared deterministic FNV-1a reconciliation fingerprints locally across sorted ID/metadata, ten four-decimal standardized features, and quality/proxy/listening counts. These non-cryptographic fingerprints detect ordinary discrepancies, not malicious modification. Full raw archive retrieval and rehashing were not performed. Original source file cannot be downloaded into the local runtime (DNS blocked), so the recording register uses canonical track keys, source references, flags, checked local vectors and counts; most individual MBID, codec, extractor and raw hash fields remain blank until enriched using the full source snapshot. The accompanying script supports that enrichment with `--source` and verifies the Git blob hash; this optional path has not been exercised here. The script requires the locked HTML, milestone ZIP, six LAB HTML files and associated evidence JSON files from the project. It does not change the experience.

## Results
- Locked file SHA-256 `343c9250af36662dd3a76da3cbdb26d03ee9e751c8c0ecfbdd3c91c68af83851`; archive manifest checks and archive/local HTML identity pass.
- 18 local structural checks passed; these are not a new end-to-end UX regression test or independent reproduction of research findings.
- V3.2 source: 167 catalogue entries, 148 selected source observations (103 matched/lossless-tagged, 44 lossy, 1 identity flagged), 7 unresolved historical, 12 ineligible post-window, 0 independently approved masters. All 148 have source hash fields and parity flags; no duplicate non-null selected MBID. These are recorded fields, not independently rehashed raw files.
- V4: 168 selectable entries (166 studio core plus two extensions); 146 eligible core recordings (102 lossless-tagged, 44 lossy), 1 eligible extension (lossless-tagged But Not Tonight), 21 not eligible (7 unresolved, 1 identity-flagged, 12 outside archive, 1 unreconciled extension). Core coverage 146/166 = 87.95%; extension-inclusive eligible coverage 147/168 = 87.50%; pre-2023 core 146/154 = 94.81%.
- 144 exact-ID listening observations including But Not Tonight; 3 alternate album-version proxies, therefore 143 exact core rows for main analyses. All remote reach-row acoustic MBID crosswalks match selected source MBIDs; no reported count pairs violated 0 < listeners <= listens. Counts are frozen historical observations, not current/global streaming figures.
- Matching remote/local fingerprints: metadata 01e45c99; reach 51ff9ebe; normalized features d5f3fda3; all 15 per-album vector fingerprints match. LAB-02, LAB-03, LAB-05 rows match locally; LAB-04 embedded object equals local JSON; six original lab payloads match files byte-for-byte. The embedded explorer's base and extension match the parent; named family registry partitions all 147 candidates with no overlap. Independent hierarchy/weights/name-profile validation remains RA-02.

## Evidence boundaries and issue register
| ID | Severity | Finding | Required action / disposition |
|---|---|---|---|
| E01 | High | Zero verified masters; archived crowd-sourced submitted files with mixed codecs and extractor versions (116 beta1, 32 beta2 among 148 selected observations). | Do not call them verified masters. Retain source candidate labels. Obtain/export source manifest and raw artifact bytes; audit hashes and version-specific feature compatibility. |
| E02 | High | Codec confounding: Ultra 12/12 lossy; Exciter 12/12 observed lossy; Playing the Angel 11/12 lossy. | RA-02 compare eligible and lossless cohorts, fixed normalization; where too few lossless tracks, report not estimable. Avoid asserting encoding caused differences. |
| E03 | High | Memento Mori: 0/12 acoustic observations. AcousticBrainz stopped collection in 2022. | Show coverage gap, not zero sound. No interpolation or cross-method substitution. Separately assess lawful access and same-version extractor feasibility, reprocess comparison subset if new method is necessary. Not a blocker for bounded historical exploratory release. |
| E04 | High | Enjoy the Silence selected observation has album/title identity flags; 7 other historical tracks unresolved. | Exclude flagged and missing rows from acoustic calculations; show explicit missing status and recover verified candidates only. |
| E05 | High | But Not Tonight (canonical a05_us_extension_01, local ext-166) is null in shared base rows and patched locally into DNA/discovery. Affected base-row consumers can incorrectly indicate missing. Pleasure, Little Treasure (ext-167) has no source entry. | Introduce single canonical recording registry in separate successor; alias ext-166 and missing-* legacy IDs to preserve links. Clearly mark edition extensions; use explicit per-exhibit cohort rules. Confirm Pleasure, Little Treasure edition and recording identifier, do not fabricate vector. |
| E06 | High | Three alternate-ID listening proxies: Personal Jesus, Home, The Bottom Line. | Default exact-ID analysis; visually distinguish proxies and always display both IDs. Report listen counts per user as repeat-listening intensity, not affection, emotional resonance, total global popularity or chart performance. |
| E07 | Medium | Normalization matches fixed 146-song core at four decimals; standardization is not original-unit measurement. | Label Space Between and scatter axes explicitly as median/IQR units where applicable; tempo estimates may have octave ambiguity. Distinguish chord-change proxy from actual harmonic analysis. |
| E08 | Medium | Seven larger families and eleven smaller groups cover all eligible candidates. Names are editorial labels, not genres. | RA-02 reproduce hierarchy/partition, assess sensitivity and re-evaluate descriptive names under alternate weights/cohorts. |
| E09 | Medium | November 5 Toronto concert setlist conflicts with official tour archive. | Retain 23 catalogue-song sequence, corroborated by DM Live Wiki and setlist.fm; note taped intro and separately reported birthday interlude; cite discrepancy rather than silently replacing. Performance variants not equivalent to measured studio recordings. |
| E10 | Release blocker | Private photographs include identifiable family images and third-party stage artwork/signage. | Confirm photographer/usage rights and explicit permission to publish identifiable family images; review appropriate cropping or public-safe alternatives. Do not publish private milestone as-is. |
| E11 | Medium | Original six labs use studio-core scopes; extension available in newer selected exhibits only. | Explicitly state cohort per exhibit; never silently combine different denominators. |
| E12 | Release blocker | Complete source-level crosswalk export, source archive rehash, independent reproduction, cross-browser/physical device/accessibility/regression and permissions not complete. | Complete appropriate assurance gates before public release. Resolve or explicitly accept residual source risks with narrower claims. |

## Toronto 2023 setlist — source conflict
The supplied 23-song catalogue sequence agrees with DM Live Wiki and setlist.fm, including Home and Strangelove and Condemnation opening the encore. Contemporary November 6 Live in Limbo review corroborates these moments. The official tour archive lists different songs at the same date, including Sister of Night, Speak To Me, A Question Of Lust, Soul With Me, Wrong and Waiting For The Night. Treat this as a source conflict; distinguish a 23-song repertoire sequence from a complete chronological performance log (setlist.fm separately reports a taped Speak to Me intro and Happy Birthday to You interlude). Do not assign individual photos to exact song moments without evidence. No performance audio retrieved or hosted.

## Data dictionary
| Field / feature | Definition / units |
|---|---|
| local_id / source_track_id | Experience-specific key and V3.2 canonical track key; extension alias explicitly mapped. Not a MusicBrainz recording ID. |
| acoustic_mbid / listening_mbid | Selected audio-feature source recording ID and listening-count ID. Empty register fields require source export, not implied absence. |
| scope / evidence_status | Studio core or edition extension; eligible lossless/lossy, unresolved, flagged, outside archive, or unreconciled extension. |
| codec / extractor / raw_source_sha256 | Archived submitted-file metadata and source payload fingerprint (not hash of master audio). |
| unique_listeners / total_listens | ListenBrainz recording-specific historical counts, snapshot 2026-11-09. |
| listens_per_listener | Total listens / unique listeners. Arithmetic average, not individual repeat probability or preference. |
| author_favourite | Declared author selection, not inferred from listening. |
| named_family_balanced | Editorial name of stored subtree under baseline balanced configuration. |
| z_1 | Estimated tempo (original unit BPM). |
| z_2 | Onset rate (events/sec). |
| z_3 | First beat-histogram peak spread (source units). |
| z_4 | Spectral centroid (Hz, brightness proxy). |
| z_5 | Spectral flux (source units, spectral change). |
| z_6 | Bark-band flatness dB statistic (source units). |
| z_7 | Pitch-class entropy (source units). |
| z_8 | Chord-change rate proxy (source units). |
| z_9 | Algorithmic average loudness (source units, not LUFS). |
| z_10 | Algorithmic dynamic complexity (source units). |
All z columns are dimensionless robust-normalized values (x - core median)/core IQR; not original physical units. Reference median/IQR pairs from remote source calculation in the above order: (114.365322113,29.389322281), (3.558631420,1.406419516), (0.288994908,0.256659474), (1074.251403810,514.810791018), (0.086351991,0.030577989), (0.173480809,0.048059523), (2.122176170,0.393037111), (0.060911966,0.027611610), (0.821289510,0.216278315), (4.120873690,1.699118972). Fixed 146-core reference; four-decimal stored core vectors, extension retained at higher precision.

## Source registry (reviewed 2026-12-07)
- Project V3.2 evidence payload: https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/main/docs/index.html (observed blob SHA above); raw-source manifest and detailed metadata embedded in AOF_V3_EVIDENCE. Recorded ListenBrainz workflows 42719376842 and 42722017809; artifacts 13718044402 and 13721490817, not freshly downloaded.
- AcousticBrainz project and licence: https://acousticbrainz.org/ ; https://musicbrainz.org/doc/AcousticBrainz ; archive structure https://acousticbrainz.org/download ; discontinuation and reliability limitations https://musicbrainz.wordpress.com/2022/02/16/acousticbrainz-making-a-hard-decision-to-end-the-project/ . CC0 feature data does not license recordings, album art or photographs.
- ListenBrainz popularity API definitions: https://listenbrainz.readthedocs.io/en/latest/users/api/popularity.html ; V3.2 source payload documents acquired_at_utc 2026-11-09T23:18:43.358894+00:00 and alternate proxy snapshot 2026-11-09T23:37:59.311692+00:00. Source joins checked, not a new live API retrieval.
- Toronto date and conflicting official listing: https://archives.depechemode.com/past_tours/mementomoritour/dates.html ; corroborating repertoire https://www.setlist.fm/setlist/depeche-mode/2023/scotiabank-arena-toronto-on-canada-73a1bab1.html ; https://dmlive.wiki/wiki/2023-11-05_Scotiabank_Arena,_Toronto,_ON,_Canada ; contemporary review https://www.liveinlimbo.com/2023/11/06/concert-reviews/depeche-mode-at-scotiabank-arena.html .

## Gate recommendation
Proceed to RA-02 on the bounded existing dataset, in parallel with completing the source crosswalk export and rights review; no public release approval. RA-02 must independently reproduce all six laboratory claims, quantify sensitivity to source quality and feature weights, assess missingness and confounding, verify family name evidence, and classify each claim robust/conditional/exploratory/not supported. Any corrections in a separately versioned successor; preserve Beta 2.6 byte-for-byte and do not push GitHub. Deferred Listening Layer remains outside release scope; retain Substack design case study and research essay as separate publication deliverables.
