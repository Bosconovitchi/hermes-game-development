# MCP 工具调用指南

> 骨架：职责 → 典型交付物 → 工作流程 → 模板/检查清单 → 常见坑 → 质量标准 → 协作接口 → 来源。
> 本篇**只给链接与调用指引，不复制任何 MCP/Skill 的源码或大段原文**。数据为 2026-12-25 调研快照；星标/提交日期使用前复核。

## 职责

告诉无上下文的 Agent：该用哪个 MCP、怎么在 Hermes 里接入、装不上时怎么办。**一引擎只装一个编辑器桥**——装两个同类 MCP 会互相抢占工具上下文。

## 典型交付物

- 本 Skill 的 MCP 接入记录：选定的唯一首选、引擎版本、`hermes mcp list` / `hermes mcp test` 结果。
- 每个 MCP 在 `THIRD_PARTY_NOTICES.md` 的登记行（许可、评分、档位）。
- 接入失败时的降级记录（无 MCP 模式继续工作的说明）。

## 前置知识（Hermes 原生 MCP）

- 配置写在 `~/.hermes/config.yaml` 的 `mcp_servers` 下（stdio 用 `command`+`args`，HTTP 用 `url`+`headers`）；工具注册为 `mcp_{服务器名}_{工具名}`。
- **改配置后必须重启 Hermes 会话**，无热加载。
- stdio 子进程只继承白名单环境变量（PATH/HOME 等），凭据须由宿主通过 `env:` 显式注入；`${VAR}` 占位符由宿主从环境解析。
- 对未受信任的 server 设 `sampling: {enabled: false}`。
- 校验：`hermes mcp list`（已配置）、`hermes mcp test <name>`（连通性探测）。
- 前置软件：npx 类需 Node.js，uvx 类需 uv；MCP SDK 未装时报 `MCP SDK not available`。

## 推荐组合（按引擎）

| 场景 | 首选 | 备选 | 接入要点 |
|---|---|---|---|
| Unity | CoplayDev/unity-mcp（MIT, 8.8） | IvanMurzak/Unity-MCP 本地模式（Apache-2.0, 8.5） | 先在 Unity Package Manager 安装其官方入口，再用 `hermes mcp add unity --command <uvx/npx 命令>` 指向本地入口（以该项目 README 为准）；云端模式默认需登录，优先本地 |
| Godot 4.7+ | hi-godot/godot-ai（MIT, 8.7） | Coding-Solo/godot-mcp（MIT, 7.0） | 编辑器插件 Configure，或 `hermes mcp add godot --command uvx --args godot-ai attach` |
| Godot <4.7 / 轻量 | Coding-Solo/godot-mcp（MIT, 7.0） | tugcantopaloglu/godot-mcp（MIT, 7.5） | `hermes mcp add godot --command npx --args -y @coding-solo/godot-mcp`，设 `GODOT_PATH` |
| Unreal | ChiR24 EngineWire（MIT, 8.6） | db-lyon/ue-mcp（MIT, 7.8） | HTTP：`hermes mcp add unreal --url http://127.0.0.1:3000/mcp` + capability token header（从项目 `Saved/MCP/capability-token` 取，勿写入报告/外泄） |
| Blender ≥5.1 | Blender Lab 官方 blender_mcp（GPL-3.0-or-later, 8.0） | ahujasid/mcp-for-blender（GPL-3.0, 8.9） | 官方版用 `uv` 运行官方仓库入口；社区版 `hermes mcp add blender --command uvx --args mcp-for-blender` |
| Blender <5.1 | ahujasid/mcp-for-blender（GPL-3.0, 8.9） | — | `uvx mcp-for-blender` |
| 素材生成 | artokun/comfyui-mcp（MIT, 8.2） | Sprite Forge（MIT, 6.5 低置信） | 需本地 ComfyUI :8188；`npx -y @artokun/comfyui-mcp`（以 README 为准） |
| 数值（只读） | gamenumerics（MIT, 6.0 低置信） | — | `hermes mcp add gamenumerics --command npx --args -y mcp-server-gamenumerics`；**连通性未实测，先 `hermes mcp test`** |
| 实时视觉 / VFX | TouchDesigner/TDMCP 官方（许可未声明, 7.4） | — | TouchDesigner 内拖入 `tdmcp.tox` 后按组件页生成安装命令 |

