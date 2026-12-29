# From a Prompt to a Game Model on Your Own Computer

A chain of open tools that is often recommended: picture, 3D mesh, bones, fewer triangles, game. It costs nothing per model, but **free to download does not mean allowed in a game you sell**. Read the license table first.

Checked on 2026-12-29 by reading documentation, code and license files. Nothing was installed or generated for this page.

## The chain

| Step | Tool | Needs | License |
|---|---|---|---|
| 1. Picture | [MOSS-Image](https://github.com/OpenMOSS/MOSS-Image) by OpenMOSS | NVIDIA GPU, check its page for memory. Runs in ComfyUI | Apache 2.0, code and weights |
| 2. Mesh and texture | [TripoSR](https://github.com/VAST-AI-Research/TripoSR) by Tripo AI and Stability AI, see [triposr](triposr.md) | NVIDIA GPU with about 6 GB, or slowly on the processor | MIT, code and weights |
| 3. Bones | [SkinTokens](https://github.com/VAST-AI-Research/SkinTokens) by VAST AI Research | NVIDIA GPU with **14 GB** | MIT, code and weights |
| 4. Fewer triangles | [meshoptimizer](https://github.com/zeux/meshoptimizer) by Arseny Kapoulkine | Any computer | MIT |
| 5. Game | [three.js](https://github.com/mrdoob/three.js), or import the GLB in Godot, Unity or Unreal | | MIT for three.js |

## Rule: every step must allow a game that earns money

A tool can be MIT while a part it downloads is not. Before adding another model to this chain, read the license of the **code, the weights and every part** that its setup installs. Leave it out if one of them is limited to research, evaluation or non-commercial use. Common places for such limits are background removers, renderers used for export, and picture encoders.

In this chain, keep the background remover `rembg` on its default model or, better, give TripoSR a picture that is already cut out. Some other models that `rembg` can load have non-commercial terms. This is not legal advice.

## Choose by graphics memory

| Memory | Sensible way |
|---|---|
| 6 to 12 GB | Steps 1 to 2 and 4 for simple props, [unirig](unirig.md) for bones |
| 14 GB and more | The full chain |
| None | Search [asset-sources](asset-sources.md) and [game-assets-mcp](game-assets-mcp.md) first, or build with [blender-kiln](blender-kiln.md) |

TripoSR is quick but rough. Use it for props and blockouts, and rebuild important models by hand or in Blender. Do not promise times from posts, which are often measured on data center GPUs.

## Steps that decide the quality

1. **Picture:** one object, whole, three-quarter view, even light, plain background, already cut out with transparency. Characters in an A pose with arms away from the body.
2. **Mesh:** look at the back and the underside, which the model had to invent. Fix or make again before going on.
3. **Reduce triangles before adding bones,** so weights fit the final mesh. Bake the lost detail into a normal map in Blender.
4. **Bones:** test elbow, shoulder, hip and jaw in extreme poses. For a dragon or spider check that every limb has its own chain.
5. **Export:** one GLB, meters, feet at zero, clear animation names. Measure with [glb-forge](glb-forge.md).

A post about this chain names 162,533 down to 6,763 triangles, about 96 percent less. That is plausible for a small character, but choose your number by screen size: look at the outline at game distance and stop when it changes.

`gltfpack`, from the meshoptimizer project, can also compress a GLB. Some engines cannot read compressed files, so test the import first.

## Check

- A list with tool, version and license for every step is saved with the model.
- No holes, flipped faces or loose pieces.
- Triangles, materials and texture sizes are within the game's limits.
- It moves without tearing, in the game and not only in the viewer.
- The input picture shows no known character or brand.
