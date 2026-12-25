---
name: agentic-modeling-workflow
description: Use when asked to produce a whole 3D asset rather than do one operation, such as a character, creature or prop taken from an idea, concept art, a Tripo or other AI-generated model, or downloaded files through to a rigged, animated or exported file for Godot, Unity, Unreal, web or print. Also use when unsure which Blender or Tripo skill comes first, or when two of them give conflicting advice.
---

# Agentic modelling workflow

**Core principle:** agree the end state and the stages first, then do one stage at a time, each with its own file and check. This skill sets the order and settles conflicts. The specialist skills do the work.

For a single operation (one bake, one export, one render), skip this and go to the specialist through `blender-core`.

## Reviewed or unattended

- **Unattended (the default):** the agent delivers the finished asset without check-ins. Write the brief, with every assumption, to `brief.md` beside the asset and proceed. Paid generation runs under the budget rule in `tripo-character-pipeline`. At each stage run the check in `references/stage-map.md`, save the standard renders, and go on when it passes. Two fix attempts in Blender per stage (paid second attempts follow the budget rule); then record the fault and go on, or stop if later stages depend on it. Wherever these skills say "ask", "offer", "agree", "approved" or "tell the user", unattended that means: decide, write the choice and the reason in `brief.md`, and check the result yourself.
- **Reviewed:** a person asked to approve stages or is giving feedback on results. Ask the questions below once, then show each stage and wait for a yes before the next, as in `blender-working-practices`.

Something only a person can supply (a sign-in, art that does not exist, a choice the brief leaves open with no safe default) is reported once, in the task's own channel and in the final report, with what is needed; everything that does not depend on it continues.

## First message

Reviewed: ask everything once, then state the plan. Unattended: answer these yourself in `brief.md`:

- What the asset must do (static, body animation, talking face) and where it runs (engine, platform, budget).
- What exists already: art, generated files, measurements. Which source wins when they disagree.
- Generate or model (table below), the parts list, and the stage list.
- Rig route (below). On the Blender rig route every clip needs a source: an animation take (BVH, Mixamo) from the user, or agreement to key it by hand.
- Cost: a rough total from list prices for any paid generation, labelled as an estimate, naming the steps with no listed price. Exact figures come at each paid step. Unattended, state the budget.

If the brief already answers these, state your reading and proceed.

## Generate or model

| Asset | Route |
|---|---|
| Character or creature, organic shape, art to match | Generate with `tripo-character-pipeline`, then clean in Blender |
| Hard-surface prop, simple or to exact dimensions | Model in Blender with `blender-hardsurface-modeling`. No credits |
| Complex or ornate prop from art | Offer both; generation costs credits and needs clean-up |
| Files already downloaded | Start at Inspect |

## Stages

`references/stage-map.md` lists the skill, tool and check for each stage. The numbers are this skill's own; other skills number their stages differently, so refer to stages by name.

1. **Brief** and stage plan.
2. **Reference art:** four supplied views (front, back, left, right) for each generated part. Never generate from text or one image. Parts that must move or be swapped are separate.
3. **Generate**, within the budget.
4. **Inspect** every file before planning work on it.
5. **Assign roles:** reference, working mesh, or a parametric base.
6. **Model and clean** to final topology. Shape checked (or approved, when reviewed) in plain grey.
7. **UVs and texture.** Texturing may wait until after rigging if asked, because it does not change topology.
8. **Rig the body.**
9. **Face:** shape keys, after the rig is final.
10. **Parts:** attach props, fit clothing and hair.
11. **Animate.**
12. **Export**, re-import and report.

A prop skips Rig to Animate. A static prop built in Blender skips Reference art to Assign roles as well.

## Rig route

Choose one in the brief. It fixes the order of stages 8 to 11 and what is paid.

| | Tripo rig | Blender rig |
|---|---|---|
| Use when | Body animation only, Tripo's preset clips are enough, and the file goes straight to an engine | Talking face, custom controls, clips outside the presets, or a rig that will be edited later |
| Order | Rig, Animate (`tripo anim retarget`, paid), then Parts | Rig, Face, Parts, Animate |
| Why | Retarget accepts only the rig task, so anything attached before it is lost | Everything stays in one editable file |

A talking face takes the Blender rig. Tripo's rig returns a triangulated file split at UV seams, and how it skins separate eyes, teeth and a mouth interior is untested.

## Rules for every stage

- One new file per stage. Originals and downloads are never edited.
- Change only what was named.
- Reviewed: show the result and wait for approval before the next stage. A character gets a stop at every stage. A simple prop gets three: blockout, finished model, exported file. Unattended: the stage check replaces the approval, and its renders are kept for the final report.
- Report what is still wrong and what was not tested. Engine-side work (animation trees, LOD groups, lip-sync drivers, collision setup) is outside these skills: say "not tested in the engine" unless it was.

## Where the skills disagree

| Question | Ruling |
|---|---|
| Which skill first? | This one, then `tripo-character-pipeline` for generated assets or the modelling skill for hand-built ones. `blender-core` is the tool runner throughout. |
| Which Blender? | The one in `BLENDER_EXE` (5.2 or newer). Where a skill writes `blender`, use that executable. |
| Rebuild the topology? | First recover a generated mesh's own quads. Use `auto_retopo` only on regions with no usable loops. Use a parametric base when limbs are fused or proportions are wrong. |
| Decimate? | Not on a mesh someone reviews up close, and never to make the working mesh. `make_lods` is fine for prop LODs. Character LODs need the skin kept, which `make_lods` does not do: say so. |
| Tripo rig or Rigify? | See "Rig route". Pick one; do not layer them. |
| Rig or face first? | Final topology, then body rig, then shape keys. Keys added before an upload to Tripo's rig may not come back, and any topology change afterwards discards both. |
| Walk from Tripo or Blender? | Tripo presets on the Tripo rig route. On the Blender route, `blender-animation`: its `retarget` tool needs a source rig with motion (an imported BVH, Mixamo take or other animated armature in the blend), so ask for one or agree to hand-keying. |
| Review renders? | Plain grey with raking light, as `blender-working-practices` describes. `review_shots` adds quick multi-angle coverage; it does not replace the close views. |
| UVs before or after bevels? | Mark seams on the simple cage before the bevel stack; unwrap and pack after the shape is final. |

## Gaps to plan for

No skill builds these, so give each its own stage under `blender-working-practices`. Mouth interior, teeth and tongue change topology, so they belong in Model and clean, before the rig. The rest: the sculpted shape of each viseme, at Face (`shapekeys` creates and checks keys, it does not shape them); collision hulls; concept design with no reference. For Unreal LODs, ask whether one FBX or one per level is wanted, and check each level's triangle count separately.

## Common mistakes

| Mistake | Instead |
|---|---|
| Starting work in the first skill that matches a keyword | Write the stage list first |
| Unattended work with no record | `brief.md`, a render and check per stage, `spend_log.md`, and a final report of what is wrong or untested |
| Stopping to ask when unattended | Decide, write the assumption in `brief.md`, go on |
| Rigging, then fixing the mesh | Finish and approve the shape first |
| Reporting "done" after export | Re-import the file and report what was and was not checked |
