import bpy


def principled_material(name, color=(0.8, 0.8, 0.8, 1.0), roughness=0.45, metallic=0.0):
    """Create or update a Principled BSDF material."""
    material = bpy.data.materials.get(name) or bpy.data.materials.new(name=name)
    material.diffuse_color = color
    material.use_nodes = True
    bsdf = material.node_tree.nodes.get("Principled BSDF")
    if bsdf is None:
        bsdf = material.node_tree.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = max(0.0, min(1.0, roughness))
    bsdf.inputs["Metallic"].default_value = max(0.0, min(1.0, metallic))
    return material
