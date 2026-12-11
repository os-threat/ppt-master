---
name: ppt-master
description: >
  Routes and executes the PPT Master presentation workflow for this repository.
  Use immediately when the user asks about presentations, slides, PPT, PPTX,
  decks, courseware, templates, beautify, fill, enhance, narration, animation,
  os_threat, Generate PPTX, Create Template, Image to PPTX, or ppt-master —
  including questions, planning, source intake, project init, SVG authoring,
  or export. Do not wait to be reminded. Load and follow the package skill
  before answering or editing.
---

# PPT Master (Cursor entry)

This folder is **Cursor discovery only**. It is not the runtime package.

## Do this first — every matching request

1. Resolve the repository root from the workspace.
2. Set `SKILL_DIR` to `<repo>/skills/ppt-master` (never this `.cursor/skills/ppt-master` directory).
3. Read `<SKILL_DIR>/SKILL.md` in full.
4. Follow that file's mandatory load order (integrity gate → routing → one runtime authority). Do not invent a parallel procedure.

On Windows, if a documented `python3` command is missing, rerun it with `python`.

## Why this wrapper exists

Cursor auto-discovers project skills under `.cursor/skills/`. The real workflows, scripts, templates, and path math live in `skills/ppt-master/`. Moving or copying that tree here would break `SKILL_DIR` and `REPO_ROOT`.

## After the package skill loads

- One top-level route only: Generate PPTX, Create Template, Fill Native PPTX, or Enhance Native PPTX.
- Stop at every blocking gate. Do not decide for the user.
- User-facing Markdown cleanup in `projects/` is ordinary editing; still read the package skill before any generation or package modification.

## Cursor extras

- Persistent rules: `.cursor/rules/`
- Personal overrides: `.cursor/rules/local.mdc`
- Repo-wide style (not Cursor rules): `docs/rules/`
