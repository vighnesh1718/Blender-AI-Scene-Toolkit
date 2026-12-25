"""Build a planet-and-moon educational scene in Blender background mode."""

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import bpy

from blender_ai_scene_toolkit.camera import create_camera
from blender_ai_scene_toolkit.environment import create_cyclorama
from blender_ai_scene_toolkit.lighting import add_three_point_lighting
from blender_ai_scene_toolkit.materials import (
    ceramic_material,
    metal_material,
    principled_material,
)
from blender_ai_scene_toolkit.scene import configure_scene


def main():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=96, ring_count=48, radius=1.45, location=(0, 0, 1.55)
    )
    planet = bpy.context.object
    planet.name = "Planet"
    planet.data.materials.append(
        ceramic_material("Planet_Blue", (0.025, 0.16, 0.42, 1.0), roughness=0.3)
    )

    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.05,
        minor_radius=0.045,
        major_segments=96,
        minor_segments=16,
        location=(0, 0, 1.55),
        rotation=(math.radians(68), 0, math.radians(-18)),
    )
    ring = bpy.context.object
    ring.name = "Planet_Ring"
    ring.data.materials.append(
        metal_material("Ring_Metal", (0.62, 0.48, 0.25, 1.0), roughness=0.34)
    )

    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=48, ring_count=24, radius=0.38, location=(2.75, 0.3, 1.1)
    )
    moon = bpy.context.object
    moon.name = "Moon"
    moon.data.materials.append(
        principled_material(
            "Moon_Rock", (0.42, 0.44, 0.48, 1.0),
            roughness=0.92, noise_scale=28, bump_strength=0.22, bump_distance=0.045,
        )
    )

    create_cyclorama(
        width=24,
        floor_depth=14,
        wall_height=9,
        radius=2.0,
        material=principled_material(
            "Backdrop_Dark", (0.018, 0.028, 0.05, 1.0), roughness=0.9
        ),
    )
    add_three_point_lighting(target=(0, 0, 1.5), key_energy=1700, fill_energy=650, rim_energy=1300)
    create_camera(location=(5.8, -11.5, 5.1), target=(0.2, 0, 1.5), lens=58)

    bpy.ops.object.text_add(
        location=(-3.8, -0.2, 4.4),
        rotation=(math.radians(90), 0, math.radians(8)),
    )
    label = bpy.context.object
    label.name = "Scene_Title"
    label.data.body = "PLANETARY SYSTEM"
    label.data.size = 0.38
    label.data.extrude = 0.002
    label.data.materials.append(
        principled_material("Label_White", (0.85, 0.9, 1.0, 1.0), roughness=0.45)
    )

    configure_scene(resolution=(1920, 1080), samples=96)
    bpy.context.scene.render.filepath = "//planet_explainer.png"
    bpy.ops.wm.save_as_mainfile(filepath="planet_explainer.blend")


if __name__ == "__main__":
    main()
