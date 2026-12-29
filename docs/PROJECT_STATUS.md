# Project status

Last updated: 2026-12-29 (Mexico City).

- Lab: `YosPadilla/example-project`, branch `main`.
- Production (read only): `YosPadilla/YosPadilla.github.io`, branch `main`.
- Production baseline: [4cf5992d5bc7](https://github.com/YosPadilla/YosPadilla.github.io/commit/4cf5992d5bc703fe9ac5c48f0c6dfddd116c9504).

## Phase 0
- Source code and assets copied from the pinned baseline without visual edits; 16 source blobs matched their original Git SHA. Lab README replaces the official README; original review notes retained.
- Existing local HTML src/href/poster references inspected: all 8 unique relative URLs resolve to baseline files; no root-relative URLs found among those references.
- Planning documents, workflow and empty gallery catalog prepared. No gallery rendering or new video previews implemented yet.
- Browser, visual, JavaScript interaction and end-to-end tests are pending; do not claim runtime equivalence from checksum validation alone.
- GitHub access and lab identity verified. No deployment or change to official site requested.

## Phase 1 — implemented; browser acceptance pending
- Owner approved the Enterprise Blue identity on 2026-12-29. Updated the hero (name, stable value statement, animated focus), portrait frame, navigation, corporate palette, editorial project hierarchy, BI workspace, and shared component surfaces.
- Kept the static stack, all previous navigation ids, project/demo/CV links, media URLs, six projects and six BI cases. The font stylesheet now requests Inter and Cormorant Garamond only. No new photos, video or business claims.
- Added keyboard access for image galleries, a skip link, mobile-menu Escape, visible focus and reduced-motion handling (including typewriter and reveal). Filtered cards are hidden from keyboard navigation as well as visually.
- Verified: baseline HTML/CSS/JS Git blob hashes before edits; all original link/resource references retained (except intentionally changed font stylesheet and CSS/JS cache keys); local assets and gallery paths resolve; JS syntax and CSS block balance; core palette contrast 5.17–16.86:1. DOM simulation against the real HTML structure passed filters, accordions, image navigation/keyboard, six BI tabs and views, mobile menu, contact prefill/copy, simulated media events, and motion preference changes.
- Limitation: local Chromium executable was missing; real browser rendering at 360/768/1440px, actual media playback, external asset availability and comprehensive accessibility checks remain pending. The DOM simulation does not replace browser testing. GitHub Pages is disabled for the lab; no deployment performed.
- Phase 1 is not yet accepted as complete. Review the updated lab in a real browser and fix any visual or interaction regressions before closing; do not start Phase 2 without owner approval.

## Phase 1 — follow-up
- Owner requested public brand “Yoshio Padilla” (including YP monogram). Changed navigation, hero, title/social metadata and footer; retained legal full name in existing metadata and CV.
- Added repeatable Playwright browser smoke checks at 360/768/1440px in both motion preferences and a read-only GitHub Actions workflow; no production deployment. First CI run failed before tests because ubuntu-latest used Ubuntu 26.04, unsupported by the pinned Playwright. Switched the workflow to Ubuntu 24.04 for retry. Local Chromium remains unavailable.
- Owner approved beginning Phase 2 with browser review still pending. Preserve the Phase 1 acceptance caveat until screenshots and real-browser results are reviewed.

## Phase 2 — motion implementation; final media and browser acceptance pending
- Owner authorized Phase 2. Two existing real recordings (mlandsE and electronic customs records auditor) now have opt-in, silent seven-second excerpts, with automatic repetition only when reduced motion is off. Play/pause, cancel load, pause on offscreen/hidden/filter changes, and poster/error fallback supported. The original full-demo links remain available.
- Video source is assigned on interaction, not on initial page load. Both genuine posters are local; mlandsE was encoded to a 1100px WebP (~30 KB), auditor original WebP (~12 KB). SAP remains its actual interactive demo and image; no fabricated video or project footage.
- Source recordings remain remote; the initial excerpts are bounded in the player but the browser may download more bytes than the seven-second segment. Do not claim that the physical videos are optimized yet.
- Added `tools/prepare_preview.py` and a read-only GitHub Actions artifact build to transcode two pinned owner-provided recordings (no audio, 5–8 s, target <=1.5 MB per clip). No automatic commit or deployment. Initial excerpt start is 0 seconds, subject to owner/visual review; choose better timestamps as needed. Generated clips will be wired into the site only after artifact/visual verification.
- Verified: static project/BI counts, prior hrefs/ids, exact deferred sources and local posters; JS syntax; simulated DOM interactions, including opt-in playback, silence, pause, excerpt repeat/single-shot, filter/offscreen pause and error fallback. Encoder produced a 7.00s silent 610,517-byte file from a disposable test pattern (not public project footage). Real source media playback/clip artifact and browser screenshots are still pending; CI attempt tracked separately.
- Phase 2 is not yet accepted as complete. Finish visual QA and verify actual media output before closing.

## Next approved scope
Phase 1/2 real-browser validation and actual preview artifact review; integrate verified optimized clips. No Phase 3 or production deployment without approval.

## Backlog
- Phase 2: review actual silent preview artifacts and use local optimized clips; obtain cleared SAP footage if desired.
- Phase 4: owner supplies real NASA Space Apps and HackMTY photos progressively; ASQ and other evidence only if available and approved.
- Verify current professional/academic status and claims before changing public copy; no unsourced awards or certification.
- Phase 7: confirm Pages deployment settings, run full QA, obtain separate production release approval.
