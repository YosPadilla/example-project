# Changelog

## 2027-01-02 — Business impact
- Clarify project needs, contribution, method and evidence: mlandsE functional scope, SAP operational benchmark, auditor synthetic batch; distinguish intended reach and capabilities from measured outcomes.
- Add six BI decision-support statements based on public case documentation, retain project media and controls, and document claim boundaries.
- Extended browser tests to cover six case panels, three evidence blocks and six decision statements. Both runs passed all six viewport/motion configurations; removed unnecessary backdrop blur on the opaque filter bar after reviewing the first desktop screenshot and verified the final result in run 53266141204. External resource/release QA remains scoped to Phase 7.

## 2026-12-29 — Project motion experience
- Added opt-in muted seven-second previews for the two existing real demo videos with local genuine posters, explicit pause, automatic pause offscreen, error fallback and reduced-motion handling.
- Preserved the existing full-video and SAP demo links; local previews use real excerpts of record traceability and batch audit results; all original full-video links are retained.
- Added a manual read-only artifact pipeline and offline encoder. Verified two actual 960×540 seven-second clips with no audio, 210,492 bytes combined, by artifact hash, ffprobe and frame review; passed simulated media-state checks.
- Pinned browser CI to Ubuntu 24.04 and reused installed Chrome where available. Fixed an incorrect automation filter test expectation (four existing projects). Actual browser run 52592298960 passed 360/768/1440px in both motion preferences, including both real clips; reviewed 18 screenshots. External assets were deliberately blocked during deterministic local tests; live external resource and comprehensive release QA remain for Phase 7. No production changes.

## 2026-12-29 — Brand refinement
- Changed public brand to Yoshio Padilla and YP monogram; retained official full name and CV.
- Added a repeatable browser smoke test and read-only CI; later browser acceptance passed at all three viewport widths.

## 2026-12-29 — Visual identity
- Applied the Enterprise Blue visual system across the hero, navigation, projects, BI workspace and supporting sections.
- Retained existing media, links, navigation ids, project and BI case content; highlighted the three enterprise projects.
- Refined the typewriter and reveal behavior, filtered-card visibility, keyboard gallery access, focus and mobile menu.
- Passed static resource/anchor preservation, JS syntax, CSS block balance, core contrast and simulated DOM interaction tests. Real-browser responsive/visual checks subsequently passed in the scoped Phase 2 run; no deployment.

## 2026-12-29 — Foundation
- Imported original site code and assets from the pinned production revision.
- Added roadmap, proposed design tokens, handoff, working rules and media catalog structure.
- Preserved current visual design and site behavior at source level; browser and interaction checks remain pending.
- Initial repository bootstrap required a README commit before importing the baseline in a second commit.
