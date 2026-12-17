---
title: "The Architecture of Feeling"
subtitle: "What data reveals about Depeche Mode — and what it cannot"
author: Christopher Hayes
date: "December 12, 2026 · Research manuscript v1.0 · Author review"
lang: en-CA
---

# Abstract

What does it mean for a band to retain a recognizable musical identity across four decades of creative change? This exploratory single-artist case study investigates Depeche Mode's studio catalogue (1981–2023), integrating archived acoustic descriptors, recording-specific listening observations and a declared personal preference list. Of 166 studio-core tracks across fifteen albums, 146 have eligible acoustic candidates; an edition extension brings the acoustic hierarchy to 147 recordings. A fixed median/interquartile-range normalization and balanced weighting of rhythm, timbre, harmony and dynamics support six complementary analytical laboratories. Independent computational reproduction and sensitivity analysis identify a comparatively robust departure between *Violator* and *Songs of Faith and Devotion*, distinct dimensions of musical exceptionality and context-dependent associations between acoustic features and listening reach. The named acoustic families are reproducible under the baseline model but change under alternative weights and source-quality filters. Four original frameworks separate measurement, computational inference, interpretation and lived meaning; characterize continuity and departure; distinguish reach from resonance; and situate these forms of evidence within a listener's personal history. The central argument is that acoustic analysis can reveal meaningful structural relationships, but neither acoustic proximity nor listening counts establishes emotional attachment. The study is accompanied by an interactive narrative exhibition and an auditable research record. Findings are bounded by uneven archival coverage, unverified recording masters, mixed codecs and an observational listening population.

**Keywords:** music information retrieval; Depeche Mode; acoustic similarity; narrative visualization; listening behaviour; autobiographical memory; sensitivity analysis.

# 1. Before the data, there was a feeling

I was fourteen when *Music for the Masses* became my gateway into Depeche Mode. I returned repeatedly to *Never Let Me Down Again*, then worked backwards through the band's earlier music. The Toronto concerts of 1988 and 1990 became part of my own chronology. Decades later, at Scotiabank Arena in November 2023, the experience had become something shared with my family. The music was no longer simply an object of interest: it had accompanied me through changing schools, relationships, adulthood and parenthood.

This history is why I wanted to investigate the band's music, and also why I needed to resist the temptation to make the data prove what I already felt. There is a danger in treating numerical resemblance as a complete account of musical identity. A recording may be acoustically close to a favourite without eliciting the same memories. A recording may be played frequently because it is familiar, widely promoted or easy to encounter, without being the most personally meaningful one. My perspective as a devotee is a source of questions, not a representative sample or independent validation.

Depeche Mode offers a productive case because continuity and reinvention coexist within the same catalogue. Fifteen studio albums span *Speak & Spell* (1981) to *Memento Mori* (2023) (Depeche Mode, n.d.). The project treats those releases as a defined population rather than a sample from the whole history of popular music. It asks whether measurable relationships persist across eras, how particular albums differ, and how much of a listener's relationship with music those relationships can explain.

The distinction matters beyond this band. Music information retrieval (MIR) enables computational comparison of audio features; research on musical emotion and autobiographical memory demonstrates why listeners' experiences require different evidence (Juslin & Västfjäll, 2008; Janata, 2009). The ambition here is not to replace listening with analysis. It is to use analysis as a way of listening more attentively.

**Research questions.** How cohesive are albums in the observed feature space, and where do their profiles depart or recur? How stable are acoustic families and local neighbours under alternative assumptions? What associations exist between sound, reach and repeat listening, and how do they depend on context? What can declared preference and personal history add that acoustic and behavioural data cannot? These questions are exploratory; the analysis does not test a preregistered causal or predictive model.

# 2. F01 — The layers of musical identity

An acoustic descriptor is already a selective representation of sound. Estimated tempo, onset rate and spectral centroid describe particular characteristics of an archived submitted file; they do not capture the complete composition, arrangement, performance, lyrics or production history. A distance calculated from descriptors represents a second abstraction. A name assigned to a cluster is a third act of interpretation. A listener's emotional experience is a further, different kind of evidence.

