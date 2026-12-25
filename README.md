# Blender AI Scene Toolkit

**Reusable Python building blocks for polished educational 3D scenes in Blender.**

Blender AI Scene Toolkit is a small, composable helper library for creators who build scenes with Python, procedural generation, and AI-assisted workflows. It focuses on the parts that make a scene feel intentional and production-ready: believable materials, soft studio lighting, clean camera framing, repeatable environments, and reusable scene setup.

The toolkit is designed for educational explainers, science and technology videos, product-style renders, visual demonstrations, and repeatable scene generation.

- **Maintainer:** Vighnesh
- **License:** MIT
- **Blender:** 4.x recommended
- **Dependencies:** Blender's bundled Python API (`bpy` and `mathutils`); no third-party packages for the core helpers

## Purpose and design philosophy

Procedurally generating objects is only one part of a good 3D video. Scenes often look artificial when they use flat materials, harsh or directionless lighting, empty backgrounds, and cameras that do not communicate scale or depth.

This project provides reusable helpers for a consistent visual foundation. It does not generate a complete film, model every asset automatically, or replace artistic direction. Use it as a toolkit that your own Python scripts, AI agents, and Blender workflows can call.

## What is included

| Module | Purpose |
|---|---|
| `materials.py` | Principled materials plus procedural surface detail and practical presets |
| `lighting.py` | Three-point area-light rig for readable subjects |
| `environment.py` | Procedural curved studio cyclorama / floor and wall |
| `camera.py` | Camera creation and target aiming |
| `animation.py` | Camera movement and object rotation keyframes |
| `scene.py` | Render resolution, Cycles samples, denoising, and AgX defaults |

Examples:
- `examples/create_starter_scene.py` — a simple studio-lit subject.
- `examples/create_planet_explainer.py` — a planet, moon, ring, cyclorama, materials, lighting, and camera.

## Requirements

