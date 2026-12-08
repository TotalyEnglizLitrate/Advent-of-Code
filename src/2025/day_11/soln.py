from functools import cache
from sys import stdin
from time import perf_counter

import networkx as nx


@cache
def count_valid_paths(src: str, dest: str, dac: bool = False, fft: bool = False) -> int:
    global graph
    if src == dest:
        return int(dac and fft)

    valid_paths_count = 0
    for neighbor in graph.successors(src):
        valid_paths_count += count_valid_paths(
            neighbor, dest, dac or (src == "dac"), fft or (src == "fft")
        )

    return valid_paths_count


if __name__ == "__main__":
    data = [x.split(":") for x in stdin.read().strip().split("\n")]
    data = [(x[0], x[1].split()) for x in data]
    graph = nx.DiGraph()
    for start, ends in data:
        for end in ends:
            graph.add_edge(start, end)

    start_time = perf_counter()
    count = count_valid_paths("you", "out", True, True)
    end_time = perf_counter()
    print("Part 1:", count)
    print(f"Time taken: {end_time - start_time:.6f} seconds")

    start_time = perf_counter()
    count = count_valid_paths("svr", "out")
    end_time = perf_counter()
    print("Part 2:", count)
    print(f"Time taken: {end_time - start_time:.6f} seconds")
