# Portfolio roadmap

Objective: an original corporate portfolio focused on business intelligence, enterprise systems and digital transformation, with an approachable professional identity.

| Phase | Scope | Acceptance criteria |
| --- | --- | --- |
| 0 | Foundation | Import pinned baseline, establish lab workflow, docs and media structure; production unchanged |
| 1 | Visual identity | Blue-led corporate layout, responsive hero, navigation and project cards; existing interactions preserved |
| 2 | Motion experience | Short real demo loops with poster, muted playback, pause controls and reduced-motion support |
| 3 | Business impact | Explain project problem, role, method and verified outcomes; keep demos and six BI cases accessible |
| 4 | Professional journey | Clear experience, education, verified certificates and incremental event gallery |
| 5 | Living portfolio | Selective public GitHub activity with cache/fallback; no fabricated activity |
| 6 | Global edition | Spanish/English parity, verified CV links and consistent professional language |
| 7 | Quality and release | Mobile/desktop, keyboard, contrast, link and performance checks; owner reviews release and separately authorizes official publication |

## Architecture

Retain static HTML/CSS/JavaScript and GitHub Pages compatibility; no framework migration without a demonstrated need. Keep existing asset paths intact. Organize new data in `data/`, and new assets in `assets/gallery/` and `assets/videos/`. All site-local URLs must work beneath a repository path as well as at the root.

- Gallery: `data/gallery.json` is the future catalog. Add real photos progressively, with alt text and caption. Hide empty groups; no fabricated evidence.
- Video: introduce only in Phase 2; use actual recordings (synthetic or cleared data), not decorative placeholders.
- Content: preserve mlandsE, SAP material automation, customs records auditor, existing projects and Power BI cases. Distinguish training, participation, actual work and certification.
- Production: never automatically deploy from lab. Promote only reviewed website files, not planning and agent documentation; confirm actual Pages settings before release.

Checkpoint each phase separately and record tests, limitations and decisions. Do not start the next phase without approval.
