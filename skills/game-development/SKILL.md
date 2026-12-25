---
name: game-development
description: "Use when building or designing games: game design, narrative, numerical balance, Unity/Unreal/Godot code, art direction, technical art, QA, and release workflows for Hermes Agents. 游戏设计、剧情世界观、数值、程序、美术、关卡、测试与发布。"
version: 0.2.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [game-development, game-design, unity, unreal, godot, numerical-balance, technical-art]
    homepage: "https://github.com/Bosconovitchi/hermes-game-development"
    related_skills: [hermes-agent, blender, ue57-gamepiece-designer, sandcastle-mobile]
---

# Game Development — 整合版游戏开发 Skill

> **这是什么**：供无上下文的 Hermes Agent 直接使用的自包含游戏开发手册。它给出判断框架、阶段流水线、岗位检查清单、模板与工具调用指引——不是某个具体游戏，不是引擎 API 替代品。引擎 API 与行为以官方文档为准（见 `references/source-priority.md`）。
>
> **语言约定**：正文中文为主，保留英文术语与引擎 API 名。文件名为 kebab-case 英文，标题为中文。

## 何时使用

- 创意评估 / 立项（S1）、写 GDD / 系统 / 关卡 / 战斗设计（S2）
- 剧情、世界观、角色、对话与任务文本（S3）
- 数值：成长曲线、攻防公式、掉落、经济产消、平衡校验（S4）
- 程序实现：Unity（C#）/ Unreal（C++、Blueprint）/ Godot（GDScript、C#）代码、AI、物理、服务端接口（S5）
- 美术与画风：Art Bible、概念、2D/3D/动画/特效资产规范（S6）
- 技术美术与性能：Shader、VFX、LOD、DrawCall、贴图与帧时间预算（S7）
- 完整小项目：分阶段推进、任务拆分、QA 与发布（S8）

**不要用本 Skill**：替代引擎官方文档；分发游戏素材 / IP 设定 / 付费 SDK 原文；保证商业级质量或上架结果；做实时联网对战 / 反作弊的深度实现（只给架构原则）。

## 总工作流（铁律先行）

```
立项 → 设计 → 原型验证 → 生产 → 集成测试 → 发布与运营 → 复盘迭代
```

1. **未过原型验证不得进入大规模生产。** 原型用占位美术验证核心循环是否好玩；只验证「能跑」不算过关。
2. **设计文档与数值表冲突时，以设计文档为准并回写**；改数值必须附影响分析（养成时长、付费、回收）。
3. **美术资产未过命名 / 规格规范不得导入主工程**（见 `references/06-art-style.md` 与 `templates/asset-spec.md`）。
4. **接口先冻结再并行**：客户端 ↔ 服务端契约、配置表结构、文本键在并行开发前定稿。
5. **每个交付物都要有可验收的证据**：构建、试玩记录、模拟报告或测试报告——不报「完成百分比」。

## 路由表：先读哪个 reference

| 你要做的事 | 先读 | 产出模板 |
|---|---|---|
| 判断该不该做、引擎选型、排期风险 | `references/00-overview.md`、`01-producer-project.md` | `templates/pitch-card.md` |
| GDD、系统 / 关卡 / 战斗设计 | `references/02-game-design.md` | `templates/gdd.md`、`task-breakdown.md` |
| 世界观、角色、主线 / 支线、对话 | `references/03-narrative-worldbuilding.md` | （在 GDD 内嵌章节 + 对话表） |
| 公式、成长 / 掉落 / 经济、平衡校验 | `references/04-numerical-balance.md` | `templates/numerical-table.csv` |
| 代码结构、AI、物理、服务端接口 | `references/05-programming.md` | — |
| 画风定义、美术管线、资产命名 | `references/06-art-style.md` | `templates/asset-spec.md` |
| Shader、VFX、渲染与性能预算 | `references/07-technical-art.md` | — |
| BGM、音效、配音、音频实现 | `references/08-audio.md` | — |
| 测试计划、用例、Bug 分级、发布标准 | `references/09-qa-testing.md` | `templates/test-plan.md` |
| 上架、版本运营、数据指标、合规 | `references/10-release-ops.md` | — |
| 引擎 / Blender / 素材 MCP 怎么装、怎么调 | `references/mcp-tools.md` | — |
| 引用来源优先级与整合边界 | `references/source-priority.md` | — |