- Blender 4.x (download from [blender.org](https://www.blender.org/)).
- A GPU is optional. The examples use Cycles; Blender can render on CPU unless you configure a supported GPU device.
- No external Python packages are required for the toolkit itself.

The modules import `bpy` and `mathutils`, so they must run inside Blender's Python environment. They are not intended to be imported into an ordinary system Python interpreter.

## Quick start

### 1. Clone the repository

~~~bash
git clone https://github.com/vighnesh1718/Blender-AI-Scene-Toolkit.git
cd Blender-AI-Scene-Toolkit
~~~

### 2. Create the starter scene

From the repository root:

~~~bash
blender --background --python examples/create_starter_scene.py
~~~

The script saves `starter_scene.blend` and configures a render output path of `//starter_scene.png` relative to the saved Blender file.

Create the richer educational example:

~~~bash
blender --background --python examples/create_planet_explainer.py
~~~

This saves `planet_explainer.blend` with a simple planet-and-moon composition.

To render an image from a saved project:

~~~bash
blender --background starter_scene.blend --render still
~~~

You can also open the generated `.blend` file in Blender's UI and continue editing it.

## Use the helpers in your own script

Run your script with Blender. If your script lives outside this repository, add the repository directory to Python's module path or install/copy the package into Blender's scripts path.

~~~python
from blender_ai_scene_toolkit.camera import create_camera
from blender_ai_scene_toolkit.environment import create_cyclorama
from blender_ai_scene_toolkit.lighting import add_three_point_lighting
from blender_ai_scene_toolkit.materials import ceramic_material
from blender_ai_scene_toolkit.scene import configure_scene

# Create your subject with bpy, then build the visual setup around it.
subject_target = (0, 0, 1.2)

create_cyclorama(
    width=18,
    floor_depth=10,
    wall_height=7,
    radius=1.5,
)
add_three_point_lighting(target=subject_target)
create_camera(
    location=(5, -8, 4.5),
    target=subject_target,
    lens=55,
)
configure_scene(resolution=(1920, 1080), samples=64)

# Assign a material to a mesh created in your scene.
subject_material = ceramic_material(
    "Blue_Ceramic",
    color=(0.04, 0.22, 0.48, 1.0),
)
~~~

## API overview

### Materials

`principled_material(name, color, roughness, metallic, noise_scale=None, bump_strength=0.0, bump_distance=0.02)` creates or updates a Principled BSDF material. When a noise scale and non-zero bump strength are supplied, a Noise Texture drives a Bump node to add subtle surface relief.

Convenience presets:
- `ceramic_material` — smooth, lightly detailed ceramic.
- `metal_material` — metallic surface with restrained roughness variation.
- `plastic_material` — clean non-metallic surface.
- `rubber_material` — rough, fine-grained surface.
- `glass_material` — transparent Principled material; lighting and render setup still matter for convincing glass.

Use procedural bump sparingly. Large bump strengths can make objects look noisy or low quality.

### Lighting

`add_three_point_lighting(target, key_energy, fill_energy, rim_energy)` creates key, fill, and rim area lights aimed at a target point. Energies are starting points, not universal values; adjust them for scene scale and exposure.

### Environment

`create_cyclorama(width, floor_depth, wall_height, radius, segments, material, name)` creates a curved studio floor-to-wall mesh and assigns a neutral material by default. It gives the camera a continuous backdrop without a sharp floor/wall corner.

### Camera

`create_camera(location, target, lens)` creates and aims a camera. `aim_camera(camera, target)` can be used on an existing camera.

### Animation

`animate_camera_move(camera, start_location, end_location, start_frame, end_frame, target=None)` keys camera position and, optionally, its aim target.

`animate_object_rotation(obj, axis, start_degrees, end_degrees, start_frame, end_frame)` creates a simple rotation animation around X, Y, or Z.

### Scene settings

`configure_scene(resolution, percentage, samples, engine)` configures render engine, resolution, Cycles samples, denoising, and AgX view transform when available.

## Workflow recommendations for realistic educational visuals

1. **Start with composition.** Decide what the viewer must understand in the shot. Build only the geometry needed to explain that idea.
2. **Use real-world scale.** Keep object dimensions and light distances consistent; light energy depends heavily on scale.
3. **Separate key, fill, and rim.** The key establishes form, fill controls contrast, and rim light helps separate the subject from the background.
4. **Avoid perfectly uniform materials.** Use roughness variation and subtle procedural bump where the surface requires it. Do not add noise to every object.
5. **Give the scene a ground and background.** A cyclorama or environment prevents objects from floating in an empty world.
6. **Use camera focal length intentionally.** Longer lenses generally produce a flatter perspective; wider lenses exaggerate depth and can distort close subjects.
7. **Render test frames early.** Tune exposure, samples, denoising, material roughness, and lighting before building a long animation.
8. **Keep labels readable.** Text and callouts should support the explanation without obscuring the subject.

## GPU rendering

The toolkit does not silently enable a particular GPU backend because availability depends on Blender build, operating system, and hardware. Configure Cycles device preferences in Blender, select the appropriate supported backend (such as CUDA, OptiX, HIP, or Metal where available), and verify the device is enabled before rendering. CPU rendering remains a valid fallback.

## Compatibility and testing

The GitHub Actions workflow compiles the Python sources to catch syntax errors without requiring Blender. This is **not** a substitute for executing the examples inside a real Blender build. The Blender API is version-sensitive, so run the examples on the Blender version used in your production workflow.

## Project structure

~~~text
blender_ai_scene_toolkit/
  __init__.py
  animation.py
  camera.py
  environment.py
  lighting.py
  materials.py
  scene.py
examples/
  create_starter_scene.py
  create_planet_explainer.py
.github/workflows/
  python-checks.yml
~~~

## Contributing

Improvements, new presets, reusable educational assets, example scenes, and compatibility reports are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

- [x] Three-point studio lighting
- [x] Principled material helper and procedural presets
- [x] Curved procedural studio environment
- [x] Camera and object animation helpers
- [x] Starter and science-explainer sample scenes
- [ ] More reusable science/technology scene templates
- [ ] Blender runtime tests across supported releases
- [ ] Procedural texture libraries and asset helpers

## Maintainer

Created and maintained by **Vighnesh**. This is an independent open-source project.

[Repository](https://github.com/vighnesh1718/Blender-AI-Scene-Toolkit) · [Issues](https://github.com/vighnesh1718/Blender-AI-Scene-Toolkit/issues) · [Contributing](CONTRIBUTING.md)
