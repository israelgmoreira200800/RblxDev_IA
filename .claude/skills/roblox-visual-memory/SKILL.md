---
name: roblox-visual-memory
description: Retrieve and record project-specific user feedback for Roblox animation, VFX, models, camera, sound, movement, and ability direction.
---

# Visual memory

Before designing an action or visual change, run `python scripts/visual-memory.py search --project <exact-game-name> --domain <area>` from the ClaudeBoss root. Also search relevant words for the actual move. Read both project and global matches. Treat approved lessons as preservation targets, rejected lessons as patterns to avoid, and preferences as direction, not measured outcomes. Newer corrections take priority; resolve conflicts with the user when the intent remains unclear.

After user feedback, record one focused lesson per distinct point with `add`. Keep the feedback faithful, name its source, include an evidence path when available, and make the lesson actionable. Only mark `approved` when the user explicitly approves the result. A self-review or playtest may be `needs-work`; neither is user approval. Never invent performance, footage, or quality scores. Keep context scoped to the correct game, and do not copy a RELICS-specific decision into another game's memory as a global rule.

When delivering an iteration, say which earlier lessons informed it, which feedback was just recorded, and what still needs an in-Studio check. The CLI stores data locally; do not present it as retraining or unsupervised improvement of the underlying model.
