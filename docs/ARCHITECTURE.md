# Architecture

## Processing order

1. **Trend Hunter** — identify relevant education topics using dated public evidence and source URLs.
2. **SEO Intelligence** — inspect search intent and competitor title patterns. Do not invent search-volume figures.
3. **Subject Teacher** — draft a concise lesson for the selected subject and student level.
4. **Fact Checker** — verify calculations, formulas, definitions, dates, and claims. Unverified scripts must not proceed.
5. **Visual Agent** — plan suitable 2D animation, graphs, diagrams, or real-image assets.
6. **Voice & Language** — prepare natural Hindi-English narration and synchronized captions.
7. **Video Editor & QC** — assemble scenes, remove dead gaps, check audio, captions, pacing, and dimensions.
8. **Thumbnail Finalizer** — prepare thumbnail text and accurate title/description/tags.
9. **Publishing & Analytics** — upload as Unlisted, retain a review gate, then record performance.

The Master Agent will coordinate the stages. Topic history and performance notes will be stored as lightweight metadata.

## Initial safety gates

- Dry-run only until each integration has been tested independently.
- YouTube uploads must be Unlisted and require human review.
- Public publishing is blocked in the initial configuration.
- Never commit API keys, OAuth tokens, or credential files.
- Keep rendered media out of Git history and persistent workflow artifacts.
- Delete large temporary assets only after a successful upload is verified.
- If upload verification fails, retain temporary files for a limited retry/debug cycle.
- Do not modify the separate Bhakti Sur or existing website repositories.
