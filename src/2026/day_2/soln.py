from collections import Counter
from collections.abc import Iterator
from typing import override


data = open("input").read().strip()
SEQUENCE = "roygbv"
INDEX_MAP: dict[str, int] = {c: i for i, c in enumerate(SEQUENCE)}

class RainbowIterator(Iterator[int]):
    def __init__(self, program: str) -> None:
        self.pos: int = 0
        self.program: Iterator[str] = iter(program)


    @override
    def __next__(self) -> int:
        goto = INDEX_MAP[next(self.program)]
        ret = RainbowIterator.distance(self.pos, goto)
        self.pos = goto
        return ret

    @classmethod
    def distance(cls, pos: int, goto: int) -> int:
        if goto > pos:
            return goto - pos
        else:
            return len(SEQUENCE) - pos + goto


def main():
    p1 = sum(RainbowIterator(data))
    print(f"{p1=}")
    counts = Counter(data)
    prev_colour = colour = "r"
    p2 = 0
    while counts:
        p2 += RainbowIterator.distance(INDEX_MAP[prev_colour], INDEX_MAP[colour]) + 6 * (counts[colour] - 1)
        _ = counts.pop(colour)
        prev_colour = colour
        while counts and colour not in counts:
            colour = SEQUENCE[(INDEX_MAP[colour] - 1) % len(SEQUENCE)]

    print(f"{p2=}")

if __name__ == "__main__":
    main()
