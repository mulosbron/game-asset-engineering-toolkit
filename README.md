# Game Asset Engineering Toolkit

A skill for AI coding agents that makes game assets and helps build games. It has two production pipelines in one repository:

- **Pixel art and sprites:** generate, convert, clean up, animate, light and add effects to 2D art, then set up the engine so every pixel stays crisp.
- **3D assets:** find, build, rig, harmonize and optimize real-size models for Godot, Three.js and other engines.

Design references, engine and library references, offline asset catalogs and links to three large skill collections support both pipelines. Start at [SKILL.md](SKILL.md).

## Working modes

- **New game:** the director agent picks a genre specialist and a pipeline, starting from player fantasy and a small playable loop.
- **Improve a game:** playtest, review and QA references find what is off before anything is regenerated.
- **One asset:** go straight to the pixel or 3D pipeline agent.

## Related toolkits

- [game-experience-engineering-toolkit](https://github.com/mulosbron/game-experience-engineering-toolkit): game feel, hit feedback, jump feel, camera, i-frames, health bars, flocking and atmosphere.
- [procedural-world-engineering-toolkit](https://github.com/mulosbron/procedural-world-engineering-toolkit): maps, Wang tiles, levels, water shorelines, field of view and level pipelines.

## Local libraries and assets

Large third-party code and data stay on disk and out of git, so they are downloaded once:

| Folder | Contents | Where the links are |
|---|---|---|
| `libraries/` | 44 cloned upstream projects and three skill collections (`blender-skills`, `awesome-gamedev`, `claude-code-game-studios`) | [tools/third-party-notices.md](tools/third-party-notices.md) |
| `assets/` | 3D model packs, pixel art datasets, LPC parts | [references/asset-sources.md](references/asset-sources.md) |
| `.polyspoon/` | Local Polyspoon model projects | [references/polyspoon.md](references/polyspoon.md) |
| `projects/` | Your own local game projects | Never pushed |
| `node_modules/` | Node packages from `package.json` | `npm install` |

Scripts write their results to `out/` under the folder you run them from.

## Requirements

Python 3.10 or newer. Most scripts use only the standard library plus Pillow and NumPy. Some stages need extra software: Blender for `blender_kiln.py` and the harmonizer Blender stages, Node.js for `glb_forge.py` and the 67js modules, PyTorch for image-to-3D and AI retexture stages. Each reference names what it needs.

## Checks

```bash
python scripts/validate_toolkit.py --root .
python scripts/test_toolkit.py
```

## Repository structure

```text
game-asset-engineering-toolkit/
├── README.md
├── SKILL.md
├── agents/
│   ├── asset-harmonizer-specialist.md
│   ├── asset-pipeline-3d.md
│   ├── asset-scout.md
│   ├── fake-3d-hd2d-specialist.md
│   ├── game-director.md
│   ├── game-feel-qa.md
│   ├── isometric-specialist.md
│   ├── level-qa-playtest-specialist.md
│   ├── model-and-material-forge.md
│   ├── pixel-2d-pipeline.md
│   ├── pixel-character-creature-forge.md
│   ├── pixel-cleanup-normals-pipeline.md
│   ├── platformer-specialist.md
│   ├── topdown-rpg-roguelike-specialist.md
│   ├── vfx-shaders-juice-specialist.md
│   ├── web-multiplayer-specialist.md
│   └── world-physics-engine-specialist.md
├── references/
│   ├── asset-harmonizer-agent.md
│   ├── asset-harmonizer-pipeline-reference.md
│   ├── asset-harmonizer-readme.md
│   ├── asset-harmonizer-setup.md
│   ├── asset-harmonizer.md
│   ├── asset-sources.md
│   ├── backgroundremover.md
│   ├── blender-kiln.md
│   ├── build-67js-scene-mesh-modeling.md
│   ├── build-67js-scene-scene-contract.md
│   ├── build-67js-scene.md
│   ├── claude-pxl.md
│   ├── codeart2d-fx-language.md
│   ├── codeart2d-fx-runtime-contract.md
│   ├── codeart2d-layouts-and-parallax.md
│   ├── codeart2d-pixelspec.md
│   ├── codeart2d-rasterizers.md
│   ├── codeart2d-rig-animation.md
│   ├── codeart2d-style-envelope.md
│   ├── codeart2d-svg-profile.md
│   ├── codeart2d-tiles-and-maps.md
│   ├── codeart2d.md
│   ├── colyseus-agents.md
│   ├── colyseus-porting.md
│   ├── colyseus-prediction.md
│   ├── colyseus.md
│   ├── crafting-systems.md
│   ├── creature-gen.md
│   ├── crt-shader.md
│   ├── dialogic.md
│   ├── effekseer.md
│   ├── fantasy-first-design.md
│   ├── flat2iso.md
│   ├── forgeax-engine.md
│   ├── freemocap.md
│   ├── game-ai-adversarial-search-adversarial-search-solver.md
│   ├── game-ai-adversarial-search-alpha-beta-optimizer.md
│   ├── game-ai-adversarial-search-evaluation-function-designer.md
│   ├── game-ai-adversarial-search-game-formalizer.md
│   ├── game-ai-adversarial-search.md
│   ├── game-autoresearch-simulators-and-contracts.md
│   ├── game-autoresearch.md
│   ├── game-engineering.md
│   ├── game-uv-mapped-sprites-algorithm-and-tuning.md
│   ├── game-uv-mapped-sprites-engine-integration-and-pitfalls.md
│   ├── game-uv-mapped-sprites.md
│   ├── gamedev-vfx-rig-mcp.md
│   ├── generate2dmap-background-scenes.md
│   ├── generate2dmap-engine-maps.md
│   ├── generate2dmap-hd2d-plates.md
│   ├── generate2dmap-hd2d-presentation.md
│   ├── generate2dmap-layered-map-contract.md
│   ├── generate2dmap-map-presets.md
│   ├── generate2dmap-map-strategies.md
│   ├── generate2dmap-parallax-backgrounds.md
│   ├── generate2dmap-prop-pack-contract.md
│   ├── generate2dmap-scene-preview.md
│   ├── generate2dmap-side-scroll-scenes.md
│   ├── generate2dmap.md
│   ├── generate2dmedia-agent-profiles.md
│   ├── generate2dmedia-api-usage.md
│   ├── generate2dmedia-cli-routes.md
│   ├── generate2dmedia-provider-survey.md
│   ├── generate2dmedia-route-media.md
│   ├── generate2dmedia-video-agent.md
│   ├── generate2dmedia.md
│   ├── generate2dsprite-action-recipes.md
│   ├── generate2dsprite-animation-planning.md
│   ├── generate2dsprite-character-animation.md
│   ├── generate2dsprite-engine-export.md
│   ├── generate2dsprite-frames-and-clips.md
│   ├── generate2dsprite-hibit.md
│   ├── generate2dsprite-master-still.md
│   ├── generate2dsprite-modes.md
│   ├── generate2dsprite-palette-and-pixels.md
│   ├── generate2dsprite-pixel-looks.md
│   ├── generate2dsprite-processing.md
│   ├── generate2dsprite-prompt-rules.md
│   ├── generate2dsprite-runtime-integration.md
│   ├── generate2dsprite-video-handoff.md
│   ├── generate2dsprite.md
│   ├── glb-forge.md
│   ├── godot-fake-3d-character.md
│   ├── godot-jolt.md
│   ├── godot-mcp.md
│   ├── godot-migration-3-to-4.md
│   ├── godot-pixel-pipeline-checklist.md
│   ├── godot-pixel-pipeline-decision-matrix.md
│   ├── godot-pixel-pipeline-external-exports.md
│   ├── godot-pixel-pipeline-godot-pixel-2d-topdown.md
│   ├── godot-pixel-pipeline-godot-pixel-3d-fps.md
│   ├── godot-pixel-pipeline-godot-pixel-asset-exports.md
│   ├── godot-pixel-pipeline-godot-pixel-setup.md
│   ├── godot-pixel-pipeline-godot-pixel-shaders.md
│   ├── godot-pixel-pipeline-import-defaults.md
│   ├── godot-pixel-pipeline-troubleshooting.md
│   ├── godot-pixel-pipeline.md
│   ├── godot-pixel-texture-guide-full.md
│   ├── godot-pixel-texture-guide.md
│   ├── godot-playbook.md
│   ├── godot.md
│   ├── image-to-pixel.md
│   ├── ink-studio.md
│   ├── interactive-tall-grass-physics-and-wading-spec.md
│   ├── interactive-tall-grass-pitfalls-and-qa.md
│   ├── interactive-tall-grass-tall-grass-art-prep.md
│   ├── interactive-tall-grass-tall-grass-engine-adapter.md
│   ├── interactive-tall-grass.md
│   ├── iterative-balance-tuning-genre-playbooks.md
│   ├── iterative-balance-tuning-sample-size-math.md
│   ├── iterative-balance-tuning.md
│   ├── jolt-physics.md
│   ├── limboai.md
│   ├── loot-window.md
│   ├── lpc-character-generator.md
│   ├── material-maker.md
│   ├── mcp-for-blender-animation.md
│   ├── mcp-for-blender-bpy.md
│   ├── mcp-for-blender-level-design.md
│   ├── mcp-for-blender-materials.md
│   ├── mcp-for-blender-retopology.md
│   ├── mcp-for-blender-rigging.md
│   ├── mcp-for-blender-scene.md
│   ├── mcp-for-blender.md
│   ├── mesh-splatting.md
│   ├── minigame-qa.md
│   ├── minigame-workflow.md
│   ├── new-game-developer.md
│   ├── ohmygame-studio.md
│   ├── opengame-studio.md
│   ├── opengame.md
│   ├── ozz-animation.md
│   ├── phantom-camera.md
│   ├── pixel-art-atlas.md
│   ├── pixel-art-day-night-lut-engine-integration-notes.md
│   ├── pixel-art-day-night-lut-oklab-color-math.md
│   ├── pixel-art-day-night-lut-pitfalls-and-verification.md
│   ├── pixel-art-day-night-lut-pixel-art-lut-palette-designer.md
│   ├── pixel-art-day-night-lut.md
│   ├── pixel-art-pond-water-engine-integration-guide.md
│   ├── pixel-art-pond-water-palette-and-constants.md
│   ├── pixel-art-pond-water-pixel-water-qa-auditor.md
│   ├── pixel-art-pond-water-pond-mask-and-depth-baker.md
│   ├── pixel-art-pond-water-verification-checklist.md
│   ├── pixel-art-pond-water.md
│   ├── pixel-art-screen-transitions-godot-integration.md
│   ├── pixel-art-screen-transitions-pitfalls-and-qa-checklist.md
│   ├── pixel-art-screen-transitions-timing-and-math-spec.md
│   ├── pixel-art-screen-transitions-unity-and-engines-porting.md
│   ├── pixel-art-screen-transitions.md
│   ├── pixel-art-snow-and-ice-math-and-palettes.md
│   ├── pixel-art-snow-and-ice-pixel-ice-pond-freezer.md
│   ├── pixel-art-snow-and-ice-pixel-snow-ground-baker.md
│   ├── pixel-art-snow-and-ice-pixel-snow-prop-caps.md
│   ├── pixel-art-snow-and-ice-pixel-snowfall-particles.md
│   ├── pixel-art-snow-and-ice-timing-and-pitfalls.md
│   ├── pixel-art-snow-and-ice-verification-checklist.md
│   ├── pixel-art-snow-and-ice.md
│   ├── pixel-art-wind-trees.md
│   ├── pixel-asset-manager.md
│   ├── pixel-composer.md
│   ├── pixel-perfect-eight-rules-and-pitfalls.md
│   ├── pixel-perfect-engine-settings-guide.md
│   ├── pixel-perfect-godot-setup.md
│   ├── pixel-perfect-pixel-art-asset-audit.md
│   ├── pixel-perfect-rendering.md
│   ├── pixel-perfect-scene-audit.md
│   ├── pixel-perfect-setup.md
│   ├── pixel-perfect-unity-setup.md
│   ├── pixel-perfect.md
│   ├── pixel-postfx.md
│   ├── pixel-potion-liquid-slosh-algorithm.md
│   ├── pixel-potion-liquid-slosh-testing.md
│   ├── pixel-potion-liquid-slosh.md
│   ├── pixel-snapper.md
│   ├── pixelfx.md
│   ├── pixelorama.md
│   ├── playtest-session-protocol.md
│   ├── playtest.md
│   ├── polyspoon.md
│   ├── pro-3d-animator.md
│   ├── recastnavigation.md
│   ├── reference-to-game-asset-production.md
│   ├── reference-to-game-case-lessons.md
│   ├── reference-to-game-cli.md
│   ├── reference-to-game-fal.md
│   ├── reference-to-game-gameplay-design.md
│   ├── reference-to-game-input-routing.md
│   ├── reference-to-game-reference-to-sheet.md
│   ├── reference-to-game-style-direction.md
│   ├── reference-to-game-threejs.md
│   ├── reference-to-game-validation.md
│   ├── reference-to-game.md
│   ├── render-67js-media-rendering.md
│   ├── render-67js-media.md
│   ├── rigby2d.md
│   ├── sakurai-design-review.md
│   ├── sand3d-to-roblox.md
│   ├── see-through-acceptance.md
│   ├── see-through-agent-prompt.md
│   ├── see-through-algorithm.md
│   ├── see-through-auditor.md
│   ├── see-through-engine-porting-guide.md
│   ├── see-through-engines.md
│   ├── see-through-guide.md
│   ├── see-through-modes-and-tuning.md
│   ├── see-through-pitfalls-and-checklist.md
│   ├── see-through-pitfalls.md
│   ├── see-through-project-fit.md
│   ├── see-through-qa.md
│   ├── see-through.md
│   ├── sprite-gen.md
│   ├── sprite-scene-extractor-cleanup-heuristics.md
│   ├── sprite-scene-extractor-prompt-patterns.md
│   ├── sprite-scene-extractor-sprite-cleanup-inspector.md
│   ├── sprite-scene-extractor-sprite-prompt-architect.md
│   ├── sprite-scene-extractor.md
│   ├── sprite-stacking.md
│   ├── spritefusion-pixel-snapper.md
│   ├── spritefusion-sprite-normals.md
│   ├── sustainable-indie-dev-gameplay-ux.md
│   ├── sustainable-indie-dev-marketing-strategy.md
│   ├── sustainable-indie-dev-planning-mindset.md
│   ├── sustainable-indie-dev-psychology-motivation.md
│   ├── sustainable-indie-dev-technical-process.md
│   ├── sustainable-indie-dev.md
│   ├── tdsm.md
│   ├── the-forge.md
│   ├── three-quarks.md
│   ├── trail-texture-2d-parameters-and-math.md
│   ├── trail-texture-2d.md
│   ├── triposr.md
│   ├── unirig.md
│   ├── vfx-forge.md
│   ├── video2dsprite-animation-review.md
│   ├── video2dsprite-finishing.md
│   ├── video2dsprite-matte.md
│   ├── video2dsprite-motion-prompts.md
│   ├── video2dsprite-pipeline.md
│   ├── video2dsprite-prompt-rules.md
│   ├── video2dsprite-sprite-set.md
│   ├── video2dsprite.md
│   ├── voxl.md
│   ├── web-2d-games-playbook.md
│   ├── web-2d-games.md
│   ├── xprite-pixelate-api-and-benchmarks.md
│   ├── xprite-pixelate.md
│   └── yuka.md
├── scripts/
│   ├── abo_manager.py
│   ├── analyze_balance.py
│   ├── asset_harmonizer.py
│   ├── asset_manager_normal_map_gen.py
│   ├── asset_manager_scripts_asset_search.py
│   ├── asset_manager_sprite_slicer.py
│   ├── asset_manager_unpack_libraries.py
│   ├── asset_search.py
│   ├── audit_pond_frames.py
│   ├── bake_pond_maps.py
│   ├── balance_parallel_sim.py
│   ├── blender_kiln.py
│   ├── codeart_ambient_bake.py
│   ├── codeart_autotile_build.py
│   ├── codeart_core.py
│   ├── codeart_fx_build.py
│   ├── codeart_layout_build.py
│   ├── codeart_parallax_build.py
│   ├── codeart_pixel_qa.py
│   ├── codeart_render_pixelspec.py
│   ├── codeart_rig_animate.py
│   ├── codeart_svg_render.py
│   ├── creature_gen.py
│   ├── crt_shader.py
│   ├── daynight_audit_art.py
│   ├── daynight_build_index.py
│   ├── daynight_build_lut.py
│   ├── daynight_lut_core.py
│   ├── daynight_preview_cycle.py
│   ├── daynight_verify_lut.py
│   ├── effekseer_tool.py
│   ├── extractor_diff_analyzer.py
│   ├── extractor_prompt_builder.py
│   ├── extractor_scene_compositor.py
│   ├── extractor_sheet_processor.py
│   ├── extractor_sprite_cleaner.py
│   ├── extractor_spritecook_cli.py
│   ├── fantasy_brief.py
│   ├── flat2iso.py
│   ├── forge_av.py
│   ├── forge_core.py
│   ├── forge_hibit.py
│   ├── forge_index.py
│   ├── forge_matte.py
│   ├── forge_nav.py
│   ├── forge_palette.py
│   ├── forge_pixelgrid.py
│   ├── forge_schema.py
│   ├── freemocap_tool.py
│   ├── game_autoresearch_tool.py
│   ├── gameai_01_play_halving_game.py
│   ├── gameai_02_buckets_policy_matrix.py
│   ├── gameai_03_expectiminimax_coin_buckets.py
│   ├── gameai_04_alpha_beta_tracer.py
│   ├── gameai_05_depth_limited_eval_demo.py
│   ├── gameai_06_run_all_demos.py
│   ├── gameai_cli_tool.py
│   ├── gameai_complexity_calculator.py
│   ├── gameai_eval_framework.py
│   ├── gameai_game_engine.py
│   ├── gameai_solvers.py
│   ├── gamedev_vfx_rig_mcp.py
│   ├── generate2dsprite.py
│   ├── glb_forge.py
│   ├── godot_pixel_pipeline.py
│   ├── godot_pixel_ppu_texel_calc.py
│   ├── godot_pixel_tool.py
│   ├── grass_param_scaler.py
│   ├── grass_patch_layout_generator.py
│   ├── grass_tuft_palette_tool.py
│   ├── harmonizer_ai_retexture.py
│   ├── harmonizer_common.py
│   ├── harmonizer_fix_basicsr.py
│   ├── harmonizer_inventory_blender.py
│   ├── harmonizer_normalize_blender.py
│   ├── harmonizer_pbr_derive.py
│   ├── harmonizer_texel_blender.py
│   ├── harmonizer_upscale_batch.py
│   ├── image_to_pixel.py
│   ├── init_godot_pixel_project.py
│   ├── loot_window.py
│   ├── lpc_character_builder.py
│   ├── map2d_build_motion_mask.py
│   ├── map2d_build_scene_preview.py
│   ├── map2d_compose_layered_preview.py
│   ├── map2d_conform_background.py
│   ├── map2d_edit_locality_check.py
│   ├── map2d_export_godot.py
│   ├── map2d_export_ldtk.py
│   ├── map2d_export_tiled.py
│   ├── map2d_extract_platform_strip.py
│   ├── map2d_extract_prop_pack.py
│   ├── map2d_extract_scene_lights.py
│   ├── map2d_extract_terrain_tiles.py
│   ├── map2d_hibit_plate.py
│   ├── map2d_map_bundle.py
│   ├── map2d_map_nav.py
│   ├── map2d_scene_layout_guide.py
│   ├── map2d_scene_motion.py
│   ├── map2d_validate_chunks.py
│   ├── map2d_validate_layout.py
│   ├── map2d_validate_parallax.py
│   ├── map2d_validate_stage.py
│   ├── media2d_cli_media.py
│   ├── media2d_forge_doctor.py
│   ├── media2d_generate_media.py
│   ├── media2d_media_config.py
│   ├── media2d_media_ledger.py
│   ├── media2d_media_mp4.py
│   ├── media2d_media_providers.py
│   ├── media2d_route_media.py
│   ├── newdev_skill_inventory.py
│   ├── normal_map_gen.py
│   ├── patch_balance_csv.py
│   ├── patch_godot_imports.py
│   ├── pixel_atlas_manager.py
│   ├── pixel_composer_tool.py
│   ├── pixel_perfect.py
│   ├── pixel_perfect_integer_scale.py
│   ├── pixel_perfect_resolution_matrix.py
│   ├── pixel_perfect_tools_integer_scale.py
│   ├── pixel_size.py
│   ├── pixel_size_checker.py
│   ├── pixel_snapper.py
│   ├── pixelfx_tool.py
│   ├── playtest_report.py
│   ├── polyspoon_tool.py
│   ├── pond_compute_dark_cut.py
│   ├── pond_generate_demo_scene.py
│   ├── pond_mcp_server.py
│   ├── pond_water_engine.py
│   ├── potion_liquid_sim.py
│   ├── prop_extractor.py
│   ├── r2g.py
│   ├── r2g_core.py
│   ├── r2g_fal.py
│   ├── r2g_media.py
│   ├── r2g_viewer.py
│   ├── sand3d_builder.py
│   ├── sand3d_manager.py
│   ├── see_through.py
│   ├── seethrough_alpha_bitmask_generator.py
│   ├── seethrough_bayer_dither_simulator.py
│   ├── seethrough_radius_scaler.py
│   ├── seethrough_spritesheet_border_checker.py
│   ├── snow_generate_demo_scene.py
│   ├── snow_ice_baker.py
│   ├── snow_verify_winter_bake.py
│   ├── sprite_assemble_frames.py
│   ├── sprite_build_animation_clips.py
│   ├── sprite_export_engine.py
│   ├── sprite_fx_pixelfx.py
│   ├── sprite_hibit_fx.py
│   ├── sprite_make_anchor_layout.py
│   ├── sprite_make_layout_guide.py
│   ├── sprite_master_still.py
│   ├── sprite_palette_tool.py
│   ├── sprite_pixel_look.py
│   ├── sprite_pixel_reduce.py
│   ├── sprite_plan_guide.py
│   ├── sprite_scale_frames.py
│   ├── sprite_sheet_qc.py
│   ├── sprite_slicer.py
│   ├── sprite_stacker.py
│   ├── tall_grass_simulator.py
│   ├── test_daynight.py
│   ├── test_extractor.py
│   ├── test_fantasy.py
│   ├── test_gameai.py
│   ├── test_grass.py
│   ├── test_newdev.py
│   ├── test_pixel_perfect.py
│   ├── test_playtest.py
│   ├── test_pond.py
│   ├── test_seethrough.py
│   ├── test_toolkit.py
│   ├── test_wind.py
│   ├── threejsassets_manager.py
│   ├── trail_calc.py
│   ├── trail_sim.py
│   ├── transition_engine.py
│   ├── transitions_generate_previews.py
│   ├── transitions_project_auditor.py
│   ├── transitions_verify_palette_safety.py
│   ├── unirig_tool.py
│   ├── unpack_libraries.py
│   ├── uvsprites_uv_bake.py
│   ├── validate_pixel_project.py
│   ├── validate_toolkit.py
│   ├── vfx_forge.py
│   ├── video2d_animation_review.py
│   ├── video2d_colour_lock.py
│   ├── video2d_engine_export.py
│   ├── video2d_finish_frames.py
│   ├── video2d_gait_loop.py
│   ├── video2d_pixel_motion.py
│   ├── video2d_prepare_i2v_input.py
│   ├── video2d_register_clip.py
│   ├── video2d_retime.py
│   ├── video2d_sprite_set.py
│   ├── video2d_validate_animation.py
│   ├── video2dsprite.py
│   ├── voxl_client.py
│   ├── wind_split_tree.py
│   ├── wind_trees.py
│   └── xprite_pixelate_tool.py
└── tools/
    ├── abo_catalog.json
    ├── asset-harmonizer-asset-harmonizer.html
    ├── asset-harmonizer-qa_checklist.md
    ├── asset-harmonizer-requirements.txt
    ├── assets_index.json
    ├── codeart2d-dirt-path.material.json
    ├── codeart2d-fx-template.mjs
    ├── codeart2d-fx_verify.mjs
    ├── codeart2d-hero.anim.json
    ├── codeart2d-hero.rig.svg
    ├── codeart2d-meadow-layout.json
    ├── codeart2d-openai.yaml
    ├── codeart2d-palette.json
    ├── codeart2d-parallax-gen.json
    ├── codeart2d-plate-effects.json
    ├── codeart2d-potion-icons.svg
    ├── codeart2d-slash.fx.json
    ├── codeart2d-slime.pixelspec.json
    ├── codeart2d-walker16x24.pixelspec.json
    ├── codeart2d-water-grass.material.json
    ├── crt-shader-PixelArtCRT.shader
    ├── crt-shader-crt.gdshader
    ├── crt-shader-crt.glsl
    ├── fantasy-first-design-sample_brief.json
    ├── flat2iso-flat2iso.html
    ├── forge-codeart.schema.json
    ├── forge-common.schema.json
    ├── forge-host.schema.json
    ├── forge-map.schema.json
    ├── forge-media.schema.json
    ├── forge-sprite.schema.json
    ├── forge-video.schema.json
    ├── game-ai-adversarial-search-skillset_manifest.json
    ├── game-ai-adversarial-search-tool_schemas.json
    ├── game-uv-mapped-sprites-uv_lookup_godot.txt
    ├── game-uv-mapped-sprites-uv_lookup_unity.txt
    ├── generate2dmap-map-runtime.mjs
    ├── generate2dmap-openai.yaml
    ├── generate2dmedia-capabilities.json
    ├── generate2dmedia-openai.yaml
    ├── generate2dmedia-prices.json
    ├── generate2dsprite-openai.yaml
    ├── godot-pixel-pipeline-apply_retro_3d_preset.gd
    ├── godot-pixel-pipeline-aseprite_export.sh
    ├── godot-pixel-pipeline-assets-project_2d.godot.ini
    ├── godot-pixel-pipeline-assets-project_3d_retro.godot.ini
    ├── godot-pixel-pipeline-atlas_texture_helper.gd
    ├── godot-pixel-pipeline-auto_nearest.gd
    ├── godot-pixel-pipeline-godot_editor-set_nearest_materials.gd
    ├── godot-pixel-pipeline-godot_scripts-atlas_texture_helper.gd
    ├── godot-pixel-pipeline-godot_scripts-auto_nearest.gd
    ├── godot-pixel-pipeline-godot_scripts-pixel_camera_2d.gd
    ├── godot-pixel-pipeline-godot_scripts-weapon_sprite.gd
    ├── godot-pixel-pipeline-palette_swap.gdshader
    ├── godot-pixel-pipeline-pixel_camera_2d.gd
    ├── godot-pixel-pipeline-posterize_dither.gdshader
    ├── godot-pixel-pipeline-project_2d.godot.ini
    ├── godot-pixel-pipeline-project_3d_retro.godot.ini
    ├── godot-pixel-pipeline-psx_retro.gdshader
    ├── godot-pixel-pipeline-set_nearest_materials.gd
    ├── godot-pixel-pipeline-shaders-palette_swap.gdshader
    ├── godot-pixel-pipeline-shaders-posterize_dither.gdshader
    ├── godot-pixel-pipeline-shaders-psx_retro.gdshader
    ├── godot-pixel-pipeline-weapon_sprite.gd
    ├── interactive-tall-grass-TallGrassController.cs
    ├── interactive-tall-grass-TallGrassShear.shader
    ├── interactive-tall-grass-agent-prompt.md
    ├── interactive-tall-grass-tall_grass.gd
    ├── interactive-tall-grass-tall_grass_core.ts
    ├── interactive-tall-grass-tall_grass_patch_setup.gd
    ├── interactive-tall-grass-test_tall_grass.gd
    ├── interactive-tall-grass-wading.gd
    ├── lpc_catalog.json
    ├── new-game-developer-sample_inventory.json
    ├── pixel-art-day-night-lut-PaletteTimeController.cs
    ├── pixel-art-day-night-lut-PaletteTimeLUT.shader
    ├── pixel-art-day-night-lut-demo_cottage.png
    ├── pixel-art-day-night-lut-demo_cycle.gif
    ├── pixel-art-day-night-lut-demo_cycle_sheet.png
    ├── pixel-art-day-night-lut-demo_palette_lut.png
    ├── pixel-art-day-night-lut-demo_palette_lut_preview.png
    ├── pixel-art-day-night-lut-overrides.example.json
    ├── pixel-art-day-night-lut-palette_time.frag
    ├── pixel-art-day-night-lut-palette_time.gd
    ├── pixel-art-day-night-lut-palette_time.gdshader
    ├── pixel-art-day-night-lut-palette_time.js
    ├── pixel-art-day-night-lut-palette_time.vert
    ├── pixel-art-day-night-lut-palette_time_global.gdshader
    ├── pixel-art-day-night-lut-palette_time_manager.gd
    ├── pixel-art-pond-water-PixelArtPondWater.hlsl
    ├── pixel-art-pond-water-default_pond_palette.json
    ├── pixel-art-pond-water-demo_layers_breakdown.png
    ├── pixel-art-pond-water-demo_pond_animated.gif
    ├── pixel-art-pond-water-pond_config_320x180.json
    ├── pixel-art-pond-water-pond_water.gdshader
    ├── pixel-art-pond-water-tool_definitions.json
    ├── pixel-art-pond-water-tree_reflection.gdshader
    ├── pixel-art-screen-transitions-PixelArtTransitionController.cs
    ├── pixel-art-screen-transitions-PixelBayerDither.shader
    ├── pixel-art-screen-transitions-PixelDiagonalWipe.shader
    ├── pixel-art-screen-transitions-PixelDiamonds.shader
    ├── pixel-art-screen-transitions-PixelFade.shader
    ├── pixel-art-screen-transitions-PixelIris.shader
    ├── pixel-art-screen-transitions-PixelPixelate.shader
    ├── pixel-art-screen-transitions-PixelShutters.shader
    ├── pixel-art-screen-transitions-PixelSteppedFade.shader
    ├── pixel-art-screen-transitions-agent-master-prompt.md
    ├── pixel-art-screen-transitions-bayer_dither.gdshader
    ├── pixel-art-screen-transitions-bayer_dither.gif
    ├── pixel-art-screen-transitions-diagonal_wipe.gdshader
    ├── pixel-art-screen-transitions-diagonal_wipe.gif
    ├── pixel-art-screen-transitions-diamonds.gdshader
    ├── pixel-art-screen-transitions-diamonds.gif
    ├── pixel-art-screen-transitions-fade.gdshader
    ├── pixel-art-screen-transitions-fade.gif
    ├── pixel-art-screen-transitions-iris.gdshader
    ├── pixel-art-screen-transitions-iris.gif
    ├── pixel-art-screen-transitions-pixelate.gdshader
    ├── pixel-art-screen-transitions-pixelate.gif
    ├── pixel-art-screen-transitions-preview_playground.html
    ├── pixel-art-screen-transitions-shutters.gdshader
    ├── pixel-art-screen-transitions-shutters.gif
    ├── pixel-art-screen-transitions-single-style-prompts.md
    ├── pixel-art-screen-transitions-stepped_fade.gdshader
    ├── pixel-art-screen-transitions-stepped_fade.gif
    ├── pixel-art-screen-transitions-transition.gd
    ├── pixel-art-screen-transitions-transition.tscn
    ├── pixel-art-screen-transitions-transition_manager.gd
    ├── pixel-art-screen-transitions-transitions_contact_sheet.png
    ├── pixel-art-snow-and-ice-PixelIce.shader
    ├── pixel-art-snow-and-ice-PixelSnow.shader
    ├── pixel-art-snow-and-ice-PixelSnowBaker.cs
    ├── pixel-art-snow-and-ice-PixelSnowfall.cs
    ├── pixel-art-snow-and-ice-agent-prompt.md
    ├── pixel-art-snow-and-ice-ice.gdshader
    ├── pixel-art-snow-and-ice-palette-and-config.json
    ├── pixel-art-snow-and-ice-shadows.gdshader
    ├── pixel-art-snow-and-ice-snow.gdshader
    ├── pixel-art-snow-and-ice-snow_bake.gd
    ├── pixel-art-snow-and-ice-snowfall.gd
    ├── pixel-art-snow-and-ice-winter_controller.gd
    ├── pixel-art-wind-trees-row_bend.gdshader
    ├── pixel-art-wind-trees-wind.gd
    ├── pixel-art-wind-trees-wind_tree.gd
    ├── pixel-perfect-PixelPerfectAssetAudit.cs
    ├── pixel-perfect-PixelPerfectAudit.cs
    ├── pixel-perfect-PixelPerfectSceneAudit.cs
    ├── pixel-perfect-apply_pixel_perfect_settings.gd
    ├── pixel-perfect-canvas-pixel-perfect.css
    ├── pixel-perfect-godot4-pixel_audit.gd
    ├── pixel-perfect-godot4-project-settings.cfg
    ├── pixel-perfect-pixelViewport.ts
    ├── pixel-perfect-pixel_audit.gd
    ├── pixel-perfect-pixel_perfect_canvas.js
    ├── pixel-perfect-project_pixel_perfect.ini
    ├── pixel-potion-liquid-slosh-potion_liquid.gd
    ├── pixel_art_atlas_index.json
    ├── pixelfx_catalog.json
    ├── playtest-observation_template.csv
    ├── playtest-sample_observations.csv
    ├── polyspoon_catalog.json
    ├── reference-to-game-LICENSE
    ├── reference-to-game-core.mjs
    ├── reference-to-game-requirements.txt
    ├── sand3d_index.json
    ├── sand3d_search_cache.json
    ├── see-through-SeeThrough2D.cs
    ├── see-through-SeeThroughDither.shader
    ├── see-through-SeeThroughFlat.shader
    ├── see-through-SeeThroughFlatColor.shader
    ├── see-through-SeeThroughOccluder.cs
    ├── see-through-SeeThroughOutline.shader
    ├── see-through-SeeThroughOutline.skillset.shader
    ├── see-through-SeeThroughWindow.hlsl
    ├── see-through-SeeThroughWindow.shader
    ├── see-through-flat_color.frag
    ├── see-through-flat_color.gdshader
    ├── see-through-outline.gdshader
    ├── see-through-outline_1px.frag
    ├── see-through-presets.json
    ├── see-through-see-through.mjs
    ├── see-through-see-through.test.mjs
    ├── see-through-see_through.gd
    ├── see-through-see_through.gdshader
    ├── see-through-see_through_debug_cycler.gd
    ├── see-through-see_through_dither.frag
    ├── see-through-see_through_math.gd
    ├── see-through-see_through_scaled.gdshader
    ├── sprite-scene-extractor-boxes.template.json
    ├── sprite-scene-extractor-requirements.txt
    ├── third-party-notices.md
    ├── threejsassets_catalog.json
    ├── trail-texture-2d-TrailCanvas.cs
    ├── trail-texture-2d-TrailPass.shader
    ├── trail-texture-2d-boot_snow_clumps.gd
    ├── trail-texture-2d-grass_tuft.gd
    ├── trail-texture-2d-snow_dents.gdshader
    ├── trail-texture-2d-trail.gdshader
    ├── trail-texture-2d-trail_canvas.gd
    ├── trail-texture-2d-water_ripples.gd
    ├── video2dsprite-forge-runtime.mjs
    ├── video2dsprite-openai.yaml
    ├── video2dsprite-packed-alpha-runtime.js
    └── video2dsprite-packed-alpha-webgl.mjs
```

## License

Each third-party project keeps its own license. See [tools/third-party-notices.md](tools/third-party-notices.md) and [references/asset-sources.md](references/asset-sources.md).
