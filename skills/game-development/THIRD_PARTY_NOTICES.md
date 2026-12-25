# 第三方来源登记（THIRD_PARTY_NOTICES）

本 Skill 的原创文本与模板为 MIT 许可（见 `LICENSE`）。本文件登记所有外部来源的出处、许可与整合档位，依据 2026-12-25 调研快照（GitHub API、官方 MCP Registry、HermesMarket、SkillHub、本机盘点）。

**整合档位**：**R 直接引用**（只链接/给安装与调用方式，不复制内容）｜**A 改写整合**（理解后用本 Skill 结构重写要点，保留署名）｜**I 仅启发**（只借思路，全部原创表述）｜**X 排除**（不引用、不复述关键内容）。

**红线**：不复制任何 Skill / MCP 的大段原文、代码或素材；不把第三方 Skill 整体打包进本 Skill；MCP 章节只写「何时用、怎么装、怎么调、失败怎么办」。

## MCP / 外部 Skill（21 个候选）

| # | 名称 | 来源 | 许可 | 评分 | 档位 | 本 Skill 的处理 |
|---|---|---|---|---|---|---|
| 1 | CoplayDev/unity-mcp | https://github.com/CoplayDev/unity-mcp | MIT | 8.8 | R | Unity 首选桥，`mcp-tools.md` 只给接入指引 |
| 2 | IvanMurzak/Unity-MCP | https://github.com/IvanMurzak/Unity-MCP | Apache-2.0 | 8.5 | R | 多引擎备选（优先本地模式，云端需登录） |
| 3 | hi-godot/godot-ai | https://github.com/hi-godot/godot-ai | MIT | 8.7 | R | Godot 4.7+ 首选桥 |
| 4 | Coding-Solo/godot-mcp | https://github.com/Coding-Solo/godot-mcp | MIT | 7.0 | I | 仅保留调用说明（停更 8 个月，作低版本兜底） |
| 5 | tugcantopaloglu/godot-mcp | https://github.com/tugcantopaloglu/godot-mcp | MIT | 7.5 | I | 仅保留调用说明（与 #3 二选一，避免工具爆炸） |
| 6 | ChiR24/Unreal_mcp (EngineWire) | https://github.com/ChiR24/Unreal_mcp | MIT | 8.6 | R | Unreal 首选桥 |
| 7 | db-lyon/ue-mcp | https://github.com/db-lyon/ue-mcp | MIT | 7.8 | I | 仅保留调用说明（Niagara 能力可借鉴） |
| 8 | chongdashu/unreal-mcp | https://github.com/chongdashu/unreal-mcp | 未声明 | 4.5 | X | 停更 20 个月 + 无 LICENSE，禁止整合并发 |
| 9 | runreal/unreal-mcp | https://github.com/runreal/unreal-mcp | MIT | 5.0 | X | 停更，仅作「无插件」思路参考 |
| 10 | Blender Lab blender_mcp（官方） | https://projects.blender.org/lab/blender_mcp | GPL-3.0-or-later | 8.0 | R | Blender ≥5.1 首选（GPL 仅影响分发，本地调用无碍） |
| 11 | ahujasid/mcp-for-blender | https://github.com/ahujasid/mcp-for-blender | GPL-3.0 | 8.9 | R | Blender <5.1 或需结构化工具时首选 |
| 12 | gamedev-skills/awesome-gamedev-agent-skills | https://github.com/gamedev-skills/awesome-gamedev-agent-skills | Apache-2.0 | 8.6 | A | 改写整合：借鉴其 router 分流与引擎技能组织，按 Hermes 形态重写触发条件与 Windows 路径 |
| 13 | Donchitos/Claude-Code-Game-Studios | https://github.com/Donchitos/Claude-Code-Game-Studios | MIT | 7.9 | A | 改写整合：借鉴工作室分工与流水线流程，`.claude/` 结构转 Hermes 技能，不直接安装 |
| 14 | HermesMarket `game-dev` | https://hermesagent.com/marketplace/game-dev | MIT | 7.2 | R | Hermes 原生只读插件，与本 Skill 互补 |
| 15 | HermesMarket `gameforge` | https://hermesagent.com/marketplace/gameforge | MIT | 7.8 | R | Hermes 原生生成/实玩测试插件，注意子进程副作用需审批 |
| 16 | SkillHub `game-studio` | https://skillhub.cn/skills/user_5e9ef3eb/game-studio | 未声明 | 5.5（低置信） | I | 仅保留调用说明（与 #13 数字接近，疑似同源，未做内容 diff） |
| 17 | SkillHub `godot-dev-guide` | https://skillhub.cn/skills/clawhub_isonaei/godot-dev-guide | 未声明 | 6.0 | I | 仅保留调用说明（中文生态速查） |
| 18 | artokun/comfyui-mcp | https://github.com/artokun/comfyui-mcp | MIT | 8.2 | R | ComfyUI 素材生成基座 |
| 19 | Noamcelermajer Sprite Forge | https://github.com/Noamcelermajer/comfyui-text-to-sprite-mcp | MIT | 6.5（低置信） | I | 仅保留调用说明（小项目，先试用再升级） |
| 20 | gamenumerics | https://github.com/26048608982lp-ai/gamenumerics | MIT | 6.0（低置信） | A | 改写整合：公式/审计思路重写进 `04-numerical-balance.md`；连通性未实测 |
| 21 | TouchDesigner/TDMCP（官方） | https://github.com/TouchDesigner/TDMCP | 未声明 | 7.4 | I | 仅保留调用说明（仅实时视觉/VFX 项目启用） |

星标与提交日期为 2026-12-25 GitHub API 快照；低星新项目评分标「低置信」。#19/#20/#21 的实际连通性未在真实引擎环境实测（本机无 Unity/Unreal/Godot/Blender 编辑器实例），接入前须各跑一次 `hermes mcp test <name>`。

## 岗位知识底座与方案（内部上游产出）

| 来源 | 任务 | 许可/性质 | 档位 | 处理 |
|---|---|---|---|---|
| 岗位职责与工作流程知识库（339 行） | t_269e4324 | 本项目内部产出 | A | 改写整合为 references/ 下 01 至 10 号文件的骨架与要点，不逐字搬运 |
| 游戏开发 Skill 需求分析与整合方案 | t_70fa8553 | 本项目内部产出 | A | 目录、frontmatter、阶段与岗位模型按其锁定决策落地 |
| 现有 Skill/MCP 调研报告 + CSV 清单 | t_6b5da968 | 本项目内部产出（数据来自 GitHub/Market/SkillHub 公开页面） | A | 评分与决策改写进 `mcp-tools.md`，不复制原始报告 |

## 方法论与教材类来源（仅吸收通用方法，不复制原文）

- 岗位分类：GameDev Stack Exchange《What is the breakdown of jobs in game development?》；禅道文库 / GameRes《游策入门须知（二）》——I 档。
- 技术美术：ScreenSkills《Technical artist in the games industry》、Unity 官方 TA 认证资料——I 档（概念），API 以官方文档为准。
- 流水线与里程碑：Vancouver Film School《Game Development Pipeline》、GameDevProducer《What Is a Game Production Pipeline?》——I 档。
- 数值公式原理：通用教学示例（指数成长、暴击期望、至少一次概率、产消库存），本 Skill 用 Python 独立验算后重写——原创示例。

引擎与平台 API、行为、导出限制等事实，一律以 Unity Manual / Unreal Docs / Godot Docs / 商店开发者文档为准，未核实处标注「未核实」。
