#!/usr/bin/env python3
"""CS6601 Challenge Q1 - Knight search on infinite board."""
import math
import heapq
from collections import deque
from typing import Dict, List, Tuple

START = (0, 0)
GOAL = (0, 4)

KNIGHT_MOVES = [
    (2, 1), (2, -1), (-2, 1), (-2, -1),
    (1, 2), (1, -2), (-1, 2), (-1, -2),
]

# Cache optimal costs
_cost_cache: Dict[Tuple[Tuple[int, int], Tuple[int, int]], int] = {}


def phi_angle(from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> float:
    dx = to_pos[0] - from_pos[0]
    dy = to_pos[1] - from_pos[1]
    deg = math.degrees(math.atan2(dx, dy))
    return deg + 360.0 if deg < 0 else deg


def successors(pos: Tuple[int, int]) -> List[Tuple[int, int]]:
    x, y = pos
    return [(x + dx, y + dy) for dx, dy in KNIGHT_MOVES]


def optimal_cost(start: Tuple[int, int], goal: Tuple[int, int], limit: int = 20) -> int:
    key = (start, goal)
    if key in _cost_cache:
        return _cost_cache[key]
    if start == goal:
        _cost_cache[key] = 0
        return 0
    dist = {start: 0}
    q = deque([start])
    while q:
        p = q.popleft()
        d = dist[p]
        if d >= limit:
            continue
        for s in successors(p):
            if s == goal:
                _cost_cache[key] = d + 1
                return d + 1
            if s not in dist:
                dist[s] = d + 1
                q.append(s)
    _cost_cache[key] = -1
    return -1


def astar_search(heuristic: str, max_expansions: int = 5000) -> Tuple[int, List[Tuple[int, int]], List[Tuple]]:
    C = 2.0

    def h(pos: Tuple[int, int], g: int) -> float:
        if heuristic == "h1":
            return C
        if heuristic == "h2":
            return C - g
        if heuristic == "h3":
            return 2 * g
        if heuristic == "h4":
            return -2 * g
        raise ValueError(heuristic)

    fifo = 0
    heap = []
    heapq.heappush(heap, (h(START, 0), fifo, START, [START], 0))
    fifo += 1
    closed: Dict[Tuple[int, int], int] = {}
    expansions = []

    while heap and len(expansions) < max_expansions:
        f, _, pos, path, g = heapq.heappop(heap)
        if pos in closed and closed[pos] <= g:
            continue
        closed[pos] = g
        expansions.append((pos, g, h(pos, g), f))
        if pos == GOAL:
            return g, path, expansions
        succs = sorted(successors(pos), key=lambda s: phi_angle(pos, s))
        for s in succs:
            ng = g + 1
            if s not in closed or closed[s] > ng:
                nf = ng + h(s, ng)
                heapq.heappush(heap, (nf, fifo, s, path + [s], ng))
                fifo += 1
    return -1, [], expansions


def bfs_search() -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]]]:
    q = deque([(START, [START], 0)])
    visited = set()
    expansions = []
    while q:
        pos, path, g = q.popleft()
        if pos in visited:
            continue
        visited.add(pos)
        expansions.append((pos, g))
        if pos == GOAL:
            return g, path, expansions
        for s in sorted(successors(pos), key=lambda t: phi_angle(pos, t)):
            if s not in visited:
                q.append((s, path + [s], g + 1))
    return -1, [], expansions


def ucs_search() -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]]]:
    fifo = 0
    heap = [(0, fifo, START, [START], 0)]
    fifo += 1
    closed: Dict[Tuple[int, int], int] = {}
    expansions = []
    while heap:
        cost, _, pos, path, g = heapq.heappop(heap)
        if pos in closed and closed[pos] <= g:
            continue
        closed[pos] = g
        expansions.append((pos, g))
        if pos == GOAL:
            return g, path, expansions
        for s in sorted(successors(pos), key=lambda t: phi_angle(pos, t)):
            ng = g + 1
            if s not in closed or closed[s] > ng:
                heapq.heappush(heap, (ng, fifo, s, path + [s], ng))
                fifo += 1
    return -1, [], expansions


def landmark_h(pos: Tuple[int, int]) -> int:
    landmarks = [(0, 8), (8, 0), (0, -8), (-8, 0)]
    return min(
        optimal_cost(pos, L) + optimal_cost(L, GOAL)
        for L in landmarks
    )


def check_consistency(heuristic: str, max_g: int = 12) -> bool:
    C = 2.0
    dist_from_start = {START: 0}
    q = deque([START])
    while q:
        pos = q.popleft()
        g = dist_from_start[pos]
        if g >= max_g:
            continue
        for s in successors(pos):
            g2 = g + 1
            if s not in dist_from_start:
                dist_from_start[s] = g2
                q.append(s)
            if heuristic == "h1":
                hn, hs = C, C
            else:
                hn, hs = C - g, C - g2
            if hn > 1 + hs + 1e-9:
                print(f"  FAIL {pos}->{s}: h(n)={hn} > 1+h(n')={1+hs}")
                return False
    return True


def main():
    print("Q1 max branching:", max(len(successors(p)) for p in [(0, 0), (1, 0), (0, 1)]))
    print("Optimal cost:", optimal_cost(START, GOAL))
    print("Q7 landmark h(4,-2):", landmark_h((4, -2)))
    for L in [(0, 8), (8, 0), (0, -8), (-8, 0)]:
        print(f"  via {L}: {optimal_cost((4,-2), L)}+{optimal_cost(L, GOAL)}={optimal_cost((4,-2), L)+optimal_cost(L, GOAL)}")

    bfs_g, bfs_path, bfs_exp = bfs_search()
    ucs_g, ucs_path, ucs_exp = ucs_search()
    bfs_seq = [(p, g) for p, g in bfs_exp]
    ucs_seq = [(p, g) for p, g in ucs_exp]
    print(f"\nBFS: cost={bfs_g} path={bfs_path}")
    print(f"UCS: cost={ucs_g} path={ucs_path}")

    print("\n--- A* per heuristic ---")
    print("Note: same expansion order != same mechanism (BFS=FIFO, UCS=priority on g)")
    behaves_bfs = {"h2"}
    behaves_ucs = {"h1", "h3"}
    for h in ["h1", "h2", "h3", "h4"]:
        g, path, exp = astar_search(h)
        seq = [(p, xg) for p, xg, _, _ in exp]
        print(
            f"{h}: cost={g} optimal={g==2} "
            f"behaves_like_bfs={h in behaves_bfs} behaves_like_ucs={h in behaves_ucs} "
            f"exp_order_matches_bfs={seq == bfs_seq} expansions={len(exp)}"
        )

    print("\nQ6 consistency:")
    print("  h1:", check_consistency("h1"))
    print("  h2:", check_consistency("h2"))

    print("\nPhi check:", phi_angle((0, 1), (1, 3)), phi_angle((0, 1), (-1, -1)))


if __name__ == "__main__":
    main()