The distinction is consistent with MIR's emphasis on computational feature extraction (Bogdanov et al., 2013; Porter et al., 2015) and the psychological literature's recognition that emotions induced by music arise through multiple mechanisms, including expectancy and episodic memory (Juslin & Västfjäll, 2008). Janata (2009) provides evidence linking familiar music to autobiographical salience in a specific neuroimaging study. That literature motivates the separation; it does not validate this project's individual memories or its cluster labels.

![Figure 1. The layers of musical identity: four levels and the evidence required at each.](figures/F01_Layers_of_Musical_Identity.png){width=100%}

*Figure 1. Original conceptual synthesis by Christopher Hayes (2026), informed by Bogdanov et al. (2013), Porter et al. (2015), Juslin and Västfjäll (2008), and Janata (2009). The levels are evidence boundaries, not a psychological sequence.*

The framework is deliberately asymmetric: a measurement can support a computation given stated assumptions, but a computation cannot, by itself, establish an emotional interpretation. Moving from one level to another requires additional evidence appropriate to the claim. The analytical engine supplies measurements and relationships; the author supplies provisional names and contextual readings; the listener supplies personal meaning. This separation prevents a category error that would otherwise undermine the project: mistaking the accessibility of a numerical proxy for the validity of the concept it supposedly represents.

# 3. Evidence and methods

## 3.1 Population, source provenance and eligibility

The project uses precomputed AcousticBrainz descriptors rather than downloading or extracting audio. AcousticBrainz was designed as a community platform for collecting music information derived from audio (Porter et al., 2015), using Essentia's analysis capabilities (Bogdanov et al., 2013). Its community collection ended in 2022, and its maintainers discussed data-quality and reliability challenges (Porter, 2022). Consequently, all twelve *Memento Mori* tracks are represented in the catalogue but have no eligible acoustic measurements in this archive. Absence is not a measured zero.

The selected candidate registry covers 166 studio-core entries and two edition extensions. The 167-entry original archive includes *But Not Tonight*, while the interactive registry additionally includes *Pleasure, Little Treasure* without an eligible acoustic observation. *Enjoy the Silence* has an archived candidate with unresolved title and album identity flags and is excluded from acoustic analysis. Seven other historical studio tracks remain unresolved. This produces 146 eligible core tracks (88.0%) across fourteen albums and 147 eligible candidates when the measured extension is included. The 148 selected observations include one flagged exclusion. The current registry records 93 FLAC, 11 ALAC, 43 MP3 and one AAC observation; one ALAC candidate is excluded. Thus, the eligible population contains 103 lossless-tagged and 44 lossy candidates (102 and 44 within the core).

| Analytical cohort | n | Purpose |
|---|---:|---|
| Studio-core catalogue | 166 | Population and coverage |
| Eligible studio core | 146 | Album, distinctiveness and main acoustic research |
| Lossless-tagged studio core | 102 | Source-quality sensitivity |
| Eligible core + extension | 147 | Sonic Universe hierarchy |
| Exact listening-ID studio core | 143 | Primary reach and preference analyses |
| Exact listening-ID lossless core | 101 | Listening sensitivity |
| Full selectable registry | 168 | Interactive catalogue, including missing evidence |

**Table 1.** Analysis populations. Denominators are not interchangeable. Source: Hayes (2026a, 2026b, 2026c).

Provenance reconciliation against the frozen repository commit verifies the consistency of catalogue identifiers, selected recording IDs, listening joins and stored hash metadata. All 148 selected observations have recording IDs, codec, extractor version and stored source-payload SHA-256 values. There are 116 extractor beta1 and 32 beta2 observations. No raw source file was independently rehashed and no recording master was independently verified. A MusicBrainz identifier and lossless tag are not proof of a particular studio master; a valid hash string is not confirmation that the underlying bytes were retrieved. These are material limits on the evidentiary claim, not merely technical notes.

## 3.2 A deliberately interpretable acoustic model

Ten descriptors were selected to represent four families: rhythm (tempo, onset rate, beat-histogram peak spread); timbre (spectral centroid, spectral flux, Bark-band flatness); harmony (pitch-class entropy, chord-change-rate proxy); and dynamics (algorithmic average loudness and dynamic complexity). These families are operational groupings, not exhaustive or statistically independent dimensions of music. Tempo estimates can have half/double-time ambiguity; the loudness descriptor is not LUFS; chord-change rate is a proxy, not score-level harmonic analysis.

