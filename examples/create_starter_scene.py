"""Create a simple studio-lit scene: blender --background --python this_file.py."""

import bpy
from mathutils import Vector
from blender_ai_scene_toolkit.camera import create_camera
from blender_ai_scene_toolkit.lighting import add_three_point_lighting
from blender_ai_scene_toolkit.materials import principled_material
from blender_ai_scene_toolkit.scene import configure_scene


def main():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, location=(0, 0, 1))
    subject = bpy.context.object
    subject.name = "Educational_Subject"
    subject.data.materials.append(principled_material(
        "Ceramic_Blue", (0.035, 0.22, 0.42, 1), roughness=0.28, metallic=0.12
    ))

    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0))
    floor = bpy.context.object
    floor.name = "Studio_Floor"
    floor.data.materials.append(principled_material(
        "Warm_Neutral_Floor", (0.18, 0.18, 0.18, 1), roughness=0.72
    ))

    add_three_point_lighting(target=(0, 0, 1))
    create_camera(location=(5, -7, 4.2), target=(0, 0, 1), lens=55)
    configure_scene(resolution=(1920, 1080), samples=64)
    bpy.context.scene.render.filepath = "//starter_scene.png"
    bpy.ops.wm.save_as_mainfile(filepath="starter_scene.blend")


if __name__ == "__main__":
    main()
