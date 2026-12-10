---
name: asset-permission-probe
description: Audit ownership and runtime accessibility of Roblox animation, image, mesh, and audio IDs before reuse or import into RELICS.
---

# Asset permission probe

1. Locate each referenced ID in `catalog/asset-ids.json`, `catalog/r15-reference-animations.csv`, a model, or Luau source; retain its exact source path.
2. Distinguish file presence from experience permission. Verify the creator, sharing/license terms, and whether RELICS can load the asset in a separate local test place.
3. Check Output and rendering for missing image, animation, mesh, or audio; test as the intended player and in a second client where relevant.
4. Record each result in `catalog/asset-decisions.csv`: ID, owner, permission, fallback, test, and decision. Do not depend on private third-party IDs that fail or lack authorization.
5. Recreate or replace incompatible components with owned assets and verify again. Never claim permission from an ID alone.