For each descriptor, the original value is centred by the median and divided by the interquartile range of the 146 eligible studio-core observations. The reference scale is fixed across sensitivity runs; stored core vectors are rounded to four decimals. Distance is the square root of the weighted sum of squared normalized differences. Each family receives one quarter of the total weight, divided equally across its descriptors (1/12 for each rhythm and timbre descriptor; 1/8 for each harmony and dynamics descriptor). Equal family weights are an explicit modelling choice, not a discovery about human perception. No normalization is refitted when a cohort is filtered.

Six laboratories examine complementary questions. LAB-01 uses mean within-album pairwise distance for cohesion. LAB-02 measures distance to the catalogue median, distance to the leave-one-out album centroid, and mean distance to five nearest neighbours. LAB-03 examines rank associations with listening outcomes. LAB-04 compares album centroids and uses weighted principal components for visual context. LAB-05 compares declared favourites and defines exploratory discovery thresholds. LAB-06 offers explainable suggestions from full-space similarity and multiple selected anchors. The Living Sonic Universe uses average-linkage hierarchical clustering on 147 candidates; the display partitions the tree by recursively splitting subtrees larger than 32 leaves. This produces a navigable hierarchy, not an empirically established optimum number of natural groups.

## 3.3 Listening and preference evidence

ListenBrainz's recording popularity endpoint provides total listens and unique listeners (MetaBrainz Foundation, n.d.). The project preserves a snapshot acquired on November 9, 2026. Of 147 eligible acoustic candidates, 144 have exact recording-ID listening observations; three (*Personal Jesus*, *Home*, *The Bottom Line*) have explicitly labelled alternate-recording proxies. The studio-only exact-ID analyses use 143 observations. An alternate version's count is not assigned to the measured recording as if it were an exact match.

Reach is unique listeners; repetition is total listens divided by unique listeners. This ratio is not a retention probability, a measure of the distribution of listening across individual users, or a direct report of affection. The author declares 29 favourites across the full selectable catalogue; 22 fall within the primary exact-ID core cohort. No listener-level demographic data, emotional annotations, promotion histories or experimentally controlled exposure were collected. The listening dataset represents recorded activity in a particular community and snapshot, not worldwide streaming or the whole fan population.

## 3.4 Reproduction and sensitivity

The independent Python implementation (NumPy, SciPy and scikit-learn) reproduces the stored outputs from the frozen input vectors, not the browser's JavaScript engine. Maximum absolute discrepancies for album dispersion are within its original four-decimal reporting precision; the three distinctiveness measures and album centroid distances match to floating-point precision. The 18 stored baseline group memberships reproduce exactly. This is computational reproducibility, not replication with independently collected recordings (National Academies of Sciences, Engineering, and Medicine, 2019).

Sensitivity tests vary family weights across 200 seeded Dirichlet(8, 8, 8, 8) draws (seed 20261209), centred on equal weights. Separate emphasis cases assign 55% to one family and 15% to each other family. Lossless-only comparisons retain at least three observed tracks per album; no missing album is bridged. Leave-one-track-out and leave-one-album-out tests probe the influence of particular observations. Frequencies in this deliberately selected weight distribution are not statistical confidence levels or probabilities of the true model. No confirmatory significance tests or causal claims are made. The full claim register and independent reproduction script are documented in Hayes (2026b).

# 4. F02 — Continuity and departure

## 4.1 An album is a territory, not a single point

In the balanced model, *Sounds of the Universe* has the lowest mean within-album distance (0.642), followed by *Violator* (0.727). *Ultra* has the highest observed dispersion (1.390). The contrast is not a judgment of quality: an acoustically cohesive album is not necessarily artistically uniform, and a diverse album is not necessarily more ambitious. Rather, these scores describe how tightly or widely the observed recordings are distributed in a particular feature space.

Both extrema persist across all 200 near-balanced weight scenarios. The lossless-tagged cohort retains *Sounds of the Universe* as the most cohesive (0.586). The *Ultra* claim is materially weaker, because all twelve of its eligible recordings are lossy. *Exciter* likewise has no eligible lossless-tagged candidates; *Playing the Angel* has only one. Restricting to lossless-tagged recordings therefore changes both recording quality and historical coverage. The finding is not that compression caused *Ultra*'s diversity. It is that this dataset cannot disentangle those explanations.

