# Third-party content

## Blender Agent Skills, by EL4CTEO

- Source: https://github.com/EL4CTEO/blender-skills
- Version copied: 2.1.1
- Licence: MIT (full text below)

### What was copied

- The 28 folders `skills/blender-*` other than `blender-working-practices`
- `shared/`, `tests/` and `tools/`

Not copied: the project's website and comparison media, images, examples, npm installer, install scripts and agent plugin manifests. To install those skills the way their author intends, or to get updates, use the source repository.

### Changes made here

| File | Change |
|---|---|
| `skills/blender-core/SKILL.md` | Added one paragraph pointing to `blender-working-practices` and `agentic-modeling-workflow` |
| `tools/sync_shared.py` | Copies `_bpyx.py` only into script folders that import it, so skills from other sources are left alone |
| `tools/validate_skills.py`, `tools/smoke_agent.py` | Removed: they check the original project's packaging. `tools/check_repo.py` is this repository's own check |
| `tests/test_core.py` | The documented-commands test skips documents that were not copied |
| `tests/unit/test_comparison.py`, `tests/unit/test_hermes.py` | Removed: they test files that were not copied |

Every other copied file is unchanged.

### Licence

```
MIT License

Copyright (c) 2026 EL4CTEO

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
