# Anime Look in 3D: Toon Shading and MMD Files

Use this when a 3D character should look hand drawn, or when the user brings MikuMikuDance (MMD) models.

Checked by reading documentation and license pages. Nothing was installed or rendered for this page.

## Toon shading in Unity

| | Unity-Chan Toon Shader 2 | [Unity Toon Shader](https://github.com/Unity-Technologies/com.unity.toonshader) |
|---|---|---|
| State | Not maintained. Its own page names the package on the right as the successor | Maintained by Unity |
| Pipelines | See its page, made for older Unity versions | Built-in, URP and HDRP, with some differences |
| License | Unity-Chan License 2.0 | Unity Companion License, only for projects made with Unity |

**Use Unity Toon Shader for new work.** Keep the old one only in a project that already uses it. We could not open the full text of the Unity-Chan License 2.0, so the user must read it before shipping. The Unity-Chan character is a separate matter with its own rules.

Do not move either shader's code to Godot or another engine. Build the look there with your own shader.

## What makes it look drawn

These rules work in every engine:

- **Three colors per material:** base, first shadow and second shadow. Pick shadow colors by hand, usually shifted in hue, not just darker.
- **A hard edge** between light and shadow, with a small adjustable softness.
- **Control shadows on the face.** Free lighting makes ugly noses and cheeks. Use a painted shadow map or edited normals.
- **Outlines** that get thinner with distance and at fine parts such as eyes and fingers.
- **One main light** decides the shadow. Other lights add only rim or tint.
- **Fewer frames.** Animating on every second or third frame often looks more drawn than smooth motion. Keep input and camera smooth.

For comparing a render with a drawing see [render-compare](render-compare.md).

## MMD models and dances in Blender

[MMD Tools](https://github.com/MMD-Blender/blender_mmd_tools) is a Blender add-on that imports and exports `.pmx` models, `.vmd` motions and `.vpd` poses. Version 4 is for Blender 4.2 to 5.2 and can be installed from Blender's own extension page.

1. Read the text file that came with the model **before** importing.
2. Import the model, then the motion. Apply physics as baked movement for game use.
3. Rename bones for the engine, reduce materials, check the triangle count with [glb-forge](glb-forge.md), then export.

### Licenses: the add-on is free, the models usually are not

- The add-on is GPL 3. That covers its code, not the files you make with it.
- **Each MMD model, motion and song has its own terms.** Many forbid commercial games, changes or passing the file on, and some show characters that belong to a company.
- No clear written permission means **do not ship it**. Use it to study movement, and make your own character for the game, for example with [pro-3d-animator](pro-3d-animator.md) and [unirig](unirig.md).

## Check

- The face looks right from the front, the side and three quarters, in light and in shadow.
- Outlines do not flicker at the normal game distance.
- For every model, motion and song there is a saved license text that allows this game.
