# 示例：mini-2d-platformer（可运行白盒示例，非完整游戏）

> 目的：演示本 Skill 的流水线如何落到一个最小 2D 项目上，并提供**可直接运行**的白盒验证程序。
> 设定原创虚构，不含现成游戏 / IP 的名称、角色、台词与数值表。

## 设定

- 玩家操控一只会弹跳的「灯蛾」在废弃灯塔群间收集光核，核心循环：跳跃收集 → 回避巡逻守卫 → 抵达塔顶出口。
- 引擎：Godot 4.x（2D 一流、迭代快）；目标：60fps，移动端可玩。

## 快速运行（无引擎依赖，仅 Python 3 标准库）

```bash
python3 demo.py          # 自测模式：脚本化走位集齐 3 光核并进出口，断言通关
python3 demo.py --play   # 交互模式：W/A/S/D 移动，Q 退出
```

自测实测结果（2026-12-25）：16 步走完，拾取 3/3 光核，`WIN: 集齐光核，抵达出口`，退出码 0。
`demo.py` 是网格白盒近似（守卫每 2 步一格巡逻），**不是 Godot 工程**——引擎落地按 `gdd.md` 与 `05-programming.md` 实现。

## 文件映射（每一步对应 Skill 章节）

| 步骤 | Skill 来源 | 产出 |
|---|---|---|
| 立项 | `references/01-producer-project.md` | `pitch-card.md` 一页：受众（休闲玩家）、MVP（3 关、1 种守卫）、成功标准（试玩完成率 ≥80%） |
| GDD | `references/02-game-design.md` | `gdd.md`：跳跃手感、守卫巡逻、收集计数，11 节齐全 |
| 数值 | `references/04-numerical-balance.md` | `jump-config.csv`：跳跃高度/速度、守卫速度、光核目标数（配置表驱动） |
| 关卡 | `references/02-game-design.md` | `level-1-layout.txt`：12×8 白盒布局（`demo.py` 同一网格） |
| 代码 | `references/05-programming.md` | 守卫状态机（PATROL→CHASE→ATTACK）、固定物理步长、配置表驱动 |
| 美术 | `references/06-art-style.md` | Art Bible 要点见 `gdd.md` §7：手绘粗描边、暖灯黄+冷蓝夜空、负面清单「不做高饱和荧光」 |
| 技术美术 | `references/07-technical-art.md` | 帧时间预算 16.6ms、TileMap 批量、粒子上限（见 `gdd.md` §8） |
| 测试 | `references/09-qa-testing.md` | `demo.py --selftest` 断言通关；边界用例见 `gdd.md` 各系统「例外路径」 |

## 下一步（真实引擎落地）

1. 在 Godot 中按 `gdd.md` 实现守卫状态机最小切片并试玩记录。
2. 记录实测问题清单，回写本 Skill（CHANGELOG）。

> 本示例不含任何现成 IP 的设定、素材或数值。
