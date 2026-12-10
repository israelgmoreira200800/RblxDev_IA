---
name: roblox-project-intake
description: Identify and inspect the active Roblox game before editing. Use for a new game, a switched Studio place, an ambiguous project, or a broad request to improve a Roblox experience.
---

# Project intake

1. List Studio instances. Record the selected instance, edit/play mode, place ID, universe ID, and local file when available. Never infer the intended game solely from the last conversation.
2. Read the game's local instructions, style guide, source map, and existing test notes. Inventory relevant scripts, remotes, assets, inputs, data ownership, and gameplay loops. Keep this read-only.
3. Write a compact project brief: game name, goal, current implementation, protected systems, target platforms, visual direction, and one acceptance test. Mark unknowns explicitly.
4. For broad work, rank the next three improvements by player impact, implementation effort, and regression risk. Choose one coherent slice and define a rollback point.
5. Before editing, verify that the Studio instance still matches the brief. Back up substantial place changes. If another place is open, stop and reselect.
6. Route work to existing focused skills. Use `roblox-premium-action-production` for movement/combat visual quality and `roblox-quality-gate` for final verification. Do not load unrelated project profiles.

Output the exact game and selected place, the chosen slice, dependencies, what will be preserved, and the test that will prove completion. Do not claim a test was run merely because it appears in a checklist.