Hermes 原生插件（互补，不重叠）：

- `game-dev`（HermesMarket, MIT, 7.2）：只读 `game_dev_inspect`/`asset_audit`/`checklist` + 3 个技能，Godot 优先。安装：`hermes plugins install 123mikeyd/hermes-game-dev`（以 Market 页面为准）。只读，安全风险低。
- `gameforge`（HermesMarket, MIT, 7.8）：60 工具覆盖生成 + 实玩测试 + 导出。注意其 bpy/Chrome 子进程副作用需审批，启用前先 `hermes plugins doctor` 检查。

**暂不采用**：chongdashu/unreal-mcp（停更 20 个月 + 无 LICENSE）、runreal/unreal-mcp（停更）。**仅保留调用说明**（不深绑）：Coding-Solo、tugcantopaloglu、db-lyon、SkillHub 的 game-studio / godot-dev-guide、Sprite Forge、TDMCP。

## 工作流程（接入一个 MCP 的固定动作）

1. 在上表选定**唯一**首选；确认引擎版本在支持范围内（Godot 4.7+ 用 godot-ai，低版本用 Coding-Solo）。
2. 按该项目官方 README 完成编辑器侧安装（插件/包），再用 `hermes mcp add` 写 Hermes 配置——**不要凭本篇猜测其内部参数**，README 是准绳。
3. 重启 Hermes 会话 → `hermes mcp list` 确认已配置 → `hermes mcp test <name>` 探测连通性。
4. 首次使用先跑只读工具（列场景/查资源），确认连通后再执行写操作；涉及任意代码执行的工具只在自己信任的项目上启用。
5. 失败时按「常见坑」排查；仍失败则**降级为无 MCP 模式**继续工作（本 Skill 自包含），并在产出中记录「MCP 未连通」。

## 安全底线

- 引擎 MCP 普遍可执行任意 Python/C#/bpy 代码——只连接自己信任的项目，优先选带只读模式 / token 的实现（godot-ai、EngineWire、gamenumerics）。
- Token / API Key 不写进报告、评论或完成记录；用 `${VAR}` 占位符从 `.env` 解析。
- GPL 许可的 Blender MCP 只影响分发，本地调用无碍；本 Skill 只引用链接、不打包其代码。

## 模板 / 检查清单

接入后检查：

- [ ] 只装了一个同类编辑器桥？引擎版本在支持范围内？
- [ ] 已重启会话？`hermes mcp list` 与 `hermes mcp test <name>` 通过？
- [ ] 先跑只读工具验证，再执行写操作？token 未外泄？
- [ ] 未受信任 server 已设 `sampling: {enabled: false}`？

## 常见坑

- 改了 `config.yaml` 不重启就以为生效；stdio 子进程拿不到未用 `env:` 传入的 Key。
- 同时装多个 Godot/Unreal MCP，工具互相抢占上下文。
- 把调研快照的接入命令当官方文档——命令细节以各项目 README 为准，本篇只给方向。

## 质量标准

- 每个 MCP 在 `THIRD_PARTY_NOTICES.md` 有登记（许可、评分、档位）；接入失败有降级路径（无 MCP 模式），不阻塞主任务。

## 协作接口

- 与 `source-priority.md` 联动：档位与许可以登记为准；与各岗位章节联动：MCP 是加速器，检查清单与验收标准不因装了 MCP 而降低。

## 来源

现有 Skill/MCP 调研报告（t_6b5da968，2026-12-25 快照，21 个候选）；Hermes MCP 配置规范见 hermes-agent 技能的 native-mcp 参考文件（在该技能的 references/ 下，不属于本 Skill）。引擎连通性未在本机实测（无编辑器实例），接入前须逐个 `hermes mcp test`。
