from collections import deque
from dataclasses import dataclass
from sys import stdin
from typing import Self

from pulp import LpProblem, LpVariable, lpSum, LpMinimize, PULP_CBC_CMD
from rich.progress import track

import re


@dataclass
class LightArray:
    target: tuple[bool, ...]
    buttons: tuple[tuple[int, ...], ...]
    joltages: tuple[int, ...]

    _re_pat_buttons = re.compile(r"\(((?:\d,?)+)\)")

    def from_input(input_str: str) -> Self:
        target_str, *buttons_str, joltages_str = input_str.strip().split(" ")
        target = tuple(light == "#" for light in target_str.strip("[]"))
        buttons = tuple(
            tuple(map(int, match.group(1).split(",")))
            for match in LightArray._re_pat_buttons.finditer(input_str)
        )
        joltages = tuple(map(int, joltages_str.strip("{}").split(",")))
        return LightArray(target, buttons, joltages)

    def solve_p1(self) -> int:
        initial_state = (False,) * len(self.target)
        target_state = self.target

        queue = deque([(initial_state, 0)])
        visited = {initial_state}

        while queue:
            current_state, presses = queue.popleft()

            if current_state == target_state:
                return presses

            for button in self.buttons:
                new_state = list(current_state)
                for index in button:
                    new_state[index] = not new_state[index]
                new_state_tuple = tuple(new_state)

                if new_state_tuple not in visited:
                    visited.add(new_state_tuple)
                    queue.append((new_state_tuple, presses + 1))

        return -1

    def solve_p2(self) -> int:
        print(self)
        prob = LpProblem("LightsOut", LpMinimize)

        x = [
            LpVariable(f"button_{i}", lowBound=0, cat="Integer")
            for i in range(len(self.buttons))
        ]

        prob += lpSum(x)

        for light_idx in range(len(self.target)):
            prob += (
                lpSum(
                    x[j] for j, button in enumerate(self.buttons) if light_idx in button
                )
                == self.joltages[light_idx]
            )

        prob.solve(PULP_CBC_CMD(msg=True))

        if prob.status == 1:
            return int(sum(var.varValue for var in x))
        return -1


if __name__ == "__main__":
    data = sorted(
        (LightArray.from_input(line) for line in stdin.read().strip().split("\n")),
        key=lambda la: len(la.buttons),
    )
    p1 = 0
    for lights in track(data):
        res = lights.solve_p1()
        if res == -1:
            raise ValueError("No solution found for part 1")
        p1 += res

    p2 = 0
    solns = []
    for lights in track(data):
        res = lights.solve_p2()
        if res == -1:
            raise ValueError("No solution found for part 2")
        solns.append(res)
        p2 += res

    print(p1, p2)
