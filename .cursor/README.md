# Cursor layout

This repository was written for Claude Code (`CLAUDE.md` → `AGENTS.md` → `skills/ppt-master/`). Cursor reads `AGENTS.md` too, but it only auto-discovers skills under `.cursor/skills/`.

```
.cursor/
├── README.md
├── skills/
│   └── ppt-master/SKILL.md    # discovery wrapper (auto-invoked)
└── rules/
    ├── README.md              # how to add rules
    ├── ppt-master.mdc         # always-on: load the real skill
    └── local.mdc              # your preferences
```

Runtime truth stays at `skills/ppt-master/`. The wrapper skill and the always-on rule exist so you do not have to remind the agent to use it.

After pulling these files, reload the Cursor window if the skill does not appear in the skill picker.
