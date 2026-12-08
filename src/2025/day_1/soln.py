def part_one(rots):
    pos = 50
    count = 0
    for n in rots:
        pos += n
        count += pos % 100 == 0
    return count


def part_two(rots):
    pos = 50
    count = 0
    for n in rots:
        is_zero = pos == 0
        passes, pos = divmod(pos + n, 100)
        count += abs(passes)
        if n < 0:
            count += (pos == 0) - is_zero
    return count


def main():
    data = [
        int(x.strip().replace("L", "-").replace("R", ""))
        for x in open(0).readlines()
    ]

    print(f"Part 1: {part_one(data)}")
    print(f"Part 2: {part_two(data)}")

if __name__ == "__main__":
    main()
