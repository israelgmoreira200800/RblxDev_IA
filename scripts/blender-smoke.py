from pathlib import Path
import bpy

root = Path(__file__).resolve().parents[1]
out = root / "output"
out.mkdir(exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.mesh.primitive_cube_add(size=1)
obj = bpy.context.object
obj.name = "PipelineSmokeCube"
obj.dimensions = (2.0, 0.2, 2.0)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out / "pipeline-smoke.blend"))
bpy.ops.export_scene.fbx(filepath=str(out / "pipeline-smoke.fbx"), use_selection=True,
                         object_types={"MESH"}, apply_scale_options="FBX_SCALE_UNITS",
                         add_leaf_bones=False, bake_anim=False)
print(f"PIPELINE_OK triangles={sum(len(p.vertices)-2 for p in obj.data.polygons)}")
