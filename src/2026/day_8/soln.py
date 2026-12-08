from dataclasses import dataclass
from math import isqrt

OFFSET = 100_000_000_000_000


@dataclass(frozen=True)
class Password:
    seed: str

    def char_at(self, pos: int) -> str:
        while pos >= len(self.seed):
            i = (1 + isqrt(1 + 8 * (pos - len(self.seed)))) // 2
            start = len(self.seed) + i * (i - 1) // 2
            pos = 2 * (i - 1) - (pos - start)

        return self.seed[pos]

    def get(self, start: int, length: int) -> str:
        return "".join(self.char_at(pos) for pos in range(start, start + length))


def process_data(data: str) -> tuple[Password, int, int]:
    seed, start, length = (line.split()[-1] for line in data.strip().splitlines())
    return Password(seed), int(start) - 1, int(length)


def main():
    password, start, length = process_data(open("input").read())

    p1 = password.get(start, length)
    print(f"{p1=}")

    p2 = password.get(start + OFFSET, length)
    print(f"{p2=}")


if __name__ == "__main__":
    main()
