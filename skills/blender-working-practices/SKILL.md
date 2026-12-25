---
name: blender-working-practices
description: Use when modelling, reshaping, smoothing, rebuilding or rendering a mesh in Blender for a person who reviews each result, especially character or face parts, matching a reference model or photo, choosing between voxel remesh, decimate, wrap/refit or a hand-built quad cage, or after feedback such as "choppy", "blocky", "pitted", "contorted", "looks bad" or "that is not what I asked".
---

# Blender working practices

Lessons from long reviewed character work (head, eyes, lids, lashes). They add to `blender-core` and the specialist skills; they do not replace them.

**Core principle:** build the simplest clean thing that meets the stated target, judge it the way the reviewer will look at it, and change only what was named.

## 1. Before building

- **Agree the end state and the stages first.** Step-by-step work with no agreed target was rejected wholesale twice. Write the stages, get a yes, then show one stage at a time and wait for approval.
- **Ask which source is the authority** when sources disagree (generated model vs reference art vs another model). They do disagree, and matching the wrong one wastes whole rounds.
- **Inspect inputs before deciding to rebuild.** Count loose pieces, look for quads stored as triangle pairs, check for UVs, packed images, split vertices at UV seams. A mesh that looks unusable may already hold the parts or the topology needed.
- **When to ask:** if the brief already names the part, the change and the limits, proceed and state your reading. Ask only when two sources or two instructions conflict, or the choice cannot be undone.
- **Prefer a designed shape over a faithful copy of a noisy source** unless told to copy exactly. Say which you did.

## 2. Scope and files

- Change only what was named. "Do not edit this round" means analysis only. "Only the upper lashes" means the lower ones are untouched even if they look worse to you.
- Never edit the person's originals. One new file per stage. Keep superseded versions unless told to delete.
- Superseded parts stay in the new file, where the person left them and visible in the viewport. A new part asked to be kept "off the face" is parked by object location only, next to where the person parked theirs, and built so that location 0,0,0 seats it.
- Do not mirror one side onto the other unless asked: generated characters are asymmetric and each side is fitted to its own host.
- If the person moved or re-saved something themself, build from their file and keep their placement.
- After every save, run a diff between the previous and new file: object count, per-mesh hash, location, material, visibility, unpacked images. Report "N unchanged, these changed". Hash the originals.

## 3. Choosing the build method

| Situation | Do | Avoid, and why |
|---|---|---|
| Several shapes must become one clean piece | Design one all-quad cage (strip + lofted rings from a removed patch) with a Subdivision modifier | Voxel remesh fusing overlaps: pitted trench at every join, seams, about half the points irregular; smoothing cannot repair it |
| Reduce density | Build at the wanted density, or lower the subdivision level | Decimate on organic shapes: facets and measurable shrink |
| Move a shape onto another mesh | Sample the source as a height field or along rays from a fixed interior point; fit to a subdivided copy of the source | Nearest-point fitting or wrapping old topology onto it: crumpled lips, nostrils, ears, lid overlaps |
| Change size or proportion | One blended similarity transform for the whole region and everything riding on it | Per-vertex fitting: breaks every clearance |
| Describe a noisy sampled shape | Fit low-order curves (centre line, width, thickness) and drop sections whose spacing jumps | Lofting the raw samples: wobble and garbage root sections |
| Triangulated export of a quad mesh | Pair triangles back into quads | Retopologising from scratch |

Things that sit on a surface (lashes, brows) must be built in the host's coordinates with an explicit clearance rule (above skin, outside the eyeball), re-applied after any later edit.

## 4. Smoothing an existing mesh

- Smooth the **cage**, not the subdivided result, and only the region that needs it, with weights fading to zero at the region's edge.
- Use a gentle flow with a dial: `V -= 0.2 * w * L(L V)` (uniform Laplacian applied twice), tens to a few hundred steps. It removes kinks and keeps the form.
- Do **not** solve the fairing to convergence: tubes and blades collapse into thin stalks.
- Vertices with no edges make the Laplacian send them to the origin. Remove loose vertices first.
- Render two or three strengths side by side against the original, pick one, and discard the over-strong one without showing it.
- Re-check size, tip positions and clearances afterwards.

## 5. Judging the result

Front-lit whole-object renders hide faults. Before calling anything smooth or matching:

- Plain grey material, no texture, until the shape is approved.
- Close views from **top and underneath under low side (raking) light**, plus front, three-quarter, both sides and the back. The person will lift the part off the model and turn it over, so hidden sides must be clean.
- A wireframe view to show the edge layout: a temporary copy with a Wireframe modifier and a black material, rendered in Cycles over the grey surface, then removed.
- All of these are Cycles renders with an orthographic camera and a small-angle sun; see section 8.
- For a feature on a face: also the whole face from front, three-quarter and side, with neighbours present (eyes are judged with lashes on).
- A before/after pair for any change to an existing shape.
- Enlarged front crops beat cross-section slices. Score every point; never drop the worst ones from a reported figure.
- A parked object can sit between an orthographic camera and the subject. Hide it from renders.

Look at the sheets yourself before sending. Numbers support the look; they do not replace it.

## 6. Checks before showing

Run on the evaluated (subdivided) surface and on the cage. Loose vertices, open edges and points inside the host must be zero. The other figures have no fixed pass mark: report them, compare with the previous version, and find where the worst ones sit.

- loose vertices, open edges, edges with more than two faces
- share of faces that are quads; points not joining four quads
- face-to-face angle: median, share over 20, 40, 60 degrees
- stretched quads (over 3:1, over 6:1) and twisted quads
- clearance to the host surface and to the eyeball; points inside
- bounding size and key landmark positions against the previous version

## 7. Reporting

- Lead with what is on the sheet and whether the target is met.
- List what is still not right, including what you could not locate. A confident "fixed" that the reviewer disproves in a minute costs more than an honest "the roots still neck slightly".
- State any reading you made of an ambiguous instruction ("I read 'a new set' as the upper lashes only").
- Label views with the character's left and right and which side of the image that is.

## 8. Headless gotchas

- If background Blender hangs at startup with no output on Linux, set `XDG_RUNTIME_DIR` to an empty folder: a stalled desktop file-system mount can block it.
- Workbench and EEVEE need a graphics context and can crash headless; Cycles on the GPU does not. Run one GPU render job at a time, and split long view lists into separate commands so none hits the command timeout.
- Blender's Python has no scipy. Export `.npz`, compute in system Python, apply back in Blender.
- A file saved in Edit Mode silently discards background mesh edits: switch to Object Mode first, and write geometry in place rather than swapping mesh datablocks.
- Images in these files are packed: assign a newly loaded image to the node; changing `filepath` does nothing.
- Python loops over millions of vertices take tens of minutes; `foreach_get` with numpy takes seconds.
- Lambdas created in a loop need default-argument capture (`lambda x, co=co: ...`), or every blade uses the last fit.
- Use `bpy.data.meshes.new_from_object` for evaluated copies; a second `to_mesh()` can free the first.
