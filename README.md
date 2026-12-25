# Blender AI Scene Toolkit

Reusable Python helpers for building polished educational 3D scenes in Blender.

The toolkit focuses on repeatable scene setup: lighting rigs, physically based materials, camera aiming and render configuration. It is designed to be called from Blender's bundled Python environment or a Blender background script.

## Requirements

- Blender 4.x (the Python modules `bpy` and `mathutils` are supplied by Blender)
- No external Python packages are required for the core helpers

## Quick start

Run the example from a terminal with Blender installed:

```bash
blender --background --python examples/create_starter_scene.py
```

The example creates a simple studio-lit educational scene and saves `starter_scene.blend`.

## Modules

- `lighting.py`: three-point lighting rig
- `materials.py`: Principled BSDF material helper
- `camera.py`: camera creation and target tracking
- `scene.py`: render engine, resolution and color management defaults

## Design goals

- Sensible defaults, but explicit parameters for creative control
- Small composable helpers rather than a monolithic scene generator
- Reproducible educational scenes with clear lighting and camera framing

## Roadmap

- [ ] More physically based material presets
- [ ] Procedural environment and backdrop helpers
- [ ] Reusable camera movement utilities
- [ ] Example scenes for science and technology explainers
- [ ] Blender-version compatibility tests

## Project

Created and maintained by **Vighnesh**. Contributions and practical feedback are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
