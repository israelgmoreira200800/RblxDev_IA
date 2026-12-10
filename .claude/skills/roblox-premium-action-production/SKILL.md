---
name: roblox-premium-action-production
description: Direct high-fidelity Roblox combat, traversal, abilities, and cinematic effects. Use when an action feels basic, weak, stiff, visually generic, or needs premium animation, VFX, audio, camera, and enemy reaction.
---

# Premium action production

Treat a move as a coordinated scene, not a particle preset. For each move, define a one-line fantasy and its gameplay promise (distance, hit window, cooldown, counterplay). Keep server-owned results separate from client presentation.

## Inspect and storyboard

First search the relevant project and domain in `roblox-visual-memory`; carry forward approved beats and avoid rejected patterns. Do not treat a preference as proof that an effect worked in Studio.

1. Capture the current move in normal combat framing and from a side view. Inspect locomotion, rig, animation markers, hit confirmation, remotes, camera ownership, input conflicts, sound assets, and existing VFX. Identify the precise weak beat.
2. Use outside games such as Grand Piece Online as a quality benchmark for silhouette, anticipation, layering, timing, and feedback. Build original shapes, choreography, palette, and assets consistent with this game's identity. Check asset ownership and permissions before reuse.
3. Write a beat sheet with durations and triggers: anticipation, commitment, travel, contact, climax, recovery. Each beat names body pose, readable world shape, audio layer, camera behavior, target response, and server event. Show a telegraph before a powerful hit. Fill `qa/ACTION_SHOT_TEMPLATE.md` for multi-part abilities.

## Build in passes

4. First make motion convincing without effects: grounded foot placement, acceleration/deceleration, directional lean, pivot, body twist, anticipation, follow-through, recovery, transitions to idle/run/airborne, and interrupt/cancel rules. Use the actual rig and current engine guidance for animation and input. Avoid camera motion that conceals an animation problem.
5. Make impact legible: contact frame, brief hit pause where appropriate, target pose/knockback/stun driven by server results, and clean recovery. Client prediction may improve responsiveness but cannot decide damage or stun.
6. Produce ability-specific geometry: concept silhouettes from multiple views, Blender blockout, authored meshes with sensible pivots/UVs/material intent, import at game scale, and inspect the actual Roblox result. Favor distinctive weapon arcs, ground cuts, ribbons, fractures, portals, debris or summoned forms over stock primitives. Preserve editable source and check asset permissions. Model one hero element and supporting pieces before polishing particle detail.
7. Add visual layers with distinct jobs: primary silhouette (authored mesh/beam/trail), secondary energy path, traveling forms, contact burst, fragments, lighting/highlight, atmospheric residue, and a strong final accent. Multiple emitters and meshes are welcome when each has a visible purpose. Shape timing, color hierarchy, depth and occlusion; avoid persistent opaque clouds and generic neon spheres. Trigger burst emitters on timeline events, clean up every temporary object, and pool only when measurement justifies it.
8. Add sound in layers (movement, charge, contact, low end, tail), then local camera response (framing, shake, FOV/exposure only where supported). Keep intensity adjustable; prevent stacked camera effects and protect player control.
9. Iterate from captured before/after footage at gameplay distance, mobile scale, and a low graphics setting. Review hero frames and motion continuity, not just a still image. The strongest frame must still show target, direction, and danger.

## Animation and model review

- Author distinct startup, action, follow-through, recovery and target reaction poses. Check weight transfer, foot planting, line of action, weapon/hand silhouette, anticipation, and transitions at normal speed and slow motion. Use animation markers for key visual beats and verify they agree with server hit timing.
- For traversal, check takeoff, airborne pose, landing, wall contact, directional variants, momentum continuity and camera follow. Do not replace a tuned controller merely to add a flashy animation.
- For each imported mesh, verify scale, pivot, orientation, normals, UV/material appearance, collision and attachment placement in Studio. Keep `.blend` or equivalent editable source and export provenance in the project folder.
- Schedule a visual review after animation only, after mesh/blockout, and after full VFX. If the move works only with particles enabled, revisit body motion and silhouette.

## Verify

Use `roblox-quality-gate`. Check miss, hit, interruption, repeated casts, overlap, death/respawn, two clients, and resource cleanup. Measure frame spikes and memory before/after under the same conditions. Keep a full-quality presentation and author a reduced-cost variant only where measurements show it is needed; preserve the signature silhouette and impact. Do not use emitter count as a quality target. Report observed footage, timings, model sources, artifacts, and any unverified platform.

After the user reviews footage or the in-game move, record each distinct judgment with `roblox-visual-memory`. Do not self-approve an effect.

Useful current official references: https://create.roblox.com/docs/studio/testing-modes ; https://create.roblox.com/docs/performance-optimization/microprofiler ; https://create.roblox.com/docs/performance-optimization/test-on-hardware . Recheck current engine guidance before writing engine API code.
