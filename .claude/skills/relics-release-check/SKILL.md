---
name: relics-release-check
description: Review a RELICS change in Studio before local save or release, checking gameplay regression, client/server authority, Output, cleanup, and the exact target place.
---

# RELICS verification

1. Identify the intended open Studio instance and inspect changed scripts or assets.
2. Compare the requested acceptance criteria with observed Studio playtests; include miss, hit, interruption, repeated use, death, respawn, and two clients where relevant.
3. Check Output for new errors and ensure temporary debug instances and connections are removed.
4. Verify that the existing unarmed combo, movement, camera, and animations still work when a feature is disabled.
5. Report exact changes, tests run, tests not run, and remaining issues. Save locally only; publishing requires an explicit instruction.
