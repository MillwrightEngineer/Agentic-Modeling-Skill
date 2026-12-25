# Stage map

Tools run through `blender-core`:
`python skills/blender-core/scripts/run_in_blender.py --blend FILE --tool NAME -- [options]`. Use `--tool NAME -- --help` for a tool's real options.

| Stage | Skill | Tools | Check before moving on |
|---|---|---|---|
| 1 Brief | this skill | | Stage list and budget written down (approved, when reviewed) |
| 2 Reference art | `tripo-character-pipeline` | | Four supplied views per generated part; views agree; pose clear; parts separate |
| 3 Generate | `tripo-character-pipeline` | `tripo` CLI or MCP | Estimate fits the budget; real cost logged; preview checked |
| 4 Inspect | `tripo-character-pipeline`, `blender-asset-qa` | `inspect_glb.py`, `inspect_in_blender.py`, `qa_check`, `review_shots` | Skeleton, UVs, textures, loose pieces and fused parts reported |
| 5 Assign roles | `tripo-character-pipeline` | | Each file has one job; authority agreed per feature |
| 6 Model and clean | `blender-working-practices`, plus `blender-retopology-uv`, `blender-sculpting` or `blender-hardsurface-modeling` | `auto_retopo`, `sculpt_ops`, `apply_stack` | Grey renders approved; no loose or open geometry; size compared with the last version |
| 7 UVs and texture | `blender-retopology-uv`, `blender-texture-baking`, `blender-pbr-materials` | `uv_pack`, `texel_density`, `bake_maps`, `build_pbr_material` | No seams or projection misses in a textured render |
| 8 Rig | `tripo-character-pipeline` (`tripo anim rig`, paid) or `blender-character-rigging` | `rigify_build`, `bind_mesh`, `rig_check`, `stress_poses` | Shoulders, hips, knees and wrists hold at extremes |
| 9 Face | `blender-facial-shapekeys` | `shapekeys` | Each key moves the mesh; neutral, half and full shown |
| 10 Parts | `blender-clothing`, `blender-hair-grooming` | `garment`, `groom` | No clipping in the stress poses |
| 11 Animate | `tripo-character-pipeline` (`tripo anim retarget`, paid, rig task only) or `blender-animation` | Blender's `retarget` (free, needs a source rig with motion in the blend), `bake_action`, `loop_check` | Loop joins; feet planted; in-place or root motion as agreed |
| 12 Export | `blender-game-optimization`, `blender-export-pipelines` | `mesh_stats`, `make_lods`, `export_asset`, `check_export` | Re-imported file matches: triangles, skin, clips, morphs, size |

On the Tripo rig route the order is 8, 11, 10, and stage 9 does not apply (see "Rig route" in the skill).

## Shorter routes

- **Hand-built prop:** Brief, Model, Texture, Export. Set units and pivot first with `blender-scene-setup` (`scene_audit`).
- **Generated prop:** Brief through Texture, then Export.
- **Downloaded character files:** Inspect onward.
- **Animate an existing rigged file:** Inspect, then Animate and Export. If inspection shows no skeleton, say so before anything else.

## Presentation

For a still, turntable or video of the finished asset: `blender-lighting-lookdev` (`turntable`), `blender-camera-framing`, `blender-rendering` (`render_batch`).
