import bpy


def configure_scene(resolution=(1920, 1080), percentage=100, samples=64, engine="CYCLES"):
    """Apply clean defaults for an educational render."""
    scene = bpy.context.scene
    scene.render.engine = engine
    scene.render.resolution_x = resolution[0]
    scene.render.resolution_y = resolution[1]
    scene.render.resolution_percentage = percentage
    if engine == "CYCLES":
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
    if hasattr(scene, "view_settings"):
        scene.view_settings.view_transform = "AgX"
    return scene