## 4.2 A creative departure, observed acoustically

The largest of thirteen observed adjacent-album centroid distances is between *Violator* (1990) and *Songs of Faith and Devotion* (1993): 0.891 under balanced weights, and 0.927 in the lossless-tagged comparison. It is largest in 190 of 200 near-balanced draws. Under strong timbre emphasis, *Ultra* to *Exciter* becomes the largest; under strong harmony emphasis, *Playing the Angel* to *Sounds of the Universe* takes that position. The feature family contribution to the squared baseline distance is dynamics 67.9%, rhythm 21.1%, timbre 8.3% and harmony 2.8%.

![Figure 2. Continuity and departure: observed adjacent album centroid distances and the feature-family contribution to the 1990–1993 transition.](figures/F02_Continuity_and_Departure.png){width=100%}

*Figure 2. Original analytical synthesis by Christopher Hayes (2026). Source: LAB-04 and RA-02 (Hayes, 2026b). Bars encode weighted ten-dimensional centroid distances, not elapsed time or artistic change. The 2017–2023 transition is not estimable.*

This makes the earlier transition a defensible point of investigation, rather than a proof of artistic causation. In a 1998 promotional interview, Alan Wilder described the 1993 album's move towards a more performance-based approach (Mute Records, 1998). That retrospective testimony supplies an independent historical perspective, not a causal explanation of the 67.9% contribution of dynamics. Production, arrangement, recording quality and mastering may all influence the descriptors. It would be a mistake to infer production decisions from the distance alone.

## 4.3 Recurrence is not regression

Chronology also obscures some relationships. The balanced distance between *Violator* and *Sounds of the Universe* (2009) is 0.217 despite their nineteen-year separation. This is an acoustic echo in the model, not proof of direct influence or a conscious return to an earlier style. The album PCA captures 74.26% of weighted centroid variation in two dimensions; the underlying distances are calculated in all ten. A chart may reveal proximity, but the projection cannot substitute for the full calculation.

The Continuity and Departure framework therefore separates three questions: how different are successive album profiles, what drives that difference within the model, and which similarities recur across eras? It also preserves absence as a fourth consideration. Fourteen observed album profiles do not constitute a complete measurement of forty-two years of creative history. The open position of *Memento Mori* is essential to the honesty of the narrative.

# 5. Sonic Families and Beautiful Exceptions

## 5.1 A musical geography with movable boundaries

The signature radial dendrogram offers a different organization of the catalogue. Rather than treating release year as the primary relationship, it groups recordings by their distances across the ten normalized descriptors. Seven larger families and eleven smaller subtrees or outliers form 18 baseline groups. The names Quiet Voltage, Polished Pulse, Shifting Surface, Electric Edge, Steady Glow, Restless Weave and Shadow Circuit are editorial descriptions of group feature profiles. For example, Quiet Voltage has lower average normalized loudness and onset rate but greater dynamic complexity; Electric Edge has a brighter mean spectral centroid and higher chord-change proxy. The names invite exploration without asserting genres, moods or inherent musical essences.

| Principal family | Tracks | Lossless | Weight overlap | Lossless overlap |
|---|---:|---:|---:|---:|
| Quiet Voltage | 18 | 13 | .625 | .765 |
| Polished Pulse | 31 | 29 | .765 | .794 |
| Shifting Surface | 7 | 5 | .400 | .333 |
| Electric Edge | 11 | 10 | .846 | 1.000 |
| Steady Glow | 16 | 13 | .500 | .467 |
| Restless Weave | 24 | 2 | .885 | .222 |
| Shadow Circuit | 14 | 13 | .464 | .786 |

**Table 2.** Best-match Jaccard overlap (intersection/union); median across the 200 weight draws versus lossless-only best match on retained tracks. Matches need not be one-to-one. Source: Hayes (2026b).

The display rule matters: changing the maximum subtree size from 32 to 20, 24, 40 or 50 yields 22, 19, 16 or 14 groups. The median adjusted Rand index (ARI; Hubert & Arabie, 1985) across the 200 draws is 0.675; the median mean top-ten neighbour overlap is 86.1%. These metrics quantify different properties and should not be treated as interchangeable stability percentages. Together they suggest that many local relationships persist even as larger territories reorganize.

