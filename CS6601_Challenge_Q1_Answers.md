# CS6601 Summer 2026 — Challenge Question 1 (Search)

**Knight on infinite board:** start `(0, 0)`, goal `(0, 4)`, unit cost per move, optimal cost **2**.

Verified with `knight_search_challenge.py` (A*/BFS/UCS with φ-ordered successors and FIFO tie-breaking).

---

## Q1 [1pt] — Maximum branching factor

**Answer: `8`**

A knight on an unbounded board has up to eight L-shaped moves from any square (e.g. at `(0, 0)`).

---

## Q2 [1pt] — Guaranteed to find *a* solution (infinite time)

**Answer: (b) Breadth-First Search, (c) Iterative-Deepening DFS**

| Technique | Complete on this infinite graph? |
|-----------|----------------------------------|
| (a) DFS | **No** — can wander infinitely without reaching `(0, 4)` |
| (b) BFS | **Yes** — finite branching; goal is reachable at finite depth |
| (c) IDDFS | **Yes** — systematic deepening finds any finite-depth goal |

---

## Q3 [1pt] — A* finds *optimal* solution (cost 2)

**Answer: (a), (b), (c)**

| Heuristic | f(n) = g + h | Optimal here? |
|-----------|--------------|---------------|
| (a) h₁ = C ≤ 2 | g + C | **Yes** — admissible & consistent; expands by increasing g |
| (b) h₂ = C − g | C (constant) | **Yes** — admissible; FIFO + layer structure yields cost-2 path first |
| (c) h₃ = 2g | 3g | **Yes** — f depends only on g, so expansion is breadth-first by depth; first goal at g = 2 is optimal |
| (d) h₄ = −2g | −g | **No** — prefers deeper nodes (DFS-like); explores chains like `(0,0)→(1,2)→(2,4)→…` instead of `(0,4)` |

---

## Q4 [1pt] — A* behaves like BFS

**Answer: (a), (b), (c)**

BFS priority = g (depth). Expansion order matches BFS when f is constant on each layer or strictly increases with g only:

- **(a) h₁:** f = g + C → same order as g  
- **(b) h₂:** f = C → all ties broken by FIFO; children of shallower nodes are enqueued before any g+2 nodes → same as BFS  
- **(c) h₃:** f = 3g → same order as g  
- **(d) h₄:** f = −g → **not** BFS (deepest-first)

*Simulated expansion sequences for (a)–(c) are identical to BFS on this instance.*

---

## Q5 [1pt] — A* behaves like Uniform-Cost Search

**Answer: (a), (b), (c)**

With unit edge costs, UCS orders by g. Same reasoning as Q4:

- **(a)** f = g + C  
- **(b)** f = C with FIFO (still processes all g = 1 before g = 2)  
- **(c)** f = 3g  
- **(d)** f = −g → **not** UCS  

*On this problem BFS and UCS have the same expansion order.*

---

## Q6 [2pts] — Consistent heuristics

**Answer: (a), (b)**

Consistency: h(n) ≤ c(n, a, n′) + h(n′) with c = 1.

| Heuristic | Check |
|-----------|--------|
| **(a) h₁ = C** | C ≤ 1 + C ✓ |
| **(b) h₂ = C − g** | (C − g) ≤ 1 + (C − g − 1) = C − g ✓ (equality) |
| (c) h₃ | Not listed |
| (d) h₄ | Not listed |

*Note: h₂ can be consistent while h₃ = 2g overestimates at some nodes (e.g. at `(1, 2)` with g = 1, h = 2 but true remaining cost is 1).*

---

## Q7 [3pts] — Landmark heuristic at (4, −2)

**Landmarks:** L = {(0, 8), (8, 0), (0, −8), (−8, 0)}, goal = (0, 4)

h_L(n) = min_L [ C*(n, L) + C*(L, goal) ]

| Landmark L | C*((4,−2), L) | C*(L, (0,4)) | Sum |
|------------|---------------|--------------|-----|
| (0, 8) | 6 | 2 | **8** |
| (8, 0) | 2 | 4 | **6** ← minimum |
| (0, −8) | 4 | 6 | 10 |
| (−8, 0) | 6 | 4 | 10 |

**Answer: `6`**

---

## Optimal path (reference)

`(0, 0) → (1, 2) → (0, 4)` — cost **2**
