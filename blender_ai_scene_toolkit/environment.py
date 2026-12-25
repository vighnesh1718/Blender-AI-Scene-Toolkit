import math

import bpy

from blender_ai_scene_toolkit.materials import principled_material


def create_cyclorama(
    width=20.0,
    floor_depth=12.0,
    wall_height=8.0,
    radius=1.5,
    segments=24,
    material=None,
    name="GW_Cyclorama",
):
    """Create a continuous curved floor-to-wall studio backdrop.

    The floor extends toward negative Y, while the curved wall rises behind
    the subject on positive Y. The object is centered on the world origin.
    """
    width = max(0.1, float(width))
    floor_depth = max(0.1, float(floor_depth))
    wall_height = max(0.2, float(wall_height))
    radius = max(0.1, min(float(radius), wall_height * 0.8))
    segments = max(4, int(segments))

    profile = [(-floor_depth, 0.0), (0.0, 0.0)]
    for index in range(1, segments + 1):
        angle = (math.pi / 2.0) * index / segments
        profile.append((
            radius * math.sin(angle),
            radius * (1.0 - math.cos(angle)),
        ))

    wall_segments = max(2, segments // 3)
    for index in range(1, wall_segments + 1):
        z = radius + (wall_height - radius) * index / wall_segments
        profile.append((radius, z))

    vertices = []
    for y, z in profile:
        vertices.append((-width / 2.0, y, z))
        vertices.append((width / 2.0, y, z))

    faces = []
    for index in range(len(profile) - 1):
        left = index * 2
        faces.append((left, left + 1, left + 3, left + 2))

    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)

    for polygon in mesh.polygons:
        polygon.use_smooth = True

    if material is None:
        material = principled_material(
            f"{name}_Mat",
            color=(0.16, 0.18, 0.22, 1.0),
            roughness=0.82,
        )
    obj.data.materials.append(material)
    return obj
