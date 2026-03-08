import heapq
from time import perf_counter
from typing import List, Tuple, Optional, Dict

from maze import Grid, Pos, find_pos, neighbors


def manhattan(a: Pos, b: Pos) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid: Grid) -> Tuple[Optional[List[Pos]], List[Pos], int, float]:
    """
    A* avec heuristique Manhattan.
    Retour: path, explored_order, explored_count, time_ms
    """
    start = find_pos(grid, 'S')
    goal = find_pos(grid, 'G')
    if start is None or goal is None:
        return None, [], 0, 0.0

    t0 = perf_counter()
    n = len(grid)

    gscore: Dict[Pos, int] = {start: 0}
    parent: Dict[Pos, Optional[Pos]] = {start: None}
    explored_order: List[Pos] = []

    # heap: (f, g, tie, pos)
    heap: List[Tuple[int, int, int, Pos]] = []
    tie = 0
    heapq.heappush(heap, (manhattan(start, goal), 0, tie, start))

    while heap:
        f, g, _, cur = heapq.heappop(heap)

        # ignorer entrées périmées
        if g != gscore.get(cur, None):
            continue

        explored_order.append(cur)

        if cur == goal:
            break

        r, c = cur
        for nr, nc in neighbors(r, c):
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] != '#':
                nxt = (nr, nc)
                tentative_g = g + 1
                if tentative_g < gscore.get(nxt, 10**9):
                    gscore[nxt] = tentative_g
                    parent[nxt] = cur
                    tie += 1
                    heapq.heappush(heap, (tentative_g + manhattan(nxt, goal), tentative_g, tie, nxt))

    explored_count = len(explored_order)

    if goal not in parent:
        t1 = perf_counter()
        return None, explored_order, explored_count, (t1 - t0) * 1000.0

    path: List[Pos] = []
    node: Optional[Pos] = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    t1 = perf_counter()
    return path, explored_order, explored_count, (t1 - t0) * 1000.0