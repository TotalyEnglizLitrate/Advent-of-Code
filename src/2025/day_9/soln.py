from scipy.spatial import ConvexHull
from shapely.geometry import Polygon

from itertools import combinations

data = [eval(x) for x in open("input").read().strip().split("\n")]


def part_1(data):
    hull = ConvexHull(data)
    hull_points = [data[i] for i in hull.vertices]
    max_area = 0
    for i, j in combinations(hull_points, 2):
        area = (abs(i[0] - j[0]) + 1) * (abs(i[1] - j[1]) + 1)
        if area > max_area:
            max_area = area
    print(max_area)


def part_2(data):
    loop = Polygon(data)
    max_area = 0
    for i, j in combinations(data, 2):
        candidate = Polygon(((i[0], i[1]), (j[0], i[1]), (j[0], j[1]), (i[0], j[1])))
        if not loop.contains(candidate):
            continue
        area = (abs(i[0] - j[0]) + 1) * (abs(i[1] - j[1]) + 1)
        if area > max_area:
            max_area = area
    print(int(max_area))


part_1(data)
part_2(data)
