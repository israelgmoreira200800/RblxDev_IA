---
name: blender-rig-export-check
description: Validate Blender character or prop rigs and animation export for Roblox R15 abilities; use for bones, scale, markers and root motion.
---

# Rig export check

1. Choose whether to animate a Roblox R15-compatible rig or a separate prop; document mapping to Studio joints before authoring.
2. In Blender, inspect rest pose, transforms, bone hierarchy, constraints, baked actions, naming, frame range and scale. Preserve an editable .blend.
3. Export one short proof clip and import into a disposable Studio place. Compare joint motion, root placement, looping and contacts on the actual player avatar.
4. Check animation ownership and playback permissions in the RELICS experience. Align animation markers with the server-approved combat timeline; do not make markers decide damage.
5. Test equip, sprint, M1 interruption, respawn and two avatar proportions. Log discrepancies before exporting the full set.
