from time import perf_counter

def parse_input():
    _start = perf_counter()
    data = [x.strip() for x in open(0, "rb").readlines()]
    ranges = []
    nums = []
    build_ranges = True
    for line in data:
        if build_ranges:
            if line == b"":
                build_ranges = False
                continue
            start, end = line.split(b"-")
            ranges.append(range(int(start), int(end) + 1))
        else:
            nums.append(int(line))
    rng_sort = perf_counter()
    ranges.sort(key=lambda r: r.start)
    end_rng_sort = perf_counter()
    nums_sort = perf_counter()
    nums.sort()
    end_nums_sort = perf_counter()
    print(f"Sorted ranges in {end_rng_sort - rng_sort:.6f} seconds")
    print(f"Sorted nums in {end_nums_sort - nums_sort:.6f} seconds")
    print(f"Parsed input in {perf_counter() - _start:.6f} seconds")
    return ranges, nums


def part_1(ranges, nums):
    _start = perf_counter()
    sum = 0
    i = 0
    r = 0
    while i < len(nums) and r < len(ranges):
        n = nums[i]
        current_range = ranges[r]
        if n in current_range:
            sum += 1
            i += 1
        elif n < current_range.start:
            i += 1
        else:
            r += 1

    print(f"Part 1: {perf_counter() - _start:.6f} seconds")
    print(f"Part 1: {sum}")


def part_2(ranges: list[range]):
    start = perf_counter()
    sum = 0
    ranges_iter = iter(ranges)
    current = next(ranges_iter)
    for r in ranges_iter:
        if r.start > current.stop:
            sum += len(current)
            current = r
        elif r.start > current.start:
            current = range(current.start, max(current.stop, r.stop))
        elif r.stop > current.stop:
            current = r
        else:
            current = range(r.start, current.stop)
    sum += len(current)

    print(f"Part 2: {perf_counter() - start:.6f} seconds")
    print(f"Part 2: {sum}")


if __name__ == "__main__":
    ranges, nums = parse_input()
    part_1(ranges, nums)
    part_2(ranges)
