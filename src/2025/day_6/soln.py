import re
from math import prod
from time import perf_counter

pat = re.compile(r"( \d+)")

def transpose(data: list[list[str]]) -> list[list[str]]:
    return [list(row) for row in zip(*data)]


def part_1(data):
    data = [[int(x.strip()) for x in line[:-1]] + [line[-1]] for line in data]
    return sum(
            (sum(line[:-1]) if line[-1] == "+" else prod(line[:-1]))
            for line in data
        )

def part_2(data: list[list[str]]):
    for prob in data:
        # column wise number read
        nums = []
        for digit in range(DIGIT_COUNT):
            num_str = ""
            for x in prob[:-1]:
                if x[digit] != " ":
                    num_str += x[digit]
            nums.append(int(num_str or ("0" if prob[-1] == "+" else "1")))

        yield sum(nums) if prob[-1] == "+" else prod(nums)


def parse_input():
    with open(0) as f:
        raw_data = f.read().split("\n")

    if not raw_data[-1]:
        raw_data.pop()

    patterns = []
    max_cnt = 0
    count = 0
    for c in raw_data[-1]:
        if c in "+*":
            if count:
                patterns.append(fr"([ \d+*]{{{count}}})")
                max_cnt = max(max_cnt, count)
                count = 1
            else:
                count += 1
        else:
            count += 1
    pat = re.compile("".join(patterns) + fr"([ \d+*]{{{count}}})")
    max_cnt = max(max_cnt, count)
    DIGIT_COUNT = max_cnt - 1

    data = []
    for line in raw_data:
        match = pat.fullmatch(line)
        if not match:
            raise ValueError(f"Line does not match: {line}")
        data.append(list(match.groups()))
    data = transpose(data)
    data = [[x[:DIGIT_COUNT].ljust(DIGIT_COUNT) for x in line[:-1]] + [line[-1].strip()] for line in data]
    return data, DIGIT_COUNT


if __name__ == "__main__":
    start = perf_counter()
    data, DIGIT_COUNT = parse_input()
    print(f"Parsing took {perf_counter() - start:.6f} seconds")
    start = perf_counter()
    print(part_1(data))
    print(f"Part 1: {perf_counter() - start:.6f} seconds")
    start = perf_counter()
    print(sum(part_2(data)))
    print(f"Part 2: {perf_counter() - start:.6f} seconds")
