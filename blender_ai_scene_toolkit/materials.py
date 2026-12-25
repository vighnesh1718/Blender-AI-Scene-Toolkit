import bpy


def _set_if_available(node, socket_name, value):
    socket = node.inputs.get(socket_name)
    if socket is not None:
        socket.default_value = value


def principled_material(
    name,
    color=(0.8, 0.8, 0.8, 1.0),
    roughness=0.45,
    metallic=0.0,
    noise_scale=None,
    bump_strength=0.0,
    bump_distance=0.02,
):
    """Create or update a Principled material with optional procedural micro-detail."""
    material = bpy.data.materials.get(name) or bpy.data.materials.new(name=name)
    material.diffuse_color = color
    material.use_nodes = True

    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    if bsdf is None:
        bsdf = nodes.new("ShaderNodeBsdfPrincipled")

    _set_if_available(bsdf, "Base Color", color)
    _set_if_available(bsdf, "Roughness", max(0.0, min(1.0, roughness)))
    _set_if_available(bsdf, "Metallic", max(0.0, min(1.0, metallic)))

    for node_name in ("GW_Procedural_Noise", "GW_Surface_Bump"):
        old_node = nodes.get(node_name)
        if old_node is not None:
            nodes.remove(old_node)

    if noise_scale is not None and bump_strength > 0:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.name = "GW_Procedural_Noise"
        noise.inputs["Scale"].default_value = max(0.001, noise_scale)
        noise.inputs["Detail"].default_value = 3.0

        bump = nodes.new("ShaderNodeBump")
        bump.name = "GW_Surface_Bump"
        bump.inputs["Strength"].default_value = max(0.0, min(1.0, bump_strength))
        bump.inputs["Distance"].default_value = max(0.0, bump_distance)

        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    return material


def ceramic_material(name, color=(0.12, 0.28, 0.5, 1.0), roughness=0.24):
    """Smooth ceramic with very subtle surface variation."""
    return principled_material(
        name, color, roughness=roughness, metallic=0.0,
        noise_scale=85.0, bump_strength=0.08, bump_distance=0.008,
    )


def metal_material(name, color=(0.65, 0.68, 0.72, 1.0), roughness=0.28):
    """Metallic finish with restrained fine-grain detail."""
    return principled_material(
        name, color, roughness=roughness, metallic=0.9,
        noise_scale=120.0, bump_strength=0.06, bump_distance=0.004,
    )


def plastic_material(name, color=(0.08, 0.25, 0.8, 1.0), roughness=0.3):
    """Clean non-metallic plastic."""
    return principled_material(name, color, roughness=roughness, metallic=0.0)


def rubber_material(name, color=(0.035, 0.035, 0.04, 1.0), roughness=0.82):
    """Soft matte rubber with fine-grain relief."""
    return principled_material(
        name, color, roughness=roughness, metallic=0.0,
        noise_scale=55.0, bump_strength=0.18, bump_distance=0.012,
    )


def glass_material(name, color=(0.82, 0.93, 1.0, 1.0), roughness=0.05):
    """Transparent Principled material; scene lighting/refraction must be configured too."""
    material = principled_material(name, color, roughness=roughness, metallic=0.0)
    bsdf = material.node_tree.nodes.get("Principled BSDF")
    _set_if_available(bsdf, "Transmission Weight", 1.0)
    _set_if_available(bsdf, "Transmission", 1.0)
    _set_if_available(bsdf, "IOR", 1.45)
    return material
