from abc import ABC, abstractmethod
from dataclasses import dataclass
import itertools
from typing import override

class Op(ABC):
    @abstractmethod
    def compute(self, val: int) -> int:
        raise NotImplementedError

@dataclass(frozen=True)
class Multiply(Op):
    val: int

    @override
    def compute(self, val: int) -> int:
        return self.val * val

@dataclass(frozen=True)
class Append(Op):
    val: int

    @override
    def compute(self, val: int) -> int:
        return val * 10 + self.val

@dataclass(frozen=True)
class Divide(Op):
    val: int

    @override
    def compute(self, val: int) -> int:
        return val // self.val

@dataclass(frozen=True)
class Replace(Op):
    src: str
    target: str

    @override
    def compute(self, val: int) -> int:
        return int(str(val).replace(self.src, self.target))

@dataclass(frozen=True)
class Octal(Op):
    ...

    @override
    def compute(self, val: int) -> int:
        return int(oct(val)[2:])

@dataclass(frozen=True)
class Backspace(Op):
    ...

    @override
    def compute(self, val: int) -> int:
        return val // 10

def process_data(data: str) -> list[Op]:
    out: list[Op] = []

    for op in data.replace("[", "").split("] "):
        if op.isnumeric():
            out.append(Append(int(op)))
        elif op.isalpha():
            if op == "oct":
                out.append(Octal())
            if op == "bksp":
                out.append(Backspace())
        elif op[0] == "*":
            out.append(Multiply(int(op[1])))
        elif op[0] == "/":
            out.append(Divide(int(op[1])))
        elif op[1] == "-":
            out.append(Replace(op[0], op[3]))
        else:
            raise ValueError("Unreachable")

    return out

def compute(ops: tuple[Op, ...], start: int = 0) -> int:
    for op in ops:
        n = op.compute(start)
        if n > 9999:
            continue
        start = n

    return start


def main():
    data = process_data(open("input").read().strip()[:-1])
    print(data)
    seen: set[int] = set((0,))
    for i in range(1, 4):
        for ops in itertools.product(data, repeat=i):
            seen.add(compute(ops))

    p1 = sum(seen)
    print(f"{p1=}")

    old_len = len(seen)
    while True:
        for num in list(seen):
            for op in data:
                seen.add(compute((op,), num))

        if old_len == len(seen):
            break

        old_len = len(seen)

    p2 = sum(seen)
    print(f"{p2=}")


if __name__ == "__main__":
    main()
