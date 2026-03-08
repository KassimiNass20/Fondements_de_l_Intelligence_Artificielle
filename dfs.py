from time import perf_counter
from typing import List, Tuple, Optional, Dict

from maze import Grid, Pos, find_pos, neighbors


def dfs(grid: Grid) -> Tuple[Optional[List[Pos]], List[Pos], int, float]:
    """
    DFS (pile LIFO).
    Ordre des voisins exigé : droite, bas, gauche, haut.
    Avec une pile, on empile en inverse pour visiter droite en premier.
    Retour: path, explored_order, explored_count, time_ms
    """
    start = find_pos(grid, 'S')
    goal = find_pos(grid, 'G')
    if start is None or goal is None:
        return None, [], 0, 0.0

    t0 = perf_counter()
    n = len(grid)

    stack = [start]
    parent: Dict[Pos, Optional[Pos]] = {start: None}
    explored_order: List[Pos] = []

    while stack:
        cur = stack.pop()
        explored_order.append(cur)

        if cur == goal:
            break

        r, c = cur

        # neighbors() = [droite, bas, gauche, haut]
        # pile LIFO => empiler en inverse : [haut, gauche, bas, droite]
        for nr, nc in reversed(neighbors(r, c)):
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] != '#':
                nxt = (nr, nc)
                if nxt not in parent:
                    parent[nxt] = cur
                    stack.append(nxt)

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