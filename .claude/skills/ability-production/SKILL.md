---
name: ability-production
description: Coordinate a complete RELICS ability from combat mechanic through R15 animation, layered VFX, audio, multiplayer validation, performance, and Studio playtest. Use when building or refining a special ability.
---

# Ability production

1. Identify the exact open place and the user's requested phase. Inspect the existing input, combat timeline, remotes, state machine, animation assets, VFX conventions, and style guide. Consult `catalog/PLACES.md`, `catalog/STUDIO_INSPECTIONS.md`, and `catalog/VISUAL_LIBRARY.md`. Back up the local place before substantial edits.
2. Have `ability-architect` define input, charge/cancel behavior, hit confirmation, target selection, cooldown, damage, stun, cleanup, and server/client boundaries. Have `combat-director` review telegraphs, counterplay, combo compatibility, and balance.
3. Implement and playtest the mechanic in the existing combat system. Do not make animation/VFX production a prerequisite for validating hit behavior.
4. Have `ability-animator` plan body and target motion against the actual R15 rig, authored animation IDs, markers, locomotion blending, and interruption windows. Preserve approved M1 and movement unless asked.
5. Have `ability-vfx-director` plan and implement a readable timeline: anticipation, travel, hit, climax, aftermath. Use `blender-modeler` for custom geometry and `roblox-vfx` for Studio execution. Follow `catalog/REUSE_WORKFLOW.md` for references and record approved reuse. Plan the cost in `budget/VFX_BUDGET.csv`. Align visuals to server-confirmed events without letting effects decide damage.
6. Ask `audio-designer` and `camera-director` for corresponding feedback, then `art-director` for visual consistency. Keep intensity configurable and respect reduced graphics/mobile limits.
7. Ask `multiplayer-security`, `roblox-qa`, `performance-engineer`, and `mobile-tester` to validate authority, repeated use, respawn, interruptions, multiple targets, cleanup, FPS, and UI/input conflicts. Use `qa/TEST_MATRIX.csv` and `qa/STUDIO_RUNBOOK.md`; measure actual VFX cost using `budget/MEASUREMENT.md`. Resolve their concrete findings.
8. Save locally. Report exact scripts/assets changed, configuration, tests actually run, and remaining issues. Never publish without explicit authorization.

Only perform phases the user requested. For a gameplay-only prototype, stop before animation and VFX work.
