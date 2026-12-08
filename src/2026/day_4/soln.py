import math
import re

data = open("input").read().strip().split("\n")
p2_data = "".join(data)

TOKEN = re.compile(r"\d+\.|.")  # a "count." chunk, or any single char


def process(pat: str) -> str:
    out: list[str] = []
    count = 0
    for x in pat:
        if x == "?":
            out.append(f"{count}.")
            count += 1
        else:
            out.append(x)
    return "".join(out)


def tokenize(s: str) -> list[str]:
    return TOKEN.findall(s)


def tile(prefix: str, n: int) -> list[str]:
    toks = tokenize(process(prefix))
    return (toks * math.ceil(n / len(toks)))[:n]


def is_counter(tok: str) -> bool:
    return tok.endswith(".") and tok[0].isdigit()


def match(a: list[str], b: str) -> bool:
    map: dict[str, str] = {}
    for x, y in zip(a, b):
        if x != y and y != "?":
            if is_counter(x):
                if map.get(x, y) != y:
                    return False
                map[x] = y
            else:
                return False
    return True


def main():
    cost = 0
    for pat in data:
        for r in range(1, len(pat) + 1):
            if match(tile(pat[:r], len(pat)), pat):
                cost += r
                break
    print(cost, flush=True)

    cost = 0
    for r in range(1, len(p2_data) + 1):
        if match(tile(p2_data[:r], len(p2_data)), p2_data):
            cost += r
            break
    print(cost, len(p2_data))


if __name__ == "__main__":
    main()