The most revealing contrast is Restless Weave. Its weight overlap is high, but 22 of its 24 members are lossy; only two members survive the lossless filter. Its lossless overlap of .222 cannot establish that compression created the family. It establishes that stability under weighting and stability under source filtering are different questions. Electric Edge, by contrast, retains all ten surviving members in an exactly matching group under the tested lossless partition. A defensible interactive model should let the visitor change weights, retain a curated name only for exact matching memberships, and disclose the difference between a stable local relationship and a contingent broader territory.

## 5.2 Distinctiveness is not one thing

The Beautiful Exceptions laboratory separates three forms of distinctiveness. Under balanced weights, *Junior Painkiller* is furthest from the catalogue median (1.834), *Pimpf* is furthest from its own album's leave-one-out centroid (1.798), and *Jazz Thieves* has the greatest mean distance to its five closest neighbours (1.223). They lead their respective measures in 114, 131 and 198 of 200 weight configurations. The first and third are lossy *Ultra* candidates. Neither the ranking nor the label establishes artistic novelty.

This is an important extension to the evolution framework. An album can be diverse because it contains outliers, because its centre differs from another album, or because its tracks occupy several regions; these are not the same proposition. A recording may be typical of the catalogue but exceptional within its own release. A different recording may have no close local analogue while still being relatively central overall. A single composite exceptionalism score would erase those distinctions. Maintaining three independent definitions keeps the analysis useful for discovery and makes disagreement between rankings intelligible rather than treating it as a defect.

# 6. F03 — The reach–resonance divide

A recording's musical neighbours and its audience reach are different analytical objects. The latter depends on exposure, familiarity, social influence, distribution, promotion, release history and individual circumstances, in addition to possible acoustic effects. In an experimental artificial music market, Salganik et al. (2006) demonstrated that social influence can increase the inequality and unpredictability of success. That work does not identify the drivers of Depeche Mode listening; it provides a reason to avoid interpreting popularity as an intrinsic sonic property. Likewise, Rentfrow et al. (2011) studied preference using listener responses, not acoustic similarity alone.

## 6.1 Context changes the association

The primary listening analysis compares catalogue-wide Spearman rank associations with pooled Pearson correlations of centred within-album fractional ranks. The second statistic is a within-context descriptive perspective, not a second global Spearman coefficient. Albums contribute according to their track counts, and baseline distinctiveness statistics remain fixed for comparability.

| Feature vs. reach | Catalogue | Within album | Within album, lossless |
|---|---:|---:|---:|
| Onset rate | −.048 | +.332 | +.271 |
| Average loudness | −.051 | +.275 | +.157 |
| Five-neighbour isolation | −.046 | −.273 | −.253 |
| Bark-band flatness | −.211 | −.318 | −.261 |
| Pitch-class entropy | +.301 | +.210 | +.118 |

**Table 3.** Exact-ID associations with unique listeners. Global n = 143; lossless n = 101. Source: Hayes (2026b).

The onset-rate result is especially instructive. The near-zero catalogue-wide association becomes moderately positive within album, and its direction persists when individual albums are removed (range +.291 to +.375) or the analysis is restricted to lossless-tagged observations. Local isolation shows the opposite within-album direction. This suggests that comparisons relative to the musical context can expose relationships obscured by pooling. It does not establish that adding rhythmic events increases listening or that familiar sounds cause popularity. Track order, singles promotion, audience composition and release history remain plausible untested confounders. Pitch-class entropy's global association declines to +.079 in the lossless cohort, a reminder that not all apparently interesting relationships are equally robust. This is a descriptive context effect, not a claim that a formal Simpson's paradox or causal within-album effect has been established.

## 6.2 Reach, repetition and preference are separable

![Figure 3. The reach–resonance divide: actual exact-ID listening observations and an explicit boundary around personal meaning.](figures/F03_Reach_Resonance_Divide.png){width=100%}

