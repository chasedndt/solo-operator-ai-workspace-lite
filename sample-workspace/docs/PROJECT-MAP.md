# Project map

- Outcome: make a small launch-page change without touching deployment.
- Repository root: this sample workspace.
- Dirty-state boundary: preserve all files outside `src/landing/`.
- Current source of truth: `docs/CURRENT-STATE.md` and the active work order.
- Implemented: sample operating contract.
- Planned: one headline edit.
- Stale: none known.
- Unverified: production state and analytics.
- Allowed paths: `src/landing/`, `tests/landing/`, `evidence/`.
- Protected paths: `.env*`, `secrets/`, `production/`, billing and deployment configuration.
- Setup/build/test commands: project-specific; not included in this documentation sample.
- External-effect gates: approval before push, deploy, publication, purchase, or account changes.
- Next safe action: inspect the current headline and record acceptance criteria.
