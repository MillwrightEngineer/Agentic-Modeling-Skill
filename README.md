# Agentic modelling skills

Agent skills that take a 3D asset from an idea or concept art to a rigged, animated and exported file, using [Tripo](https://www.tripo3d.ai/) for generation and Blender for everything after. They work with Claude Code and other agents that read `SKILL.md` files.

## How it fits together

| Skill | Role |
|---|---|
| `agentic-modeling-workflow` | The entry point. Sets the stages and checks, for unattended or reviewed work, picks the skill for each stage, and settles conflicts between them |
| `tripo-character-pipeline` | Reference art, generation within a credit budget, inspecting downloads, the handoff to Blender |
| `blender-working-practices` | How to build, smooth and judge modelling that a person reviews |
| 28 `blender-*` skills | Specialist Blender work with headless tools: retopology, baking, rigging, shape keys, animation, export and more |

The stages are: brief, reference art, generate, inspect, assign file roles, model and clean, texture, rig, face, parts, animate, export. See the [skill catalog](AGENTS.md#skills) and the [stage map](skills/agentic-modeling-workflow/references/stage-map.md).

## Install

```bash
git clone https://github.com/MillwrightEngineer/Agentic-Modeling-Skill.git ~/agentic-modeling-skills
for s in ~/agentic-modeling-skills/skills/*/; do ln -s "$s" ~/.claude/skills/; done
```

Requirements:

- Blender 5.2 LTS or newer and Python 3.9+. Set `BLENDER_EXE` if `blender` on your path is older.
- For generation only: Tripo's official CLI and a developer account. Generation uses paid credits.

```bash
npm install -g tripo-cli
tripo login
claude mcp add tripo --scope user -- tripo mcp --toolset full   # optional: MCP tools in Claude Code
```

## Checks

```bash
python tools/check_repo.py                 # skill format and links
python tools/sync_shared.py --check        # shared helper copies
python -m unittest discover -s tests/unit
BLENDER_EXE=/path/to/blender python tools/run_tests.py
```

One Blender test opens a real window. On a headless host run the suite with `BAS_SKIP_GPU=1` to skip it and the other GPU tests.

## Credits and licence

MIT; see [LICENSE](LICENSE).

The 28 specialist Blender skills, their tools and tests come from [Blender Agent Skills](https://github.com/EL4CTEO/blender-skills) by EL4CTEO, also MIT. [THIRD_PARTY.md](THIRD_PARTY.md) lists what was copied and what was changed. For those skills alone, or for their updates, use that project.

`tripo-character-pipeline` uses only Tripo's official CLI and MCP server. This is not an official Tripo or Blender product.