*Figure 3. Original analytical and conceptual synthesis by Christopher Hayes (2026). Source: LAB-05 and ListenBrainz snapshot, November 9, 2026 (Hayes, 2026b; MetaBrainz Foundation, n.d.). Dashed thresholds are editorial discovery rules, not natural partitions. The scatter does not measure resonance.*

Within the exact-ID core cohort, my 22 declared favourites have median reach of 51,643.5 listeners compared with 25,034 for 121 other recordings, and median listens per listener of 7.84 compared with 5.35. The direction persists in the lossless-tagged cohort. This describes my declared list as a group; it does not validate a recommendation algorithm or generalize to fans. Neither higher reach nor more repetition demonstrates deeper attachment. Total-listen-per-listener ratios can be influenced by a small number of frequent listeners; the aggregate data cannot identify who returned, why, or whether they did so over many years.

The Hidden Gems Atlas operationalizes another discovery question: what has relatively low reach but comparatively high repetition? Using below-median reach and at-least-75th-percentile repetition, *Condemnation* meets the catalogue-wide rule; album-relative comparisons identify *I Sometimes Wish I Was Dead*, *Broken* and *Should Be Higher*. Under lossless-only filtering the album-relative list changes. A hidden gem is therefore a transparent editorial selection rule, not an objective discovery of neglected artistic worth. The value is in making that choice adjustable, explaining why a song surfaced, and inviting a listener to make their own judgment.

# 7. F04 — The architecture of feeling

The preceding results point toward a synthesis. Acoustic measurements tell us something about recorded sound. Computational comparisons allow us to ask new questions about cohesion, evolution and resemblance. Listening records give us a partial view of audience behaviour. Yet the personal meaning of the music emerges through a different kind of evidence: the listener's experience, memory and interpretation.

