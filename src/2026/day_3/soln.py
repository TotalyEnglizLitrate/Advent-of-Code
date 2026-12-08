from dataclasses import dataclass
from typing import override

data = [[x == "#" for x in line] for line in open("input").read().split('\n')]

@dataclass
class Point:
    x: int
    y: int

    def vertical(self, other: Point) -> int:
        return abs(self.x - other.x)

    def horizontal(self, other: Point) -> int:
        return abs(self.y - other.y)

    def get(self) -> int:
        if self.x >= 0 and self.y >= 0 and self.x < len(data) and self.y < len(data[self.x]):
            return data[self.x][self.y]
        return 0

    @override
    def __hash__(self) -> int:
        return (self.x * len(data[0])) + self.y

    @override
    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

def main():
    p1 = 0
    p2 = 0
    checked: set[frozenset[Point]] = set()
    for i in range(len(data)):
        for j, x in enumerate(data[i]):
            if x == 1:
                vertex = Point(i, j)
                for k in range(len(data)):
                    k_vertex = Point(k, j)
                    if k == i:
                        continue

                    if k_vertex.get():
                        dist = vertex.vertical(k_vertex)
                        l_vertex = Point(k, j + dist)
                        m_vertex = Point(i, j + dist)
                        n_vertex = Point(k, j - dist)
                        o_vertex = Point(i, j - dist)

                        sq_1 = frozenset((vertex, k_vertex, l_vertex, m_vertex))
                        sq_2 = frozenset((vertex, k_vertex, n_vertex, o_vertex)) 
                        if sq_1 not in checked and l_vertex.get() and m_vertex.get():
                            p1 += 1
                        if sq_2 not in checked and n_vertex.get() and o_vertex.get():
                            p1 += 1

                        checked |= {sq_1, sq_2}

                    for p in range(len(data[0])):
                        p_vertex = Point(k, p)
                        if p == j or not p_vertex.get():
                            continue

                        v_dist = p_vertex.x - vertex.x
                        h_dist = p_vertex.y - vertex.y

                        q_vertex = Point(vertex.x - h_dist, vertex.y + v_dist)
                        r_vertex = Point(p_vertex.x - h_dist, p_vertex.y + v_dist)
                        s_vertex = Point(vertex.x + h_dist, vertex.y - v_dist)
                        t_vertex = Point(p_vertex.x + h_dist, p_vertex.y - v_dist)

                        sq_3 = frozenset((vertex, p_vertex, q_vertex, r_vertex))
                        sq_4 = frozenset((vertex, p_vertex, s_vertex, t_vertex))

                        if sq_3 not in checked and q_vertex.get() and r_vertex.get():
                            p2 += 1
                        if sq_4 not in checked and s_vertex.get() and t_vertex.get():
                            p2 += 1

                        checked |= {sq_3, sq_4}

    p2 += p1
    print(f"{p1=}")
    print(f"{p2=}")

if __name__ == "__main__":
    main()
