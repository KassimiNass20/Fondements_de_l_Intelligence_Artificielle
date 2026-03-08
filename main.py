from maze import (
    generate_maze, quick_checks, print_maze,
    overlay_exploration, overlay_solution,
    validate_path, format_path
)
from dfs import dfs
from bfs import bfs
from astar import astar


def run_one(name: str, algo_fn, maze):
    path, explored_order, explored_count, time_ms = algo_fn(maze)

    print("=" * 60)
    print(name)
    print("-" * 60)

    # 1) Exploration (p)
    print("Exploration :")
    print_maze(overlay_exploration(maze, explored_order))
    print()

    if path is None:
        print("❌ Aucun chemin trouvé")
        print("Statistiques :")
        print(f"- Nombre de noeuds explorés : {explored_count}")
        print(f"- Longueur du chemin trouvé : 0")
        print(f"- Temps d'exécution : {time_ms:.3f} ms")
        return (name, explored_count, 0, time_ms)

    # 2) Solution (*)
    validate_path(maze, path)
    print("Solution :")
    print_maze(overlay_solution(maze, path))
    print()

    # 3) Chemin (coordonnées)
    print("Chemin : " + format_path(path))
    print()

    # 4) Statistiques
    length = len(path) - 1
    print("Statistiques :")
    print(f"- Nombre de noeuds explorés : {explored_count}")
    print(f"- Longueur du chemin trouvé : {length}")
    print(f"- Temps d'exécution : {time_ms:.3f} ms")

    return (name, explored_count, length, time_ms)


def print_comparison(rows):
    print("\n" + "=" * 60)
    print("Tableau comparatif")
    print("Algorithme  Noeuds  Longueur  Temps (ms)")
    print("-" * 52)
    for name, nodes, length, t in rows:
        print(f"{name:<10} {nodes:>6} {length:>8} {t:>10.3f}")
    print("=" * 60)


if __name__ == "__main__":
    # Tu peux changer seed/open_prob pour tester d'autres labyrinthes
    maze = generate_maze(size=16, seed=42, open_prob=0.25)
    quick_checks(maze)

    rows = []
    rows.append(run_one("DFS", dfs, maze))
    print()
    rows.append(run_one("BFS", bfs, maze))
    print()
    rows.append(run_one("A*", astar, maze))

    print_comparison(rows)