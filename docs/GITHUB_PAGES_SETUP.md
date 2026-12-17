# Publishing The Architecture of Feeling on GitHub Pages

The [main exhibition](https://chrisdhayes.github.io/the-architecture-of-feeling/) now serves V4.0. The [versioned V4 exhibition](https://chrisdhayes.github.io/the-architecture-of-feeling/releases/v4.0/) is a stable direct browser link. Earlier editions remain preserved.

## Deployment configuration

This repository uses the manual GitHub Actions workflow [publish-interactive-pages.yml](../.github/workflows/publish-interactive-pages.yml), not branch-folder publishing. `release/pages-release.json` selects the root edition. The workflow requires an explicit edition and approval token, verifies the exact asset allowlist and hashes using `tools/stage_pages.py`, then configures, uploads and deploys Pages. The original `docs/index.html` remains untouched for rollback.

- V4.0: select `v4.0` and enter `PUBLISH-V4` after manifest approval.
- V3.2 rollback: update the manifest edition and select `v3.2` with `ROLLBACK-V3.2`. Whether V4 versioned routes remain staged is controlled by `v4_assets_approved`.

## Public locations

- [Main exhibit](https://chrisdhayes.github.io/the-architecture-of-feeling/)
- [Versioned V4.0](https://chrisdhayes.github.io/the-architecture-of-feeling/releases/v4.0/)
- [Research essay](https://chrisdhayes.github.io/the-architecture-of-feeling/research/essay/)
- [Design case study](https://chrisdhayes.github.io/the-architecture-of-feeling/design/)
- [Research library and six labs](https://chrisdhayes.github.io/the-architecture-of-feeling/research/v4/)
- [V3.2 preserved preview](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-2-listener-reach/)
- [V3.1](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-1-measured-dna/)
- [V3.0](https://chrisdhayes.github.io/the-architecture-of-feeling/previews/v3-measured-beta/)
- [V2.9](https://chrisdhayes.github.io/the-architecture-of-feeling/archive/v2-9/)
- [Original evidence lab](https://chrisdhayes.github.io/the-architecture-of-feeling/research/acousticbrainz/Measured_Evidence_Lab.html)

## Publication verification

[Successful V4.0 deployment, run 18](https://github.com/ChrisDHayes/the-architecture-of-feeling/actions/runs/50170489047), from commit `58563a07ca1c007c5b793bf9329c4f8b41327039`. The allowlist/integrity and Pages deployment steps passed. On December 17, 2026, the main URL, versioned V4 route, hosted research essay, design case study, research library, all six labs and V3.2 archive were opened successfully. This is route/render verification, not an exhaustive cross-browser, screen-reader or physical-device regression.

Do not use GitHub blob URLs to launch interactive HTML. Use the published Pages routes above; source files can be downloaded for local viewing.

The scientific and rights boundaries remain unchanged: archival observations are not verified studio masters or global popularity measures, no protected recording audio or lyrics are hosted, and personal interpretation remains distinct from measured evidence.
