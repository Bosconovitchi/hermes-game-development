# CHANGELOG

所有对本 Skill 的修改都必须有条目（日期、版本、变更、原因）。第三方来源增删同步更新 `THIRD_PARTY_NOTICES.md`。

## [0.2.0] — 2026-12-25

打包验证修订（验证任务 t_e5b14020）：v0.1.0 校验发现 5 个硬错误，全部修复并实测。

- 修复：`05-programming.md` 补「典型交付物」；`06-art-style.md`、`07-technical-art.md` 补「工作流程」标题（原内容为「美术管线」「性能预算方法」，改为 `## 工作流程` + `###` 子节）；`mcp-tools.md` 补「典型交付物」——现 13 篇 reference 八段骨架全部齐全。
- 修复：`CHANGELOG.md` 中目录引用 `examples/mini-2d-platformer/` 改为文件引用 `examples/mini-2d-platformer/README.md`。
- 新增：`tools/validate_skill.py`（零依赖自检：frontmatter、内部引用、八段骨架、数值表复算）。
- 新增：`examples/mini-2d-platformer/` 可运行白盒示例——`demo.py`（Python 标准库，`--selftest` 断言通关、`--play` 交互）、`pitch-card.md`、`gdd.md`、`level-1-layout.txt`、`jump-config.csv`；实测 16 步集齐 3/3 光核进出口，退出码 0。
- 实测：3 个场景均有可交付产出——2D 设计（立项卡 + 11 节 GDD + 白盒布局）、数值平衡（CSV + Python 模拟：Lv20=431.6、TTK 2、掉落 46.14%、30 天库存 212.5、升级 17 天）、Unity/Godot + TA（纯逻辑 C# dotnet 编译 8 断言通过；Unity 包装层与 GDScript 静态检查；TA 预算 8.0+8.0+0.6=16.6ms）。实测中发现并修正：消耗线性增速过高致库存为负、升级时长超目标（已调参）。
- 遗留（明确记录，未核实）：Unity/Godot/Blender/Unreal 编辑器环境未实测（本机无编辑器实例，`hermes mcp list` 为空）；HermesMarket 发布规范未核实，`homepage` 保持为空。发布任务 t_809ab31e 负责。

## [0.1.0] — 2026-12-25

首个可发布整合版（整合版 v0.1）。

- 新增：`SKILL.md` 枢纽（触发条件、路由表、总工作流、铁律、MCP 速查）。
- 新增：`references/` 13 篇——00 总览与引擎选型、01 制作人/项目管理、02 游戏设计、03 剧情世界观、04 数值平衡、05 程序、06 美术与画风、07 技术美术、08 音频、09 QA、10 发布运营、`mcp-tools`、`source-priority`。每篇固定骨架：职责 → 典型交付物 → 工作流程 → 模板/检查清单 → 常见坑 → 质量标准 → 协作接口 → 来源。
- 新增：`templates/` 6 件——立项卡、GDD、数值表 CSV、任务拆分、资产规格、测试计划。
- 新增：`THIRD_PARTY_NOTICES.md`（21 个调研候选的 R/A/I/X 整合登记）、`examples/mini-2d-platformer/README.md` 流程示例骨架。
- 来源：岗位知识底座（t_269e4324）、现有 Skill/MCP 调研（t_6b5da968，2026-12-25 快照）、需求与整合方案（t_70fa8553）。数值示例已用 Python 验算。
- 已知限制：MCP 接入命令未在真实引擎环境实测连通性（本机无编辑器实例）；HermesMarket 发布规范未核实——发布前须实测，不得虚构。
