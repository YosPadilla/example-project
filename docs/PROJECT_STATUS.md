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
- Added repeatable Playwright browser smoke checks at 360/768/1440px in both motion preferences and a read-only GitHub Actions workflow; no production deployment. The test script compiles, but browser execution has not yet been confirmed. Local Chromium remains unavailable.
- Owner approved beginning Phase 2 with browser review still pending. Preserve the Phase 1 acceptance caveat until screenshots and real-browser results are reviewed.

## Next approved scope
Phase 2 motion experience, with Phase 1 browser acceptance tracked separately. Production remains read only.

## Backlog
- Phase 2: record or obtain cleared demo clips and optimize them.
- Phase 4: owner supplies real NASA Space Apps and HackMTY photos progressively; ASQ and other evidence only if available and approved.
- Verify current professional/academic status and claims before changing public copy; no unsourced awards or certification.
- Phase 7: confirm Pages deployment settings, run full QA, obtain separate production release approval.
