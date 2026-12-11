# Cursor rules

Project rules for this checkout. Cursor loads every `*.mdc` here according to its frontmatter.

| File | When it applies | Purpose |
|---|---|---|
| [`ppt-master.mdc`](./ppt-master.mdc) | Always | Force-load the PPT Master skill |
| [`local.mdc`](./local.mdc) | Always | Your personal preferences |

## Add a rule

Create a new `*.mdc` in this folder:

```markdown
---
description: Short label shown in the rule picker
alwaysApply: false
globs: projects/**/*.md
---

# Title

Actionable instructions only.
```

- `alwaysApply: true` — every chat in this repo
- `globs` — only when matching files are in context
- Keep each rule to one concern and under ~50 lines
- Do not copy `skills/ppt-master/` workflows into a rule; point at the skill instead

Repo contributor style (prompt/code/language) still lives in [`docs/rules/`](../../docs/rules/). That is not a Cursor rule folder.
