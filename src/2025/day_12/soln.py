from dataclasses import dataclass
from typing import Self


@dataclass
class Present:
    area: int

    def from_input(input_lines: list[str]) -> list[Self]:
        presents = []
        while input_lines[0][1] == ":":
            area = 0
            input_lines.pop(0)
            while input_lines[0][1] != ":":
                line = input_lines.pop(0)
                print(line)
                area += line.count("#")
                if not input_lines[0].strip():
                    input_lines.pop(0)
                    break
            presents.append(Present(area))

        return presents


@dataclass
class Grid:
    length: int
    breadth: int
    present_count: list[int]

    def from_input(input_lines: list[str]) -> list[Self]:
        grids = []
        while input_lines:
            line = input_lines.pop(0)
            grid, present_count_str = line.split(":")
            present_count = [int(x) for x in present_count_str.strip().split(" ")]
            length, breadth = [int(x) for x in grid.split("x")]
            grids.append(Grid(length, breadth, present_count))

        return grids

    def check_area(self, presents: list[Present]) -> bool:
        total_area = self.length * self.breadth
        used_area = 0

        for count, present in zip(self.present_count, presents):
            used_area += count * present.area

        return used_area <= total_area


def part_1(input_lines: list[str]) -> int:
    presents = Present.from_input(input_lines)
    grids = Grid.from_input(input_lines)

    valid_grids = 0
    for grid in grids:
        if grid.check_area(presents):
            valid_grids += 1

    return valid_grids



if __name__ == "__main__":
    with open("input") as f:
        input_lines = [line.strip() for line in f.readlines()]

    result_part_1 = part_1(input_lines.copy())
    print(f"Part 1: {result_part_1}")
