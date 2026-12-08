from collections import defaultdict, deque
import itertools

Graph = dict[int, set[int]]
Coord = tuple[int, int]

ANCHORS: dict[int, Coord] = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026


def process_data(data: str) -> Graph:
    graph: Graph = defaultdict(set)

    for line in data.strip().splitlines():
        node, conns = line.strip().split("-")
        for conn in map(int, conns.split(",")):
            graph[int(node)].add(conn)
            graph[conn].add(int(node))

    return graph


def distances_from(graph: Graph, start: int) -> dict[int, int]:
    dists = {start: 0}
    queue = deque([start])

    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dists:
                dists[v] = dists[u] + 1
                queue.append(v)

    return dists


def innermost(graph: Graph) -> list[int]:
    corners = [n for n, conns in graph.items() if len(conns) == 2]
    visited = set(corners)
    queue = deque(corners)
    last_layer: list[int] = []

    while queue:
        last_layer = list(queue)
        for _ in range(len(queue)):
            u = queue.popleft()
            for v in graph[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)

    return last_layer


def local_coordinates(graph: Graph) -> dict[int, Coord]:
    corners = [n for n, conns in graph.items() if len(conns) == 2]
    origin = corners[0]
    d0 = distances_from(graph, origin)
    side = min(d0[c] for c in corners if c != origin)
    x_corner, y_corner = (c for c in corners if d0[c] == side)
    dx, dy = distances_from(graph, x_corner), distances_from(graph, y_corner)

    return {
        n: ((d0[n] + d0[x_corner] - dx[n]) // 2, (d0[n] + d0[y_corner] - dy[n]) // 2)
        for n in graph
    }


def align(local: dict[int, Coord], anchors: dict[int, Coord]) -> dict[int, Coord]:
    first = next(iter(anchors))

    for swap, sx, sy in itertools.product((False, True), (1, -1), (1, -1)):

        def transform(p: Coord) -> Coord:
            x, y = p[::-1] if swap else p
            return sx * x, sy * y

        tx, ty = transform(local[first])
        ox, oy = anchors[first][0] - tx, anchors[first][1] - ty
        out = {
            n: (transform(p)[0] + ox, transform(p)[1] + oy) for n, p in local.items()
        }

        if all(out[n] == c for n, c in anchors.items()):
            return out

    raise ValueError("No orientation matches the anchors.")


def main():
    graph = process_data(open("input").read())

    (p1,) = innermost(graph)
    print(f"{p1=}")

    coords = align(local_coordinates(graph), ANCHORS)
    p2 = coords[TARGET]
    print(f"{p2=}")


if __name__ == "__main__":
    main()
