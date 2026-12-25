# Changelog

## 0.2.0

- Unattended work is the default: the agent writes `brief.md`, checks each stage itself and reports at the end. Stage-by-stage approval remains for reviewed work.
- Tripo spending is authorised by a credit budget (request, project instructions, `TRIPO_BUDGET_CREDITS`, else 500 per asset) with a `spend_log.md`, in place of a yes before every paid step.
- Generation starts only from four supplied views (front, back, left, right) per generated part. No text-to-3D, no single-image generation, no agent-made views.
- A cleaned model may go back into Tripo for texture, UV, decimate or rig, inside the same budget.

## 0.1.0

- New entry skill `agentic-modeling-workflow`: one staged route from brief to exported asset.
- `tripo-character-pipeline`: generation with Tripo, file inspection and the Blender handoff.
- `blender-working-practices`: build, smoothing and review method for modelling that a person inspects.
- 28 Blender skills and their tools from EL4CTEO's Blender Agent Skills 2.1.1 (see `THIRD_PARTY.md`).
