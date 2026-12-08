from functools import cache

LINE_LEN = 135
ADJ_OFFSETS = (
    -1,
    1,
    LINE_LEN,
    -LINE_LEN,
    LINE_LEN - 1,
    LINE_LEN + 1,
    -LINE_LEN - 1,
    -LINE_LEN + 1,
)

data = [c == "@" for x in open("input").read().strip().split("\n") for c in x]

@cache
def check_adj(x):
    return (
        sum(
            data[x + offset]
            for offset in ADJ_OFFSETS
            if 0 <= x + offset < len(data)
            and abs(x // LINE_LEN - (x + offset) // LINE_LEN) < 2
        )
        < 4
    )


def main():
    sum = 0
    for idx, x in enumerate(data):
        if x and check_adj(idx):
            sum += 1
    print(f"p1: {sum}")

    sum = 0
    deleted = True
    while deleted:
        deleted = False
        for idx, x in enumerate(data):
            if x and check_adj(idx):
                sum += 1
                data[idx] = False
                deleted = True

    print(f"p2: {sum}")


if __name__ == "__main__":
    main()
