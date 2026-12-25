import math

from mathutils import Vector

from blender_ai_scene_toolkit.camera import aim_camera


def animate_camera_move(
    camera,
    start_location,
    end_location,
    start_frame=1,
    end_frame=60,
    target=None,
):
    """Keyframe a camera move and optionally keep it aimed at a fixed target."""
    if end_frame <= start_frame:
        raise ValueError("end_frame must be greater than start_frame")

    camera.location = Vector(start_location)
    if target is not None:
        aim_camera(camera, target)
    camera.keyframe_insert(data_path="location", frame=start_frame)
    if target is not None:
        camera.keyframe_insert(data_path="rotation_euler", frame=start_frame)

    camera.location = Vector(end_location)
    if target is not None:
        aim_camera(camera, target)
    camera.keyframe_insert(data_path="location", frame=end_frame)
    if target is not None:
        camera.keyframe_insert(data_path="rotation_euler", frame=end_frame)
    return camera


def animate_object_rotation(
    obj,
    axis="Z",
    start_degrees=0.0,
    end_degrees=360.0,
    start_frame=1,
    end_frame=120,
):
    """Keyframe a full or partial Euler rotation around X, Y, or Z."""
    if end_frame <= start_frame:
        raise ValueError("end_frame must be greater than start_frame")
    axis_index = {"X": 0, "Y": 1, "Z": 2}.get(axis.upper())
    if axis_index is None:
        raise ValueError("axis must be X, Y, or Z")

    rotation = list(obj.rotation_euler)
    rotation[axis_index] = math.radians(start_degrees)
    obj.rotation_euler = rotation
    obj.keyframe_insert(data_path="rotation_euler", frame=start_frame)

    rotation[axis_index] = math.radians(end_degrees)
    obj.rotation_euler = rotation
    obj.keyframe_insert(data_path="rotation_euler", frame=end_frame)
    return obj
