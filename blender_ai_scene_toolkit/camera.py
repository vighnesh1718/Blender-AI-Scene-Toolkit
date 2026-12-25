import bpy
from mathutils import Vector


def aim_camera(camera, target):
    """Point a camera's local -Z axis toward target."""
    direction = Vector(target) - camera.location
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return camera


def create_camera(name="GW_Camera", location=(7, -9, 6), target=(0, 0, 0), lens=50):
    data = bpy.data.cameras.new(name)
    camera = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(camera)
    camera.location = Vector(location)
    data.lens = lens
    aim_camera(camera, target)
    bpy.context.scene.camera = camera
    return camera
