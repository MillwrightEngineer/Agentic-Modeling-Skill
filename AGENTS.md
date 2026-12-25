# Agentic modelling skills

For a whole asset, start at [agentic-modeling-workflow](skills/agentic-modeling-workflow/SKILL.md): it sets the stage order and names the skill for each stage. For one Blender operation, start at [blender-core](skills/blender-core/SKILL.md), then open the specialist for the next decision. Load references on demand. The Blender skills support Blender 5.2 LTS and 5.3; prefer 5.3.1 for 5.3 projects.

## Working in Blender

- Use the live bridge for an open scene with unsaved edits. Inspect scene, mode, selection, units and targets. Never reset a user's live session to get a clean context.
- For a reproducible job run `python skills/blender-core/scripts/run_in_blender.py --list`. Query the actual flags with `--tool NAME -- --help`. A saved input uses `--blend`. A clean scene uses `--empty`. The original positional script path still works.
- Prefer the documented tools and inspect their JSON results. `ok` means execution, `pass` means acceptance. Use `--require-pass` for checks. Each background process ends after one invocation. Save a working copy and pass its path to the next command.
- Finish geometry work with `blender-asset-qa` and a visual review. For exported files verify the delivery using `blender-export-pipelines`. State which render, import and target-engine checks were actually performed.

## Skills

| Skill | Use for |
|---|---|
| [`agentic-modeling-workflow`](skills/agentic-modeling-workflow/SKILL.md) | Plan a whole asset from brief to exported file; settle conflicts between skills |
| [`tripo-character-pipeline`](skills/tripo-character-pipeline/SKILL.md) | Generate with Tripo, inspect downloads, hand off to Blender |
| [`blender-working-practices`](skills/blender-working-practices/SKILL.md) | Build, smooth and review modelling that a person inspects |
| [`blender-core`](skills/blender-core/SKILL.md) | Inspect the build, run tools and plan multi-stage handoffs |
| [`blender-scene-setup`](skills/blender-scene-setup/SKILL.md) | Audit transforms, units, collections, links and libraries |
| [`blender-hardsurface-modeling`](skills/blender-hardsurface-modeling/SKILL.md) | Choose a bevel, boolean and normals stack for mechanical forms |
| [`blender-sculpting`](skills/blender-sculpting/SKILL.md) | Shape organic forms and manage multiresolution detail |
| [`blender-retopology-uv`](skills/blender-retopology-uv/SKILL.md) | Retopologize, unwrap, pack and measure texel density |
| [`blender-pbr-materials`](skills/blender-pbr-materials/SKILL.md) | Build Principled materials, paint surfaces, add wear and place decals |
| [`blender-texture-baking`](skills/blender-texture-baking/SKILL.md) | Bake normals, AO, curvature, IDs and packed maps |
| [`blender-geometry-nodes`](skills/blender-geometry-nodes/SKILL.md) | Build and inspect procedural modifiers from JSON |
| [`blender-gaussian-splats`](skills/blender-gaussian-splats/SKILL.md) | Inspect PLY or SPZ scans and filter a copy with native 5.3 splats |
| [`blender-character-rigging`](skills/blender-character-rigging/SKILL.md) | Build Rigify rigs, bind meshes and test joint deformation |
| [`blender-facial-shapekeys`](skills/blender-facial-shapekeys/SKILL.md) | Check actual deformation of expressions, visemes and corrective keys |
| [`blender-animation`](skills/blender-animation/SKILL.md) | Retarget motion, bake actions and test loop boundaries |
| [`blender-clothing`](skills/blender-clothing/SKILL.md) | Fit clothing, transfer weights and check penetration across poses |
| [`blender-hair-grooming`](skills/blender-hair-grooming/SKILL.md) | Groom hair and fur or prepare cards for a game |
| [`blender-game-optimization`](skills/blender-game-optimization/SKILL.md) | Measure geometry and texture budgets, build and compare LODs |
| [`blender-export-pipelines`](skills/blender-export-pipelines/SKILL.md) | Export FBX, GLB or USD and verify the imported mesh, skin and motion |
| [`blender-camera-framing`](skills/blender-camera-framing/SKILL.md) | Fit or audit a camera over multiple frames with asymmetric safe areas |
| [`blender-lighting-lookdev`](skills/blender-lighting-lookdev/SKILL.md) | Light a product, build an HDRI setup or make a turntable |
| [`blender-rendering`](skills/blender-rendering/SKILL.md) | Render stills and sequences with EEVEE, Cycles or Workbench |
| [`blender-compositing`](skills/blender-compositing/SKILL.md) | Inspect the effect stack, composite a plate and add a removable grade |
| [`blender-stylized-npr`](skills/blender-stylized-npr/SKILL.md) | Create cel bands, contours, ink and Grease Pencil Line Art |
| [`blender-environment-kits`](skills/blender-environment-kits/SKILL.md) | Generate terrain, scatter prototypes and test modular seams |
| [`blender-weather-fx`](skills/blender-weather-fx/SKILL.md) | Light the sky and add fog, precipitation, wet surfaces and lightning |
| [`blender-simulation`](skills/blender-simulation/SKILL.md) | Prepare rigid bodies, cloth, fluids and caches |
| [`blender-video-editing`](skills/blender-video-editing/SKILL.md) | Sequence clips and sound, or solve camera motion in a live Clip Editor |
| [`blender-addon-development`](skills/blender-addon-development/SKILL.md) | Build an extension and check registration and teardown |
| [`blender-pipeline-automation`](skills/blender-pipeline-automation/SKILL.md) | Convert or audit a folder with per-file JSON results |
| [`blender-asset-qa`](skills/blender-asset-qa/SKILL.md) | Check topology, UVs, weights, missing textures and multi-angle previews |

## Working on this repo

- Edit `shared/_bpyx.py` only, then propagate it with `python tools/sync_shared.py`. Keep each specialist usable when installed independently.
- The `blender-*` skills other than `blender-working-practices` come from EL4CTEO's Blender Agent Skills. Keep changes to them small and list each one in `THIRD_PARTY.md`.
- Run `python tools/check_repo.py`, `python tools/sync_shared.py --check`, `python tools/trigger_check.py` and `python -m unittest discover -s tests/unit`.
- Run `python tools/run_tests.py [filter]` with `BLENDER_EXE` set. Use `BAS_SKIP_GPU=1` only without a graphics context.
- Model names and prices in `tripo-character-pipeline` carry a checked date. Re-check them against the installed `tripo` CLI before changing them.
