---
name: prepare-release-proof
description: Assemble bounded build, package, install and smoke evidence for a release candidate. Use before publishing software, digital-product archives, installers, websites or marketplace deliverables.
---

# Prepare Release Proof

1. Resolve the exact source revision, candidate version and intended artifact list.
2. Read the release manifest and identify platform, signing, account and publication gates.
3. Build into a reproducible output location without deleting ambiguous prior artifacts.
4. Record artifact names, sizes and hashes.
5. Run the documented install, open, smoke or content checks in the environments actually available.
6. Compare the candidate with the manifest, storefront claims, screenshots, licence, support policy and changelog.
7. Produce a proof pack using `references/release-proof-template.md`.

Mark unavailable environments as not tested. A built archive is not published, an uploaded artifact is not live, and matching version labels do not prove source parity. Stop before push, deployment, signing, purchase or publication unless separately authorized.
