# The Architecture of Feeling — RC1 / RC-01 provenance review
Christopher Hayes | 12 December 2026 | Private review candidate

## Decision and gate status
- RC-01: archived recording-level provenance reconciliation and enrichment completed; conditional pass subject to explicit archival-source limitations. Raw-file rehashing and independent master verification not completed.
- RC-02/03: combine experience quality, full regression, accessibility, responsive and performance testing into one gate; next stage. The 110 targeted checks do not substitute for that gate.
- RC-04: separate photo-permissions gate removed at the author's request (author states these are his photographs). No independent legal clearance asserted. Keep the private preview private until explicit final public-release approval; no GitHub write.
- RC-05: prepare release-aware GitHub deployment, preserved historical editions, links, versioning and rollback. Research essay and Substack design case study retained. Listening Layer deferred.

## Source checks (17/17)
Read-only reconciliation of pinned GitHub commit `ad7de1b0d8fce24a89097382fe985281d1ba9b97`. Catalogue title/album/year/scope matches archived HTML. 147 eligible source rows match the crosswalk by canonical ID, MusicBrainz recording ID, category, codec and lossless status. 144 exact listening observations and three alternate-ID proxy observations reconcile against the embedded listening data. Every selected source has ten finite descriptors, a distinct recording identifier and a syntactically valid stored SHA-256 (148 unique values). All 167 archived catalogue records indicate master identity not verified.

| Pinned file | Git blob SHA |
|---|---|
| [docs/index.html](https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/ad7de1b0d8fce24a89097382fe985281d1ba9b97/docs/index.html) | `ff897e122c946d094ec44620f91394b66b160265` |
| [research/catalogue/data/full_catalogue_167.csv](https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/ad7de1b0d8fce24a89097382fe985281d1ba9b97/research/catalogue/data/full_catalogue_167.csv) | `beb49012132ee45d9119e115e7e4603912fcc221` |
| [research/popularity/data/sonic_dna_147_crosswalk.csv](https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/ad7de1b0d8fce24a89097382fe985281d1ba9b97/research/popularity/data/sonic_dna_147_crosswalk.csv) | `e20651d90d17971499dc1fb889071e0f6f054128` |
| [research/popularity/data/v32_listener_reach_147_provenance.csv](https://github.com/ChrisDHayes/the-architecture-of-feeling/blob/ad7de1b0d8fce24a89097382fe985281d1ba9b97/research/popularity/data/v32_listener_reach_147_provenance.csv) | `76c6936629b1c9a730fb9fe9ece1a288a4be3539` |

## Enriched registry and experience
168 selectable records: 166 studio-core plus two extensions; 148 selected archive observations (147 eligible, one identity-flagged); 20 entries without a selected archive source (seven unresolved historical, twelve Memento Mori, one Pleasure, Little Treasure extension). 146 core eligible observations and one measured edition extension. All 148 selected observations now carry acoustic MBID, codec, extractor version, reported bitrate, original source flags and stored raw-source SHA-256. All 147 eligible rows carry listening MBID, with proxy status explicitly distinguished. Source bit rate 0 is displayed as not reported, not a measured zero bitrate. 93 FLAC, 11 ALAC (one excluded), 43 MP3 and one AAC selected observations. 116 beta1 and 32 beta2 extractor records. Exact original flags preserved including blank flags for 18 lossy candidates. No new audio data acquired. Existing numerical vectors, original core cohorts, photographic assets and embedded labs/explorer bytes unchanged.

## Boundaries and remaining limitations
Stored raw-source hashes are metadata, not independent verification of the corresponding bytes. Zero raw archive files rehashed and zero masters verified during this stage. Lossless tagging does not verify the master. The local runtime was unable to fetch the original raw GitHub HTML via network; metadata was transferred from the connector-readable pinned source in three checked batches (50/50/48 rows; FNV-1a fingerprints b1d9f5f9, 63a467e7, a5fb89c8). The source-side reconciliation was performed against the four actual files; the local builder checks the transcribed batches and joins canonical IDs, not the complete source bytes. Independent archive retrieval/rehashing remains desirable if raw data becomes available; do not silently convert it into a passed check. The absence of Memento Mori measures, Enjoy the Silence exclusion, unresolved historical candidates and extension identity remain documented. No causal or emotional inference added.

## Validation
- 17/17 source-side checks, 10/10 summarized local integrity checks, 110/110 targeted browser/static checks (4 static; 53 desktop and 53 mobile). Additional assertions run in build script.
- Chromium Playwright injected HTML, 1440×1000 and 390×844. Tests include provenance counts, exact/proxy IDs, excluded identity, unchanged base data and assets, all 24 modes, Passport, Space Between, Universe bridge, no uncaught errors and no horizontal overflow. Not full accessibility, cross-browser or physical-device testing.
- Beta 3 SHA-256 `7420a48e8f26ee79f9fc10ba5fcab2589d605080bf3e24076ebc61bad4ef4f57` preserved.
- RC1 HTML SHA-256 `4dd642f8a5cad63d286983d4d01646cf09cc3cccd667b581d6496b04b442efee`.
- RC1 registry SHA-256 `54ecb1512bf773e6471e5f53bc5e823838f2a6e4fd2d5beb9fe06f1eb3ca35b1`.

## Next combined gate: RC-02/03
1. End-to-end scroll narrative from opening through Home; all exhibit modes, state, song selection, collections, links, exports, overlays, keyboard and history/return behavior.
2. Desktop/mobile/tablet layout, touch/zoom/drag, focus handling, accessible names, reading order, contrast, reduced motion, text scaling and screen-reader checks where supported.
3. Performance: load/interaction timing, image decoding, lazy iframe behavior, local/hosted differences, JS errors, payload size and browser compatibility. Clearly distinguish simulated tests from real-device testing.
4. Fix demonstrated defects only; preserve locked creative direction and research evidence. Issue matrix with severity, reproducible steps, fixes and residual limitations. Release freeze subject to final approval.

## Rebuild
Extract the support ZIP. Place the unchanged Beta 3 HTML and Beta 2.6 HTML beside its contents (not included because they contain private photos). Run `python RC01_build.py`, then `python RC01_validate.py` (requires Python Playwright and `/usr/bin/chromium`). The registry is supplied; the compact source batches are data and the report explains their derivation. Do not upload the private HTML without approval. 
