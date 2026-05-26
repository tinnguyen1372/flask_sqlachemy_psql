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

**Answer: (b) only**

BFS uses a **pure FIFO queue**: all nodes at the same depth share identical priority, with **no numerical ordering** among them.

| Heuristic | f(n) | Mechanism | Like BFS? |
|-----------|------|-----------|-----------|
| (a) h₁ = C | g + C | Priority queue ordered **numerically by g** | **No** — that is UCS |
| **(b) h₂ = C − g** | **C** (constant) | Every node has the same f → **pure FIFO** | **Yes** |
| (c) h₃ = 2g | 3g | Priority queue ordered **numerically by g** | **No** — that is UCS |
| (d) h₄ = −2g | −g | Deepest-first (DFS-like) | **No** |

On a unit-cost graph, UCS and BFS may *expand in the same depth order*, but the **mechanisms differ**: BFS is FIFO; UCS is a min-priority queue on g. Only **h₂** replicates the FIFO mechanism.

---

## Q5 [1pt] — A* behaves like Uniform-Cost Search

**Answer: (a), (c)**

UCS uses a **priority queue ordered by g(n)**.

| Heuristic | f(n) | Mechanism | Like UCS? |
|-----------|------|-----------|-----------|
| **(a) h₁ = C** | g + C | Ordering by g (constant offset C cancels) | **Yes** |
| (b) h₂ = C − g | C (constant) | Pure FIFO = BFS | **No** |
| **(c) h₃ = 2g** | 3g | Ordering by g (strictly monotonic in g) | **Yes** |
| (d) h₄ = −2g | −g | Prefers deeper nodes | **No** |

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