![Figure 4. The architecture of feeling: sound, behaviour and memory meet in the listener's context.](figures/F04_Architecture_of_Feeling.png){width=100%}

*Figure 4. Original conceptual synthesis by Christopher Hayes (2026), informed by Juslin and Västfjäll (2008), Janata (2009) and Rentfrow et al. (2011). Connections indicate complementary perspectives, not a tested causal pathway.*

For example, *Home* is not especially meaningful to me because its estimated tempo is about 151 BPM, its spectral centroid approximately 1,017 Hz, or its onset rate about 4.23 events per second. Those values describe a provisional archived MP3 candidate. Its balanced nearest neighbours include *A Photograph of You*, *Puppets* and *The Sun & the Rainfall*. This is a useful invitation to listen again, but it cannot establish whether those recordings are equally meaningful to me or to another person. Its alternate recording-ID listening counts must likewise remain separate from its selected acoustic candidate. The song's central place in the exhibition comes from my declared preference and autobiographical account, not an emotional score.

The Toronto photographs document moments in a shared concert experience, not a time-aligned acoustic analysis. A photograph does not establish which song was being performed without additional evidence; the contemporary concert accounts and supplied repertoire sequence also conflict in places with the official archive. That conflict is documented in RA-01 rather than resolved by treating official status as infallibility (Hayes, 2026a). The personal narrative is a situated account, not a formal qualitative study of fans. It is precisely this limited, transparent role that allows it to coexist with numerical research without being misrepresented as validation.

The fourth framework is an interpretive synthesis, not an empirically fitted psychological model. Its contribution is to clarify why multiple evidence types belong together without being collapsed into one metric. The listener is not a residual variable after acoustic and behavioural explanation. The listener brings experiences that were never in the measurement system.

# 8. From analysis to an interactive research instrument

The companion exhibition uses narrative visualization to make the research approachable while retaining independent exploration. Segel and Heer (2010) distinguish the balance of author-directed narrative and reader-driven discovery; Munzner (2009) emphasizes validation at multiple levels of visualization design. The exhibition applies these principles through an unfolding story, contextual analytical instruments, a searchable and focusable radial hierarchy, named families, source-quality filters, a recording-level evidence passport and a personal portrait. These decisions help visitors move from a musical question to an understandable representation, then explore evidence and return to the story.

The design is part of the research communication, not evidence that the findings are true. In particular, the educational Signal Plate and Space Between experiment illustrate musical concepts without claiming to measure time-resolved silence or isolated stems. The project distinguishes artistic visual motifs, measured observations, model outputs and reflection. Full methodological detail is available separately from the default narrative. The release candidate has passed a targeted scripted suite across Chromium viewport sizes (Hayes, 2026d); this is not a formal accessibility certification or a user study. Whether the design improves comprehension or discovery is a distinct research question. A later design case study will examine how and why the experience evolved; it is not part of the empirical argument here.

# 9. Limitations, falsification and next research

The strongest limitation is archival representativeness. The population of studio tracks is explicit, but the observed subset is neither complete nor random. Source quality and release era are entangled. The same recording identifier can point to submissions with differing provenance, and mixed extractor versions introduce a comparability question. Lossless-only sensitivity reduces one concern while introducing cohort changes. It does not isolate codec effects. Ten aggregate features omit lyrics, instrumentation identification, structure over time, musical arrangement and listener perception. The independent computation verifies results on frozen inputs rather than newly extracted features.

The second limitation is interpretation of observational listening. Recording-ID ambiguity, service participation and historical exposure limit generalization. The primary analyses deliberately exclude three proxy joins; a wider dataset would require version-level alignment rather than silently merging recordings. Preference is a self-declared list, not a random sample. The weights, display partition and hidden-gem thresholds are chosen design parameters. Descriptive associations and perturbation results are not confirmatory statistical inference. The interactive suggestions have not been evaluated against prospective listener choices.

These limitations point to constructive next steps. First, independently retrieve and hash archived descriptors where available, compare extractor versions on shared lawful inputs and verify recording editions. A lawful, consistent re-extraction across a comparison subset and *Memento Mori* would test whether historical contrasts survive source harmonization; adding measurements from an incompatible extractor would not solve the problem. Second, compare alternative feature sets and distance metrics, use held-out albums or recordings, and investigate how musical structure over time changes the picture. Third, test listening associations with matched release histories, singles exposure and longitudinal, appropriately governed listener-level data. Fourth, recruit consenting listeners for a study of perceived similarity, autobiographical salience and suggested-song enjoyment, with preregistered measures. A reader-comprehension evaluation could test whether the design's progressive disclosures actually improve understanding of uncertainty. Each would address a different boundary, rather than promising one definitive model of musical feeling.

## Claim disposition

| Finding | Defensible wording |
|---|---|
| Album cohesion | Sounds of the Universe is the lowest observed dispersion under the tested cohorts and weights. |
| Creative departure | Violator to Songs of Faith and Devotion is the largest observed baseline adjacent transition; most near-balanced draws agree. |
| Ultra diversity | Highest observed dispersion, conditional on lossy-source evidence. |
| Sonic Families | A reproducible, exploratory partition under balanced weights and a display rule, not natural genres. |
| Local acoustic relationships | Many top-ten neighbours persist under tested weight changes, not necessarily across new sources. |
| Listening associations | Descriptive and context-sensitive; not causal drivers. |
| Favourite patterns | Description of one declared list, not representative preferences. |
| Personal feeling | A listener's account; not inferred from acoustics or listening totals. |

**Table 4.** Selected claims and publication boundaries, derived from the RA-02 claim register (Hayes, 2026b).

# 10. Conclusion — Home

I started with a question about a band that has accompanied me through my life. The research has given that question greater specificity. Albums can have different degrees of acoustic cohesion. Creative departures can be measured under declared assumptions. Familiar recordings can inhabit unexpected territories. A song's unusual position can depend on what it is compared with. The audience's listening behaviour can exhibit patterns that change with context. And even the most carefully constructed hierarchy cannot explain the particular significance of a song to an individual.

The largest lesson is not simply that data has limits. It is that respecting those limits can make a research experience more meaningful. The discipline of separating measurement, inference, interpretation and lived meaning is what allows the analytical and personal narratives to stand beside each other. The missing evidence remains visible; the family names remain exploratory; the visitor is free to discover a different Depeche Mode from mine.

**Data can reveal the architecture of music. Only the listener can reveal the architecture of feeling.**

# Research availability and disclosures

This is an author-review manuscript, not a peer-reviewed publication. The accompanying interactive release candidate remains private pending RC-05 and final approval. The original public V3.2 evidence is pinned to commit `ad7de1b0d8fce24a89097382fe985281d1ba9b97`; the four source blobs are listed in RC-01. The research packages include the cohort definitions, archived crosswalk, claim register, normalized input vectors, reproduction code and detailed sensitivity outputs; the complete raw-source archive has not been independently verified. No copyrighted music is bundled. The Listening Layer remains deferred. The author is a longtime fan and declared his own preference list; the study uses AI-assisted drafting, software development and analytical review, with final responsibility for claims and publication resting with the author. The manuscript does not claim an institutional affiliation or peer review. Author review is requested for the first-person prose and AI-assistance disclosure.

# References

Bogdanov, D., Wack, N., Gómez, E., Gulati, S., Herrera, P., Mayor, O., Roma, G., Salamon, J., Zapata, J. R., & Serra, X. (2013). Essentia: An audio analysis library for music information retrieval. In *Proceedings of the 14th International Society for Music Information Retrieval Conference* (pp. 493–498). https://zenodo.org/records/1415016

Depeche Mode. (n.d.). *The archives: Discography—Albums*. https://archives.depechemode.com/discography/albums/index.html

Hayes, C. (2026a, December 7). *The Architecture of Feeling: RA-01 evidence integrity report* [Project research record]. Accompanying research package.

Hayes, C. (2026b, December 9). *The Architecture of Feeling: RA-02 research assurance* [Project research record, independent computation, and results]. Accompanying research package.

Hayes, C. (2026c, December 12). *The Architecture of Feeling: RC-01 provenance review* [Project research record and recording registry]. Accompanying research package.

Hayes, C. (2026d, December 12). *The Architecture of Feeling: RC-02/03 experience assurance report* [Project validation record]. Accompanying research package.

Hubert, L., & Arabie, P. (1985). Comparing partitions. *Journal of Classification, 2*, 193–218. https://doi.org/10.1007/BF01908075

Janata, P. (2009). The neural architecture of music-evoked autobiographical memories. *Cerebral Cortex, 19*(11), 2579–2594. https://doi.org/10.1093/cercor/bhp008

Juslin, P. N., & Västfjäll, D. (2008). Emotional responses to music: The need to consider underlying mechanisms. *Behavioral and Brain Sciences, 31*(5), 559–575. https://doi.org/10.1017/S0140525X08005293

MetaBrainz Foundation. (n.d.). *Popularity—ListenBrainz API documentation*. https://listenbrainz.readthedocs.io/en/latest/users/api/popularity.html

Munzner, T. (2009). A nested model for visualization design and validation. *IEEE Transactions on Visualization and Computer Graphics, 15*(6), 921–928. https://doi.org/10.1109/TVCG.2009.111

Mute Records. (1998, August 4). *Singles 86–98 EPK* [Promotional interview; transcript hosted by Depeche Mode Live Wiki]. https://dmlive.wiki/wiki/1998-08-04_Singles_86-98_EPK%2C_Mute_Records

National Academies of Sciences, Engineering, and Medicine. (2019). *Reproducibility and replicability in science*. The National Academies Press. https://doi.org/10.17226/25303

Porter, A. (2022, February 16). *AcousticBrainz: Making a hard decision to end the project*. MetaBrainz Blog. https://musicbrainz.wordpress.com/2022/02/16/acousticbrainz-making-a-hard-decision-to-end-the-project/

Porter, A., Bogdanov, D., Kaye, R., Tsukanov, R., & Serra, X. (2015). AcousticBrainz: A community platform for gathering music information obtained from audio. In *Proceedings of the 16th International Society for Music Information Retrieval Conference* (pp. 786–792). https://mtg.upf.edu/node/3320

Rentfrow, P. J., Goldberg, L. R., & Levitin, D. J. (2011). The structure of musical preferences: A five-factor model. *Journal of Personality and Social Psychology, 100*(6), 1139–1157. https://doi.org/10.1037/a0022406

Salganik, M. J., Dodds, P. S., & Watts, D. J. (2006). Experimental study of inequality and unpredictability in an artificial cultural market. *Science, 311*(5762), 854–856. https://doi.org/10.1126/science.1121066

Segel, E., & Heer, J. (2010). Narrative visualization: Telling stories with data. *IEEE Transactions on Visualization and Computer Graphics, 16*(6), 1139–1148. https://doi.org/10.1109/TVCG.2010.179
