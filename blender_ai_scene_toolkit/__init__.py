"""Reusable scene-building helpers for Blender."""

__version__ = "0.2.0"

from .animation import animate_camera_move, animate_object_rotation
from .camera import aim_camera, create_camera
from .environment import create_cyclorama
from .lighting import add_three_point_lighting
from .materials import (
    ceramic_material,
    glass_material,
    metal_material,
    plastic_material,
    principled_material,
    rubber_material,
)
from .scene import configure_scene

__all__ = [
    "add_three_point_lighting",
    "aim_camera",
    "animate_camera_move",
    "animate_object_rotation",
    "ceramic_material",
    "configure_scene",
    "create_camera",
    "create_cyclorama",
    "glass_material",
    "metal_material",
    "plastic_material",
    "principled_material",
    "rubber_material",
]
