# game-development — 整合版游戏开发 Skill

供 Hermes Agent 直接使用的自包含游戏开发手册：创意/立项 → 设计文档 → 剧情世界观 → 数值 → 代码 → 美术与画风 → 技术美术与性能 → 测试 → 发布，覆盖 10 个岗位的检查清单、模板与 MCP 调用指引。

> 这是 Skill，不是某个游戏。示例一律原创虚构，不含现成游戏 / IP 的名称、角色、台词与数值表。

## 安装

将本目录复制到 Hermes 技能目录（以 `$HERMES_HOME` 为准；未设置时为 `~/.hermes`，Windows 上通常是 `%LOCALAPPDATA%\hermes`）：

```bash
# Linux / macOS
cp -r game-development ~/.hermes/skills/

# Windows (PowerShell)
Copy-Item -Recurse game-development "$env:LOCALAPPDATA\hermes\skills\"
```

重启 Hermes 会话后，`hermes skills list` 应能看到 `game-development`，Agent 在涉及游戏设计 / 开发的任务中会自动加载。

## 使用

直接用自然语言描述目标，例如：

- 「评估这个 2D 平台跳跃创意，给一页立项卡」
- 「按 GDD 模板写一个 Roguelike 的战斗系统设计」
- 「设计一套 1–30 级成长曲线和掉落表，验算 Lv20 数值」
- 「Godot 里实现敌人巡逻 + 攻击状态机，给代码结构和测试要点」
- 「给这个项目定美术风格板和资产命名规范」

Agent 会按 `SKILL.md` 路由表先读对应 `references/` 章节，再用 `templates/` 产出文件。MCP（Unity / Godot / Unreal / Blender 等编辑器桥）是可选加速器，安装方式见 `references/mcp-tools.md`；未配置 MCP 时 Skill 仍可独立工作。

## 目录

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 枢纽：触发条件、路由表、总工作流、铁律 |
| references/ | 岗位与阶段细节（固定骨架，00–10） |
| `references/mcp-tools.md` | MCP / 外部 Skill 调用指南（引用不复制） |
| `references/source-priority.md` | 来源优先级与整合边界 |
| `templates/` | 立项卡、GDD、数值表、任务拆分、资产规格、测试计划 |
| `examples/mini-2d-platformer/` | 可运行白盒示例：`demo.py`（Python 标准库自测/交互）+ 立项卡/GDD/关卡布局/配置表 |
| `tools/validate_skill.py` | 自检脚本：frontmatter、内部引用、八段骨架、数值表复算（`python3 tools/validate_skill.py .`） |

## 版本与许可

v0.2.0（2026-12-25），SemVer，见 `CHANGELOG.md`。原创文本与模板 MIT 许可，见 `LICENSE`；第三方来源逐项登记在 `THIRD_PARTY_NOTICES.md`。

> 若通过 HermesMarket 安装，以 Market 页面为准（v0.1.0 时发布规范尚未核实，链接待发布后回填到 `SKILL.md` frontmatter 的 `homepage`，未发布前保持为空）。
