<!-- CLAUDEBOSS_GENERAL_WORKFLOW_V1 -->
The shared cross-assistant workflow is in `AI_INSTRUCTIONS.md`. Follow it so feedback recorded by any AI remains useful to every other AI.

## General Roblox project routing

This workspace supports any Roblox game. The RELICS instructions below are a project profile, not global rules. At the start of each task, identify the exact Studio instance, its mode, place ID or local file, and the user's intended game. If ambiguous, inspect read-only and ask before editing. Never apply RELICS-specific architecture, visuals, asset paths, or release rules to another game.

Load only the skills and agents relevant to the request. Start new projects with `roblox-project-intake`. For combat, traversal, animation, and cinematic VFX, use `roblox-premium-action-production`; for final verification use `roblox-quality-gate`. Existing specialized skills remain available. Do not spawn several agents to write to one place concurrently; integrate one change at a time.

For animation, VFX, models, camera, sound, movement and ability work, use `roblox-visual-memory`: search the exact project's saved feedback before designing, and record each new user judgment after review. Keep project-specific lessons scoped; only explicit user approval counts as `approved`. This is a local feedback log, not model retraining.

Before substantial edits, record current behavior and make a recoverable local backup. Implement the smallest coherent slice, then verify it in Studio. Distinguish observed results from planned tests. Do not publish a game or upload assets unless the user authorized that operation. If a project has its own `CLAUDE.md` or style guide, read it and follow its specific conventions.

For a premium action scene, coordinate input, body motion, animation, camera, contact timing, audio, VFX, enemy reaction, multiplayer replication, and cleanup. Use a visual reference for composition and rhythm; create original assets and choreography rather than copying another game's effects. Maintain legibility and performance on mobile. Validate both close-up impact and ordinary combat distance.
<!-- /CLAUDEBOSS_GENERAL_WORKFLOW_V1 -->

# RELICS development workspace

This workspace coordinates Roblox Studio and Blender work for RELICS. The current local place is `C:\Users\israe\Documents\RELICS\RELICS_VisualSlice.rbxl`. Always list open Studio instances and confirm the matching local place before changing the DataModel. The Studio MCP plugin already exists; use it for inspection, script editing, playtests, and local saves.

## Working agreement

- Inspect existing architecture, remotes, ownership, animations, and damage rules before implementation.
- Preserve approved combat, movement, camera, and animations unless the user explicitly asks to change them.
- Make a local backup before substantial place edits. Save the local `.rbxl` file after verification. Never publish or save to Roblox unless explicitly requested.
- Keep gameplay authority on the server. Test the requested cases in Studio, inspect Output, and report what was actually tested.
- Use Blender for reusable geometry and Studio effects for particles, beams, trails, timing, camera, sound, and gameplay. Do not assume Blender shaders or rendered animations transfer to Roblox.
- Keep exports under `C:\Users\israe\Documents\RELICS\models` when the working environment permits. Keep `.blend` sources, and import `.fbx` only after previewing scale, orientation, materials, and polycount.
- Delegate focused work to the agents in `.claude/agents/` by their descriptions. For a complete ability, use `ability-architect` to design the server-owned mechanic and integration, `ability-animator` for player/target animation and timing, and `ability-vfx-director` for a layered visual treatment. Consult the combat director and art director for review. Avoid concurrent edits to the same Studio place; gather independent plans first, then integrate sequentially.
- Use the `ability-production` skill for an end-to-end ability request. Begin with the requested phase. A request to set up agents does not authorize editing the game.

## Reference and verification workflow

- Start at `catalog/PLACES.md` and `catalog/STUDIO_INSPECTIONS.md` for source places, then `catalog/VISUAL_LIBRARY.md` and `catalog/local-assets.csv` for existing previews and files. Refresh the read-only manifest with `python scripts/build-catalog.py` after adding source files.
- Before importing a reference, follow `catalog/REUSE_WORKFLOW.md` and record decisions in `catalog/asset-decisions.csv`. Check provenance, asset permissions, scripts, dependencies, rig and budget; never merge a showcase place wholesale.
- For source editing, read `source/SCRIPT_SYNC_PLAN.md` first. Script Sync is deliberately unconfigured until the definitive local folder and a backup are ready.
- Choose scenarios in `qa/TEST_MATRIX.csv`, use `qa/STUDIO_RUNBOOK.md`, and record actual results. Plan VFX with `budget/VFX_BUDGET.csv`; measure on the target devices per `budget/MEASUREMENT.md`.
- Consult `catalog/EXTERNAL_SOURCES.md` before adding a third-party skill, agent, hook, or MCP server. The project-local additions cover reference place audit, asset permissions, network QA, rig compatibility, VFX profiling, Script Sync, Blender UV/rig export, input ownership, test fixtures, source review, and ability readability. Assign the corresponding specialist agent for focused review; keep Studio edits sequential.

## Blender command

PowerShell: `./scripts/run-blender.ps1 ./scripts/blender-smoke.py`. This locates the installed Blender executable, runs headlessly with an error exit code, and writes a test `.blend` and `.fbx` under `output/`.

Use the `blender-roblox-pipeline` skill for real assets. Do not run downloaded Python scripts or install third-party MCP servers without reviewing their source and permissions.
