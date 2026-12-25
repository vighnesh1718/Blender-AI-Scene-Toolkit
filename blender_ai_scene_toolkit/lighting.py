import bpy
from mathutils import Vector


def _area_light(name, location, energy, color, size, target):
    data = bpy.data.lights.new(name=name, type="AREA")
    data.energy = energy
    data.color = color
    data.shape = "DISK"
    data.size = size
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = Vector(location)
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    return obj


def add_three_point_lighting(target=(0, 0, 0), key_energy=1200, fill_energy=450, rim_energy=900):
    """Create key, fill and rim area lights around a subject."""
    target = Vector(target)
    key = _area_light("GW_Key", target + Vector((4, -4, 5)), key_energy, (1.0, 0.86, 0.72), 4.0, target)
    fill = _area_light("GW_Fill", target + Vector((-4, -2, 2.5)), fill_energy, (0.72, 0.82, 1.0), 5.0, target)
    rim = _area_light("GW_Rim", target + Vector((1, 4, 4)), rim_energy, (1.0, 1.0, 1.0), 3.0, target)
    return key, fill, rim
