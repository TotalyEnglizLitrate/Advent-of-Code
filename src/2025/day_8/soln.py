from pyrival.data_structures.DisjointSetUnion import DisjointSetUnion

from itertools import combinations
from math import prod, sqrt

from pickle import dump

type Point = tuple[int, int, int]
file = "input"
LIM = 1000 if file == "input" else 10 # test vs real input
data: list[Point] = [eval(x.strip()) for x in open(file).readlines()]

def get_set_sizes(dsu):
    # A dictionary to count sizes of unique sets
    sizes = {}

    for i in range(len(dsu.parent)):
        root = dsu.find(i)
        if root in sizes:
            sizes[root] += 1
        else:
            sizes[root] = 1

    return list(sizes.values())


def sqr(p: Point) -> Point:
    v = tuple(x * x for x in p)
    assert len(v) == 3
    return v


def distance(p1: Point, p2: Point) -> float:
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    dx, dy, dz = abs(x1 - x2), abs(y1 - y2), abs(z1 - z2)
    return sqrt(sum(sqr((dx, dy, dz))))


def solve(data):
    connected = DisjointSetUnion(len(data))
    to_connect = sorted(
        ((x, y) for x, y in combinations(range(len(data)), 2) if x != y),
        key=lambda pair: distance(data[pair[0]], data[pair[1]]),
    )
    p2 = 0
    joins = []
    for count, (x, y) in enumerate(to_connect):
        if count == LIM:
            p1 = prod(sorted(get_set_sizes(connected), reverse=True)[:3])
        if connected.find(x) == connected.find(y):
            continue
        connected.union(x, y)
        joins.append((x, y))
        p2 = data[x][0] * data[y][0]
    with open("joins.pkl", "wb") as f:
        dump(joins, f)
    print(p1, p2)


solve(data)
