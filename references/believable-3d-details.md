# Believable 3D Details: Build It the Way It Is Made

Use this when a 3D prop or street looks like plastic, copied or floating, and words like "4K" or "realistic" did not help. Tell the model **how the real object is put together** instead.

The idea comes from [game-model-detail](https://github.com/starwakelabs-sketch/game-model-detail) by starwakelabs-sketch, a Chinese collection of 14 modeling prompts. **That repository has no license**, so do not copy its text or install it into a shared package. The user may read or install it for themselves. This page explains the approach in our own words. The advice was not tested on a scene for this page.

## Write the request as a building plan

Weak: "Make a realistic wicker basket, 4K, AAA quality."

Better: "Set up an even number of flat uprights around the base. Weave flat strips in front of one and behind the next, and swap the order in every row. Twist two strips together for the rim and tie the handle to the uprights. Keep size, material, light and camera."

A good request names the **parts**, the **order** they are joined, **what carries the weight**, what must **stay the same** and **which camera** proves the result.

## Find the cause

| What looks wrong | What to build |
|---|---|
| Houses look copied | Give each building a job, then its shape: chimney for a baker, hoist and wide door for a warehouse. Do not just scale at random |
| Windows look painted on | A real opening with inner sides, a frame set into the wall, glass further back, a sill that sticks out |
| Roof looks like paper | Rafter ends, eave board, overlapping rows of tiles, a proper ridge and edge |
| Stone road looks printed | Separate stones on a bed, two ruts where wheels run, a slightly higher middle, drains at the sides. Keep the collision surface smooth |
| Wheels float or sink | Read the ground height under each wheel and tilt the whole cart. Never stretch one wheel |
| Cloth looks like a board | Fix points first, then sagging between them and folds that start at the fixings |
| Rope looks like noodles | Twisted strands, contact with the object and an end that is tied to something |
| Everything looks molded | Edges by how they were made: chipped stone, planed wood, thin bright iron. No single bevel size for all |
| Rain looks like varnish | Three states: dry, damp (darker, a little smoother) and a thin water film only in low places. Drive them with one wetness mask |
| Buildings appear suddenly | Find out first whether the building, its details, the texture or the shadow jumps. Then fix that level of detail |

## Work on one sample

1. Take a picture from the normal player camera. Pick the **one** thing that looks fake first.
2. Find the source: the Blender file, the script or the instance data. Changing only an export is lost next time.
3. Keep the old version. Change one sample.
4. Compare with the same camera, lens, light and exposure.
5. When the user agrees, use it on the other objects of that kind.

With only a screenshot, separate what is visible from what is a guess, and do not invent triangle counts.

## Gray test

Turn off all materials and textures and use one gray. Can you still see the roof's thickness, the depth of the door and the weave? If not, only the texture improved.

[blender-kiln](blender-kiln.md) makes clay sheets, [render-compare](render-compare.md) measures the difference between two pictures. Then move the camera half a step sideways: parts must cover each other differently. A flat picture of a weave does not.

## Where to spend triangles

Build what changes the outline, covers something else or touches the ground. Everything finer goes into the normal map. Close props get the full build, distant ones a baked copy. Finish with [glb-forge](glb-forge.md).

Do not hide a weak model with larger textures, bloom, blur or a color filter.

## Check

- Gray picture before and after, same camera.
- No gaps under wheels, legs and baskets, and nothing passes through something else.
- Seen from the player's height, from the side and against the light.
- Triangles and frame time before and after are written down.
- What was not checked is named.
