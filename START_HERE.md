# ClaudeBoss — Roblox development workspace

This restored workspace supports any Roblox game and any AI assistant with file access. Read `AI_INSTRUCTIONS.md` for the provider-independent workflow; `AGENTS.md`, `GEMINI.md`, and `CLAUDE.md` point to it. For Claude Desktop, open this folder as a local Code project or run `./start-claude.ps1`. Start with the `project-lead` agent to identify the exact open Studio place and inspect its architecture. For ambitious movement or combat, use `action-director` and `roblox-premium-action-production` to coordinate original animation, authored meshes, layered VFX, audio, camera and target reaction. Consult `roblox-visual-memory` before a new visual iteration and record feedback afterward. Verify the result with `roblox-quality-gate`.

The shared memory is in `memory/lessons.jsonl`. Run `python scripts/visual-memory.py search --project RELICS --domain vfx` to see the saved feedback. This is a curated project notebook, not automatic training of any model. Assistants without filesystem access need the relevant lessons pasted into their conversation.

The RELICS notes below are one project profile. They apply when working on RELICS; select the correct game before changing any Studio place.

## RELICS project notes

Open PowerShell in this folder and run `./start-claude.ps1`, or select this folder as a **local Code project** in Claude Desktop. Claude will load `CLAUDE.md` and the project-local skills and agents.

Ask: `Use blender-modeler to create a small slash mesh, run the Blender script, and import it into the open RELICS_VisualSlice place. Keep the gameplay unchanged and do not publish.`

For a complete ability, ask: `Use ability-production for the next RELICS ability. Have ability-architect integrate the combat mechanic, ability-animator handle the player and target motion, and ability-vfx-director build the final layered VFX. Test each phase in Studio and do not publish.`

The existing Roblox Studio plugin is managed in your Claude installation. If it does not connect in a new local session, open the place in Studio and check `/mcp` in Claude. The setup here does not replace or overwrite that plugin.

The test asset command is `./scripts/run-blender.ps1 ./scripts/blender-smoke.py`. Successful output should say `PIPELINE_OK` and create `output/pipeline-smoke.blend` and `output/pipeline-smoke.fbx`.

Reference places, local file hashes, preview images and source inspection notes are under `catalog/`. Use `python scripts/build-catalog.py` to refresh file inventories. The reuse checklist is `catalog/REUSE_WORKFLOW.md`; Studio test cases are in `qa/`; VFX measurement templates are in `budget/`. `source/SCRIPT_SYNC_PLAN.md` describes the safe first branch, but Script Sync has not been activated.

For additional community projects and official marketplaces, see `catalog/EXTERNAL_SOURCES.md`. They are research leads, not installed dependencies. Review each source and its requirements before installing; no third-party installer, hook or MCP server was run for this expansion.

To copy this workspace into the requested OneDrive folder, run `./install-to-claudeboss.ps1` from this folder in your own PowerShell session. The installer refuses to overwrite a nonempty destination.
