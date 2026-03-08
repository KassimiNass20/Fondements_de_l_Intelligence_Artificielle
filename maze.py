import random
from typing import List, Tuple, Optional, Iterable, Set

Cell = str
Grid = List[List[Cell]]
Pos = Tuple[int, int]


def generate_maze(size: int = 16, seed: Optional[int] = None, open_prob: float = 0.25) -> Grid:
    """
    Génère un labyrinthe size x size.
    - Bords = murs '#'
    - Intérieur = murs '#' + quelques '.' aléatoires
    - Chemin garanti S -> G (on creuse d'abord un chemin)
    """
    if seed is not None:
        random.seed(seed)

    grid: Grid = [['#' for _ in range(size)] for _ in range(size)]

    start: Pos = (1, 1)
    goal: Pos = (size - 2, size - 2)

    # 1) Creuser un chemin garanti (droite / bas)
    r, c = start
    grid[r][c] = '.'
    while (r, c) != goal:
        moves: List[Pos] = []
        if c < goal[1]:
            moves.append((r, c + 1))  # droite
        if r < goal[0]:
            moves.append((r + 1, c))  # bas
        r, c = random.choice(moves)
        grid[r][c] = '.'

    # 2) Ouvrir quelques cases au hasard à l'intérieur (sans toucher aux bords)
    for i in range(1, size - 1):
        for j in range(1, size - 1):
            if grid[i][j] == '#' and random.random() < open_prob:
                grid[i][j] = '.'

    # 3) Placer S et G
    sr, sc = start
    gr, gc = goal
    grid[sr][sc] = 'S'
    grid[gr][gc] = 'G'

    return grid


def print_maze(grid: Grid) -> None:
    for row in grid:
        print(" ".join(row))


def quick_checks(grid: Grid, expected_size: int = 16) -> None:
    n = len(grid)
    assert n == expected_size, f"Taille lignes = {n}, attendu {expected_size}"
    assert all(len(row) == expected_size for row in grid), "Certaines lignes n'ont pas la bonne taille"

    # bords
    assert all(cell == '#' for cell in grid[0]), "Bord haut pas 100% #"
    assert all(cell == '#' for cell in grid[-1]), "Bord bas pas 100% #"
    assert all(row[0] == '#' for row in grid), "Bord gauche pas 100% #"
    assert all(row[-1] == '#' for row in grid), "Bord droit pas 100% #"

    flat = [c for row in grid for c in row]
    assert flat.count('S') == 1, "S doit apparaître 1 seule fois"
    assert flat.count('G') == 1, "G doit apparaître 1 seule fois"


def find_pos(grid: Grid, target: str) -> Optional[Pos]:
    for i, row in enumerate(grid):
        for j, v in enumerate(row):
            if v == target:
                return (i, j)
    return None


def neighbors(r: int, c: int) -> List[Pos]:
    # ordre: droite, bas, gauche, haut
    return [(r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)]


def overlay_exploration(grid: Grid, explored: Iterable[Pos]) -> Grid:
    """
    Copie du labyrinthe où toutes les cases explorées sont marquées 'p'.
    On ne remplace pas '#', 'S', 'G'.
    """
    explored_set: Set[Pos] = set(explored)
    new_grid = [row[:] for row in grid]
    for r, c in explored_set:
        if new_grid[r][c] == '.':
            new_grid[r][c] = 'p'
    return new_grid


def overlay_solution(grid: Grid, path: List[Pos]) -> Grid:
    """
    Copie du labyrinthe où le chemin solution est marqué '*'
    (sans toucher à S et G).
    """
    new_grid = [row[:] for row in grid]
    for (r, c) in path[1:-1]:
        if new_grid[r][c] == '.':
            new_grid[r][c] = '*'
    return new_grid


def validate_path(grid: Grid, path: List[Pos]) -> None:
    assert path is not None and len(path) >= 2, "Chemin vide"
    n = len(grid)

    sr, sc = path[0]
    gr, gc = path[-1]
    assert grid[sr][sc] == 'S', "Le chemin ne commence pas sur S"
    assert grid[gr][gc] == 'G', "Le chemin ne finit pas sur G"

    for (r, c) in path:
        assert 0 <= r < n and 0 <= c < n, "Case hors grille"
        assert grid[r][c] != '#', "Le chemin traverse un mur"

    for (r1, c1), (r2, c2) in zip(path, path[1:]):
        assert abs(r1 - r2) + abs(c1 - c2) == 1, "Saut ou diagonale détecté"


def format_path(path: List[Pos]) -> str:
    """
    Format exigé :
    S(1 , 1) -> (2 , 1) -> ... -> G(14 , 14)
    """
    parts = []
    for idx, (r, c) in enumerate(path):
        if idx == 0:
            parts.append(f"S({r} , {c})")
        elif idx == len(path) - 1:
            parts.append(f"G({r} , {c})")
        else:
            parts.append(f"({r} , {c})")
    return " -> ".join(parts)