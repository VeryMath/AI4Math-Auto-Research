import argparse
from itertools import permutations
import json


def cycle_counts(r, s):
    if not (2 <= r <= 5 and 2 <= s <= 5):
        raise ValueError("Each part must contain 2 to 5 vertices")
    count = 0
    first = None
    for order in permutations(range(1, r+s)):
        cycle = (0, *order, 0)
        if order[0] < order[-1] and all((i < r) != (j < r) for i, j in zip(cycle, cycle[1:])):
            count += 1
            if first is None:
                first = cycle
    return {"r": r, "s": s, "undirected_cycles": count, "first": first}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Count Hamilton cycles in small complete bipartite graphs")
    parser.add_argument("--bound", type=int, choices=range(2, 6), default=4)
    sizes = range(2, parser.parse_args().bound + 1)
    print(json.dumps([cycle_counts(r, s) for r in sizes for s in sizes], indent=2))
