---
name: orient-project
description: Inspect and map an unfamiliar or resumed project before agent work. Use when starting in a repository, when project truth is unclear, when prior chat may be stale, or before a long-running implementation.
---

# Orient Project

Build a small evidence-backed map before proposing or changing work.

1. Discover the repository root, active branch or worktree, dirty state and available storage.
2. Read the closest agent instructions and the minimum source-of-truth documents relevant to the requested outcome.
3. Identify implementation, tests, build/release commands, protected paths, external-effect gates and unrelated dirty work.
4. Separate five states: current, stale, implemented, planned and unverified.
5. Write or update a project map using `references/project-map-template.md` when the work order permits it. Otherwise return the map in the response.
6. Name the next safe action and stop if authority, source truth or destructive scope is ambiguous.

Keep discovery bounded. Do not open secrets, normalize unrelated changes or infer that a passing local test means released or live.

## Output

Return the repository truth delta, important paths, allowed scope, protected boundaries, verification commands, unknowns and next safe action.
