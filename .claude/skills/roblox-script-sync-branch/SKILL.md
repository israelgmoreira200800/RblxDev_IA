---
name: roblox-script-sync-branch
description: Set up or audit Studio Script Sync one reviewed code-only branch at a time in an existing RELICS place.
---

# Script Sync branch

1. Read `source/SCRIPT_SYNC_PLAN.md` and Roblox's current Script Sync documentation. Confirm the actual local place and the definitive destination; create a local backup.
2. Select `ServerScriptService.Relics` first only after confirming its current descendants remain scripts/folders. Avoid asset-heavy branches such as `ReplicatedStorage.Relics`.
3. In Studio, sync the selected folder with `source/ServerScriptService/Relics` in the installed ClaudeBoss folder. Review the initial conflict for each script; never choose bulk overwrite blindly.
4. Change a reversible comment on one side and verify it appears on the other, run focused tests, then restore or retain the intentional change and save locally.
5. Record synced branches and conflicts. Do not activate temporary paths or publish the place.
