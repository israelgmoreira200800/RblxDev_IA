---
name: reference-place-audit
description: Inspect a Roblox reference place read-only before reusing any model or effect; use when browsing downloaded places, VFX showcases, or movement systems.
---

# Reference place audit

1. List Studio instances and identify the exact file. Keep the RELICS instance separate. Read the relevant Studio tool guidance before invoking APIs.
2. In Edit mode, count descendants by class, identify named candidates and exact DataModel paths, and enumerate scripts/remotes and asset IDs around each candidate. Do not run unknown showcase scripts.
3. Compare candidates with the existing RELICS architecture and record structural evidence in `catalog/STUDIO_INSPECTIONS.md` and `catalog/asset-decisions.csv`.
4. Review provenance and permissions with `asset-permission-probe`. Extract only a reviewed component into a disposable test copy after backup and authorization to edit. Never merge a full place.
5. Mark visual behavior, performance, and compatibility as unverified until observed. Report what was inspected and what was not.
