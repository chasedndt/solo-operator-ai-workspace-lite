# Quick bounded work order

- Job: refine one launch-page headline.
- Outcome: a clearer headline that names the audience and result.
- Allowed paths: `src/landing/`, `tests/landing/`, `evidence/`.
- Protected paths: everything in `policy/protected-paths.txt` and all unrelated dirty files.
- Acceptance: local test passes, diff contains only the intended copy change, and no external action occurs.
- Evidence: command result, diff summary, and a closeout note.
- Stop conditions: unclear source truth, failing unrelated tests, missing approval, or required changes outside allowed paths.
