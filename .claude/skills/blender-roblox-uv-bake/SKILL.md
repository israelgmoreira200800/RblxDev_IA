---
name: blender-roblox-uv-bake
description: Prepare Blender UVs and baked textures for a Roblox MeshPart while preserving editable sources and checking import fidelity.
---

# Blender UV and bake

1. Identify whether a mesh truly needs unique UVs and baking; a simple palette or SurfaceAppearance may be smaller. Record target visual style and mobile budget.
2. Work from a duplicate .blend. Apply transforms deliberately, inspect normals, UV overlaps, seams, texel density, material slots and image color space.
3. Bake only supported maps needed for the Roblox presentation. Export test FBX or glTF with source .blend, textures and manifest; avoid assuming Blender node graphs transfer.
4. Import into an isolated Studio test place, compare orientation, size, texture appearance and seams under game lighting. Verify asset upload permission and check mobile rendering.
5. Save approved source/export paths and measured geometry/texture cost. Keep third-party textures out until license is verified.
