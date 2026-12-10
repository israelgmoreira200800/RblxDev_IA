---
name: roblox-rig-animation-audit
description: Audit R15/R6 consistency, avatar skins, animation priorities and markers across players before importing or changing movement and ability animations.
---

# Rig and animation audit

1. Inspect Avatar Settings, StarterPlayer, Animate, Animator, and the actual characters of at least two players. Identify the rig chosen by the experience while preserving each player's appearance.
2. Inventory animation objects, IDs, marker names, priorities, looping, blend weights, and owner permissions. The reference list is `catalog/r15-reference-animations.csv`; those IDs are unverified for RELICS.
3. Compare a base R15 character with varied avatar proportions; check equip, idle, locomotion, M1–M5 and interruption. Measure joint and root motion in Studio, not only a preview.
4. Keep gameplay hit timing authoritative on the server. Do not alter approved animations or movement because a reference pack looks smoother.
5. Report exact mismatches, reproduction steps and any needed retarget/export work. Test respawn and second client before declaring compatibility.
