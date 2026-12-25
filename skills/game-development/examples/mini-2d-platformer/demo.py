#!/usr/bin/env python3
"""mini-2d-platformer 可运行示例（仅 Python 标准库，无引擎依赖）。

网格平台跳跃演示：收集光核、回避巡逻守卫、集齐后抵达出口。
默认 --selftest：脚本化走位确定性验算；--play：从 stdin 读 WASD 交互游玩。
守卫在第 4 行 x=5..8 间巡逻（每 2 步移动一格）；同格即回出生点，已收集光核保留。
本 demo 是白盒流程示例，不是 Godot 工程；引擎落地见同目录设计文档。
"""
import sys

GRID = [
    "############",
    "#P..C......#",
    "#..........#",
    "####.####.##",
    "#.....G....#",
    "#..C....C..#",
    "########E###",
    "############",
]
TARGET_CORES = 3
SCRIPT = "RRRDDDDLLRRRRRRD"  # 右x3 下x4 左x2 右x6 下x1：集齐 3 光核后下行进出口

class Game:
    def __init__(self):
        self.walls, self.cores = set(), set()
        self.spawn = self.exit_pos = self.guard = None
        for y, row in enumerate(GRID):
            for x, ch in enumerate(row):
                if ch == "#": self.walls.add((x, y))
                elif ch == "P": self.spawn = (x, y)
                elif ch == "E": self.exit_pos = (x, y)
                elif ch == "G": self.guard = (x, y)
                elif ch == "C": self.cores.add((x, y))
        self.player, self.collected = self.spawn, set()
        self.guard_dir, self.tick = 1, 0

    def step(self, move):
        events = []
        self.tick += 1
        nx, ny = self.player
        if move == "R": nx += 1
        elif move == "L": nx -= 1
        elif move == "U": ny -= 1
        elif move == "D": ny += 1
        if (nx, ny) not in self.walls:
            self.player = (nx, ny)
        if self.tick % 2 == 1:  # 守卫巡逻：x=5..8 往返
            gx, gy = self.guard
            gx += self.guard_dir
            if gx >= 8: self.guard_dir = -1
            elif gx <= 5: self.guard_dir = 1
            self.guard = (gx, gy)
        if self.player in self.cores:
            self.cores.discard(self.player)
            self.collected.add(self.player)
            events.append(f"拾取光核 共 {len(self.collected)}/{TARGET_CORES}")
        if self.player == self.guard:
            self.player = self.spawn
            events.append("触碰守卫 -> 回出生点（已收集保留）")
        if self.player == self.exit_pos:
            events.append("WIN: 集齐光核，抵达出口" if len(self.collected) >= TARGET_CORES
                          else f"出口未开启：还需 {TARGET_CORES - len(self.collected)} 个光核")
        return events

def main():
    game = Game()
    if "--play" in sys.argv:
        print("交互模式：W/A/S/D 移动，Q 退出。目标：集齐 3 个光核后进入 E。")
        moves = iter(lambda: (input("> ").strip().upper()[:1] or "Q"), "Q")
        mapping = {"W": "U", "S": "D", "A": "L", "D": "R"}
    else:
        moves, mapping = iter(SCRIPT), {}
    for raw in moves:
        if raw == "Q": break
        move = mapping.get(raw, raw)
        if move not in "UDLR": continue
        events = game.step(move)
        print(f"#{game.tick} {move} -> 玩家 {game.player} 守卫 {game.guard} 光核 {len(game.collected)}/{TARGET_CORES}"
              + (f" | {'；'.join(events)}" if events else ""))
        if any(e.startswith("WIN") for e in events):
            print("自测通过：脚本化走位集齐光核并抵达出口。" if "--play" not in sys.argv else "通关！")
            return 0
    print("自测失败：脚本走完未通关" if "--play" not in sys.argv else "", file=sys.stderr)
    return 1 if "--play" not in sys.argv else 0

if __name__ == "__main__":
    sys.exit(main())