## 通用执行协议（任何场景都适用）

1. **先定约束再动手**：平台、引擎与版本、目标帧率、团队规模、交付截止。缺关键约束时用合理默认并在产出中注明假设，不要停下等待。
2. **先写验收标准再写内容**：每条设计 / 代码 / 数值结论都要能被 QA 或模拟验证。
3. **数据驱动**：数值、文本、敌人配置走配置表（CSV/XLSX/JSON），禁止把可调参数硬编码进玩法逻辑。
4. **先验证再规模化**：先做最小可玩切片（First Playable → Vertical Slice），通过检查清单后再复制生产。
5. **记录决策**：关键取舍写进产出文件的「决策记录」或 CHANGELOG 式段落（原因、替代方案、代价）。
6. **不编造**：查不到的 API、链接、版本写「未核实」并回溯官方文档；不复制第三方 Skill / MCP 的大段原文（见 `THIRD_PARTY_NOTICES.md` 的 R/A/I/X 档位）。

## MCP 速查（一引擎只装一个编辑器桥）

| 场景 | 首选 | 接入要点 |
|---|---|---|
| Unity | CoplayDev/unity-mcp | Unity Package Manager 安装后用 `hermes mcp add` 指向其本地入口；重启会话生效 |
| Godot 4.7+ | hi-godot/godot-ai | 编辑器插件 Configure 或 `hermes mcp add godot --command uvx --args godot-ai attach` |
| Godot <4.7 / 轻量 | Coding-Solo/godot-mcp | `npx -y @coding-solo/godot-mcp`，设 `GODOT_PATH` |
| Unreal | ChiR24 EngineWire | HTTP `http://127.0.0.1:3000/mcp` + capability token（勿外泄） |
| Blender ≥5.1 | Blender Lab 官方 blender_mcp | `uv` 运行官方仓库入口 |
| Blender <5.1 | ahujasid/mcp-for-blender | `uvx mcp-for-blender` |
| 素材生成 | artokun/comfyui-mcp | 需本地 ComfyUI :8188 |
| 数值（只读） | gamenumerics | `npx -y mcp-server-gamenumerics`，连通性未实测，先 `hermes mcp test` |

完整安装命令、安全底线（任意代码执行风险、token、采样开关）与失败排查见 `references/mcp-tools.md`。**本机未配置任何 MCP 时，Skill 仍须自包含可用**——MCP 是加速器，不是前提。

## 引擎选型速查

| 引擎 | 优先场景 | 主要代价 |
|---|---|---|
| Unity（C#） | 通用、移动端、多平台、快速原型 | 运行时 / 授权与包管理需留意 |
| Unreal（C++ / Blueprint） | 高端 3D、射击、大型世界 | 编译成本高、学习曲线陡 |
| Godot（GDScript / C#） | 2D 一流、轻量开源、快速迭代 | 控制台与 C# Web 导出受限（以官方文档为准） |

选型细节与决策树见 `references/00-overview.md`。二线引擎（Cocos、WebGL/HTML5、原生）只给选型指引，不展开。

## 目录

```
SKILL.md            本文件（枢纽）
README.md           给人的安装与使用说明
LICENSE / CHANGELOG.md / THIRD_PARTY_NOTICES.md
references/         00–10 岗位/阶段 + mcp-tools + source-priority（细节在此）
templates/          pitch-card / gdd / numerical-table.csv / task-breakdown / asset-spec / test-plan
examples/           最小示例项目（可运行白盒 demo + 设计文档，非完整游戏）
tools/              validate_skill.py（格式/引用/骨架/数值自检脚本）
```

## 版本

v0.2.0（2026-12-25）。SemVer；破坏性结构变更升 minor，内容修正升 patch。变更见 `CHANGELOG.md`，第三方来源增删同步 `THIRD_PARTY_NOTICES.md`。自检：`python3 tools/validate_skill.py .`（在 Skill 目录内运行）。
