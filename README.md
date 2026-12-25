# hermes-game-development

Integrated **game-development** skill for Hermes Agents — self-contained handbook covering pitch → GDD → narrative → numerical balance → Unity/Unreal/Godot code → art direction → technical art → QA → release, with 10 role checklists, templates, and MCP tooling guidance.

游戏开发整合版 Skill：立项 → 设计文档 → 剧情世界观 → 数值 → 代码 → 美术与画风 → 技术美术 → 测试 → 发布。

## Install

As a Hermes skill tap (recommended):

```bash
hermes skills tap add Bosconovitchi/hermes-game-development
hermes skills install Bosconovitchi/hermes-game-development/game-development
```

Or copy `skills/game-development/` into `$HERMES_HOME/skills/` (see `skills/game-development/README.md`).

## Contents

- `skills/game-development/SKILL.md` — hub: triggers, routing table, workflow
- `skills/game-development/references/` — 13 role/phase chapters (fixed 8-section skeleton)
- `skills/game-development/templates/` — pitch card, GDD, numerical table, task breakdown, asset spec, test plan
- `skills/game-development/examples/mini-2d-platformer/` — runnable white-box example (`demo.py`, self-test)
- `skills/game-development/tools/validate_skill.py` — structural + numerical self-check

## Version & license

v0.2.0, MIT. See `skills/game-development/CHANGELOG.md`, `LICENSE`, and `THIRD_PARTY_NOTICES.md`.
