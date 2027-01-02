# Project status

Last updated: 2027-01-02 (Mexico City).

- Lab: `YosPadilla/example-project`, branch `main`.
- Production (read only): `YosPadilla/YosPadilla.github.io`, branch `main`.
- Production baseline: [4cf5992d5bc7](https://github.com/YosPadilla/YosPadilla.github.io/commit/4cf5992d5bc703fe9ac5c48f0c6dfddd116c9504).

## Phase 0
- Source code and assets copied from the pinned baseline without visual edits; 16 source blobs matched their original Git SHA. Lab README replaces the official README; original review notes retained.
- Existing local HTML src/href/poster references inspected: all 8 unique relative URLs resolve to baseline files; no root-relative URLs found among those references.
- Planning documents, workflow and empty gallery catalog prepared. No gallery rendering or new video previews implemented yet.
- Browser, visual, JavaScript interaction and end-to-end tests are pending; do not claim runtime equivalence from checksum validation alone.
- GitHub access and lab identity verified. No deployment or change to official site requested.

## Phase 1 — implemented and scoped acceptance passed
- Owner approved the Enterprise Blue identity on 2026-12-29. Updated the hero (name, stable value statement, animated focus), portrait frame, navigation, corporate palette, editorial project hierarchy, BI workspace, and shared component surfaces.
- Kept the static stack, all previous navigation ids, project/demo/CV links, media URLs, six projects and six BI cases. The font stylesheet now requests Inter and Cormorant Garamond only. No new photos, video or business claims.
- Added keyboard access for image galleries, a skip link, mobile-menu Escape, visible focus and reduced-motion handling (including typewriter and reveal). Filtered cards are hidden from keyboard navigation as well as visually.
- Verified: baseline HTML/CSS/JS Git blob hashes before edits; all original link/resource references retained (except intentionally changed font stylesheet and CSS/JS cache keys); local assets and gallery paths resolve; JS syntax and CSS block balance; core palette contrast 5.17–16.86:1. DOM simulation against the real HTML structure passed filters, accordions, image navigation/keyboard, six BI tabs and views, mobile menu, contact prefill/copy, simulated media events, and motion preference changes.
- Initial limitation: local Chromium executable was missing, so the initial phase relied on static/simulated QA. The later GitHub Actions browser run below passed responsive and interaction checks. GitHub Pages is disabled for the lab; no deployment performed.

## Phase 1 — follow-up
- Owner requested public brand “Yoshio Padilla” (including YP monogram). Changed navigation, hero, title/social metadata and footer; retained legal full name in existing metadata and CV.
- Added repeatable Playwright browser smoke checks at 360/768/1440px in both motion preferences and a read-only GitHub Actions workflow; no production deployment. First CI run failed before tests because ubuntu-latest used Ubuntu 26.04, unsupported by the pinned Playwright. Switched the workflow to Ubuntu 24.04 for retry. Local Chromium remains unavailable.
- Owner approved beginning Phase 2 while browser review was pending. Subsequent browser run passed (see acceptance checkpoint below).

## Phase 2 — implemented and scoped acceptance passed
- Owner authorized Phase 2. Two existing real recordings (mlandsE and electronic customs records auditor) now have opt-in, silent seven-second excerpts, with automatic repetition only when reduced motion is off. Play/pause, cancel load, pause on offscreen/hidden/filter changes, and poster/error fallback supported. The original full-demo links remain available.
- Video source is assigned on interaction, not on initial page load. Both genuine posters are local; mlandsE was encoded to a 1100px WebP (~30 KB), auditor original WebP (~12 KB). SAP remains its actual interactive demo and image; no fabricated video or project footage.
- Two optimized source-derived local MP4s are integrated: mlandsE record traceability (110.83–117.83 s, 95,034 bytes), auditor batch summary (62.35–69.35 s, 115,458 bytes). Both are 960×540, 7.00 s, one video stream/no audio, 210,492 bytes combined. The excerpts were selected after comparing four later samples of each public original; the original introduction-only clips were rejected.
- Reproducible, read-only manual artifact pipeline and encoder use pinned source recording commits and SHA verification. Source sample run [52591491481](https://github.com/YosPadilla/example-project/actions/runs/52591491481) succeeded; downloaded ZIP matched the published SHA-256 and selected clips passed ffprobe and frame review. No automatic commit or deployment.
- Verified: static project/BI counts, prior hrefs/ids, exact deferred local sources and local posters; JS syntax; simulated DOM interactions including opt-in playback, pause, excerpt repeat/single-shot, filter/offscreen pause and error fallback. Browser smoke checks use the actual optimized clips and passed in Chrome (see below).
- Scoped browser acceptance: [run 52592298960](https://github.com/YosPadilla/example-project/actions/runs/52592298960), commit `86538c385cc6`, succeeded in all six combinations: 360/768/1440px and normal/reduced motion. The actual local clips played silently, repeated or stopped per the preference, and paused on scroll-away. Layout overflow, mobile menu, four automation projects, all six projects, accordion, gallery zoom/keyboard, six BI tabs/views and contact prefill passed; no JS page errors. Initial failures were environment setup and an incorrect test expectation (three automation cards instead of the actual four), not a change to project categories.
- Reviewed all 18 generated screenshots (hero/project/BI at each width and motion setting). No layout clipping identified in the reviewed content; normal-motion captures can show transitions in progress. Artifact SHA-256 matched. CI intentionally blocks nonlocal network resources for reproducibility, so external BI images/icons/fonts are absent in these screenshots; their live availability, fully rendered online appearance, comprehensive accessibility and cross-browser audit are not certified. The original external URLs are retained; end-to-end external resource QA belongs to Phase 7.
- Phase 1 and Phase 2 are closed for their scoped lab acceptance criteria. Production main still matches `4cf5992d5bc703fe9ac5c48f0c6dfddd116c9504`. No Phase 3 without owner approval.

## Phase 3 — implemented and scoped acceptance passed
- Owner authorized Phase 3 on 2027-01-02. Added evidence blocks to mlandsE, SAP automation and customs records auditor, with clear separation between functional scope, approximate operational benchmark and synthetic demo results.
- Each of the six projects now exposes a case study. The three earlier academic/technical cases retain qualitative capabilities instead of misleading metric labels. Added a decision-support explanation to each of the six BI cases, based on its pinned public documentation; all original views, links and synthetic-data labels remain.
- Source and claim boundaries: [IMPACT_EVIDENCE.md](IMPACT_EVIDENCE.md). No new confidential information or unverified savings. The existing SAP benchmark is harmonized to approximately 100 materials.
- Static checks passed: all original href/src/poster/data-src/data-images/preview references (except the CSS cache key), IDs, categories, 6 projects and 6 BI tabs preserved; local assets resolve; 6 case panels, 3 impact blocks, 6 BI decisions, no eager video sources; JavaScript syntax unchanged and valid. Expanded real-browser smoke checks; both runs passed.

- Browser QA: [first run 53265765378](https://github.com/YosPadilla/example-project/actions/runs/53265765378) and [final run 53266141204](https://github.com/YosPadilla/example-project/actions/runs/53266141204), commit `499150ed251e`, both passed all six 360/768/1440px and normal/reduced-motion combinations. Verified evidence blocks, six accordions, six BI decision blocks/tabs/views, filters, galleries, mobile navigation, contact, local video playback, no horizontal overflow and no JS page errors.
- Reviewed the three impact blocks at all sizes and motion settings, plus section screenshots. In one first-run desktop capture, the opaque filter bar appeared partially clipped immediately following scroll; removed unnecessary backdrop blur and allowed paint settle in the test. Final desktop reduced-motion screenshot shows all six filters. Final artifact contains 36 screenshots and its SHA-256 was verified. New text contrast pairs measured 8.72–15.63:1. External fonts, BI images and other remote assets are deliberately blocked during local CI; live resource availability and comprehensive cross-browser/accessibility/release QA remain Phase 7 scope.
- Phase 3 is closed for scoped acceptance. Official main unchanged at pinned SHA; no production deployment. No Phase 4 without owner approval.

## Next approved scope
Await owner approval of Phase 4 (Professional journey). No production deployment.

## Backlog
- Optional: obtain cleared SAP footage if desired; retain the working interactive demo meanwhile.
- Phase 4: owner supplies real NASA Space Apps and HackMTY photos progressively; ASQ and other evidence only if available and approved.
- Verify current professional/academic status and claims before changing public copy; no unsourced awards or certification.
- Phase 7: confirm Pages deployment settings, run full QA, obtain separate production release approval.
