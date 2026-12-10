---
name: blender-roblox-pipeline
description: Create, export, and validate custom Blender 3D meshes for Roblox Studio abilities. Use for slash meshes, rings, fragments, projectiles, and other geometry requiring a Blender-to-FBX workflow.
---

# Blender to Roblox

1. Confirm the visual brief, intended size in studs, pivot, forward direction, and whether the mesh is static or rigged. Inspect existing references.
2. Generate a repeatable `bpy` script. Save `.blend` source and export `.fbx` with correct scale and transform. Keep collision separate from cosmetic geometry.
3. Run `./scripts/run-blender.ps1 <script.py>` from the workspace root. Inspect stdout, exit code, file sizes, and Blender-generated mesh triangle counts.
4. Import the FBX via Studio. Verify scale, orientation, normals, materials, and visibility in the actual place. Do not assume Blender node shaders, bloom, or procedural modifiers survive import.
5. Build motion and visual layers in Studio with MeshParts, attachments, particles, Beams, Trails, lights, and controlled tweens. Server hit logic remains in the existing gameplay system.
6. Test in Studio at normal and low quality settings. Clean up emitted parts and connections. Save only the local place and report exported files and actual tests.

For simple effects already achievable with Studio primitives, skip Blender. Do not install an unaudited Blender MCP server merely to avoid using the documented command-line pipeline.
