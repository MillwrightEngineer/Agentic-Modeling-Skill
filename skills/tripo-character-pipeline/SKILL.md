---
name: tripo-character-pipeline
description: Use when generating, downloading, rigging, animating or converting a 3D character or prop with Tripo (tripo CLI, Tripo MCP tools, Tripo Studio, DCC Bridge), or when a Tripo GLB/FBX is about to be cleaned up, textured, rigged or animated in Blender. Covers HD versus Smart Mesh downloads, fused lashes, eyes, beards or limbs, missing UVs, and "rigged" files with no skeleton.
---

# Tripo character pipeline

**Core principle:** a Tripo model is raw material. Decide what each file is for, look inside it, and settle the plan before spending credits or editing a mesh.

## Route

| The user has | Start at |
|---|---|
| An idea or art | Stage 1 |
| Downloaded Tripo files | Stage 3 |
| A "rigged" file to animate | Stage 3, then "Animating an existing file" |
| A prop or static object | Stages 1 to 3, then import; skip the character rules |

Stage numbers are this skill's own.

Use the official `tripo` MCP tools (`tripo_plan`, `tripo_multiview_to_3d`, `tripo_rig_check`, ...) or the official `tripo` CLI. Before the first paid step, run `tripo whoami`. Signed out with a person present: ask whether the account is international (`ov`) or China (`cn`), run `tripo login --region <ov|cn> --no-wait`, relay the page and code, and rerun the same command to finish. Signed out with nobody to approve the sign-in: report "Tripo sign-in needed" and continue with whatever needs no Tripo call. Never ask for a key in chat. Send art and keys to no third-party proxy or "free credits" endpoint.

## Stage 1: Reference art

**Four supplied views, or no generation.** Every generated asset, and every part generated on its own, starts from four images: front, back, left and right. The person who owns the job supplies them. Never generate from text or from a single image, and never make the missing views yourself (no `text-to-model`, `image-to-image` or `image-to-multiview`). A view is missing: do not generate that part, report exactly which views of which part are needed, and carry on with work that does not depend on it.

Check the art before any 3D generation; every later fault is cheaper to fix here.

- Full body, T- or A-pose, arms clear of the torso, legs apart, fingers separate, mouth closed unless an open one is needed.
- **Separate what must move or be replaced.** Generate the body bald and clean-shaven in close-fitting plain clothing. Make hair, beard, apron, cloak, armour and hand props as their own models. Anything generated together comes back as one fused shell.
- Plan the parts now: what each is, how it will attach, and the total cost (`references/generation.md`, "Separate parts").
- Check the four views agree in pose, scale and detail. A side view turned a few degrees or drawn at another scale gives a skewed model: report it and ask for a corrected view before spending on it.
- Ask what the character must do (static, body animation, talking face) and where it will run. That decides the models below.

## Stage 2: Generate

Read `references/generation.md` for models, prices and tested commands.

**The tools will not ask for you.** Run by an agent, the CLI confirms automatically: any paid command without `--dry-run` spends at once, and so do `tripo redo` and the MCP generation tools. The rules below are the only check.

**Spending is authorised by a budget.** Work to a budget in credits and do not stop to ask before each paid step. The budget is, in order: the figure in the request or task, the project's instructions, `TRIPO_BUDGET_CREDITS`, else 500 credits per asset, where one asset is the deliverable with all its parts. Under the budget:

- Before each paid step, get the estimate (`--dry-run`, or the list price in `references/generation.md`) and read the balance. Run the step only if spent + estimate fits the budget and the balance.
- A task with no listed price (each image, each rig-check, each rig, each animation clip) counts as 50 credits until measured. Read the balance before and after every step and use the real cost from then on.
- Record each step in `spend_log.md` beside the asset: step, model, estimate, real cost, balance after, task id.
- Plan the whole job against the budget first, and choose free Blender work for parts that would not fit.
- One paid second attempt per stage at most, counted against the budget, and only after changing the input or the model. Never loop `tripo redo`.
- Budget or balance too small for the next step: stop paid work, finish what Blender can finish, and report what is missing and what it would cost. Do not exceed the budget.

**When a person asks to approve spending,** show this before each paid stage and wait for a yes:

