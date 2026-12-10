---
name: roblox-quality-gate
description: Verify a Roblox change in Studio before handoff. Use after gameplay, UI, movement, effects, multiplayer, data, or performance edits and before saving a finished local revision.
---

# Quality gate

1. Record the place identity, starting revision or backup, changed files/instances, and expected behavior. Select only relevant scenarios; do not call a solo run a multiplayer test.
2. Run the happy path and one failure or interruption path. Inspect Studio Output on both client and server. For authoritative gameplay, use Server & Clients and compare server state with what each client sees.
3. For UI/input, check keyboard, gamepad if supported, mobile portrait/landscape as relevant, safe areas, and conflicting actions. For visual moves, capture gameplay distance, low quality, repeated use, and two simultaneous users.
4. For persistence or economy, test denied/duplicate requests, disconnect and rejoin behavior in an isolated test environment; avoid touching real player data merely to test a change.
5. Compare baseline and changed state using the same scene and device settings. Inspect frame time, memory, instance count, and temporary object cleanup if the change can affect performance. Simulator layout checks do not prove hardware FPS.
6. Stop play mode, verify saved local state and rollback path. Report a short table: scenario, observed result, evidence, status (pass/fail/not run). List remaining issues truthfully. Never publish unless separately authorized.