```
Step:      what will run, with which model
Estimate:  N credits, or "no estimate available"
Balance:   N credits
If it disappoints: what we would do next (no automatic re-roll)
```

**Back into Tripo after clean-up.** A model or part cleaned in Blender may go back for a paid step: `model texture` (from the supplied front image, not a text prompt), `mesh uv`, `mesh decimate`, or `anim rig`. Each counts against the same budget. An uploaded file is rescaled (`references/generation.md` gives the limits), so record the scale, inspect what comes back, and save it as a new file.

Either way, report the total spent at the end, with the log.

## Stage 3: Look inside every file

```
python3 scripts/inspect_glb.py file.glb [more.glb ...]
blender -b --factory-startup --python-exit-code 1 --python scripts/inspect_in_blender.py -- file.fbx
```

The first is fast and needs only Python, but reads GLB alone. Use the second for FBX (every `quad=true` result) and to count quads and loose pieces. Paths are relative to this skill's folder. `blender` means a Blender 5.2 or newer executable (`BLENDER_EXE` if it is set).

File names and preview pictures are not evidence. Report what the file is, then continue:

| Finding | Meaning |
|---|---|
| No skeleton | Not rigged, whatever it is called |
| No UVs or images | Geometry only: needs UVs and texturing |
| Millions of triangles, one mesh | HD sculpt: reference and bake source |
| About 20k to 45k triangles | Smart Mesh: candidate working mesh |
| Many meshes | Segmented: parts are reusable separately |

Then check in Blender for loose pieces and fused parts (`references/blender-handoff.md`).

## Stage 4: Give each file one job

- **HD model:** shape and colour reference, bake source. Not the mesh to animate.
- **Smart Mesh:** working mesh. It is usually a quad mesh saved as triangles, so recover the quads before considering a retopology.
- **A Smart Mesh is a new look-alike, not a reduced copy of the HD.** Proportions, mouth and lids differ. Overlay the two first. Where they differ, a straight bake or a whole-surface shrinkwrap smears and crumples.
- **Ask which source is the authority for each feature** (art, HD or Smart Mesh), as a short list: face shape, eyes, lips, ears, body, colour. Work to that list.
- **Body fused or badly proportioned?** Stop repairing it. Keep it as a measured reference and build on a parametric base mesh such as MakeHuman/MPFB.

## Stage 5: Blender

Read `references/blender-handoff.md` for import, defects and the checks before rigging.

For a whole asset, `agentic-modeling-workflow` sets the stage order and settles conflicts between skills. If installed, use these skills for the work itself: `blender-working-practices` (stages, review, build method), `blender-character-rigging`, `blender-facial-shapekeys`, `blender-texture-baking`, `blender-export-pipelines`.

Keep downloads read-only. Save one new file per stage. Whether a person approves each stage is set by `agentic-modeling-workflow` ("Reviewed or unattended").

## Animating an existing file

1. Inspect it. **No skeleton: say so first.** The rig was probably lost in export or never downloaded. Ask for the rig task id or a fresh download from where it was rigged: `tripo history` lists only tasks made by this CLI on this computer. With an id, use `tripo task get <id> --download`; an id from another account or region is not found. Otherwise offer to rig it as a new, separately approved step.
2. Skeleton present, and the Tripo rig task is known: `retarget` works on **that rig task's id only**, never on a file.
3. Skeleton present, no task: animate the existing skeleton in Blender. Re-rigging would replace the user's rig and weights.
4. Compare bones, weights, materials and old clips before and after. Export under a new name.

## Common mistakes

| Mistake | Instead |
|---|---|
| Picking the HD file because it looks best | Compare plain grey, same camera, then assign jobs |
| Decimating the HD to get a working mesh | Use the Smart Mesh. Tripo's `mesh decimate` is a paid step, needs a file under 150 MB, and by default stops at 20,000 triangles or 10,000 quads |
| Wrapping an old head onto a new Smart Mesh | Recover the Smart Mesh's own quads |
| Smoothing across fused thighs, armpits or straps | Cut and cap, or change to a base mesh |
| Spending with no estimate, log or limit | Estimate, check the budget, run, log the real cost |
| Re-rolling until it looks right | One second attempt per stage, with a changed input |
| Setting `export_orientation` at generation | Set it on the final `convert` |
