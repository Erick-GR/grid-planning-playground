# grid-planning-playground

A single Jupyter notebook that generates a weighted terrain map with obstacles and
visually compares three classic pathfinding algorithms — BFS, Dijkstra, and A* — using
numpy and matplotlib.

![BFS vs Dijkstra vs A* on a 250×250 terrain map](docs/maze_comparison.png)

## Context

Side project built in 2024 alongside the course *Planning, Search, and Reasoning Under
Uncertainty* (MSAI, UT Austin). **This is not a course assignment.** It was written
independently to get hands-on intuition for the algorithms while the theory was fresh.

## Status

**Phase 2 — code extracted into the `gridplan` package; behavior identical to the
original notebook (verified by equivalence tests).**

The logic of the notebook's `Maze` class now lives in `src/gridplan/`, copied as-is —
same algorithms, same known issues. The only changes are an injectable random seed
(`Maze(x, y, threshold, blocks, seed=None)`, issue #7), optional `ax` / `save_path`
arguments on `vis_maze`, and the nested search classes promoted to module level.
`tests/test_equivalence.py` loads the original class straight from the notebook and
checks that both produce exactly the same terrain, start/goal and paths for 15
size/seed combinations.

The notebook itself is kept unchanged as a lab notebook, not production code. It
contains scratch cells, an old cell that raises a `TypeError` because it predates the
current `Maze` signature, and commented-out lines from earlier experiments. All of this
is preserved intentionally as a snapshot of the original exploration. See
[Known Issues](#known-issues) for a catalogued list of things to fix in later phases.

## How to Run

### Package and CLI

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -e .            # or: pip install -e ".[dev]" to also run the tests
python -m gridplan --size 120 --seed 0 --out fig.png
```

The CLI prints the number of steps of each path (same as the notebook) and saves the
figure to `--out`, or opens a window if `--out` is omitted. Options: `--size N`
(default 120, must be ≥ 30), `--blocks B` (default: 200 scaled by area from 250×250),
`--seed S` (default 0), `--algos bfs dijkstra a_star` (default: all three).

To reproduce [issue #1](https://github.com/Erick-GR/grid-planning-playground/issues/1)
on the notebook's original 250×250 setup (takes ~1.5 min):

```bash
python -m gridplan --size 250 --seed 0
```

From Python:

```python
from gridplan import Maze

maze = Maze(120, 120, 0.2, 46, seed=0)
maze.solve_maze(method=["bfs", "dijkstra", "a_star"])
```

### Tests

```bash
pip install -e ".[dev]"
pytest
```

### Original notebook

`requirements.txt` is kept for running the notebook as it was:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
jupyter notebook notebooks/maze.ipynb
```

Run all cells in order. The main output is in the third cell (`maze = Maze(250, 250, ...)`),
which generates the terrain and plots the three solution paths. Consider that the aforementioned
cell takes close to one minunte and a half to run (30s per algorithm). Also, the last cell is 
failing, which is expected.

## Roadmap

| Phase | Goal | Status |
|-------|------|--------|
| 1 | Publish the original exploratory notebook as-is | ✅ Done |
| 2 | Extract to a `.py` package with a fixed random seed and smoke tests | ✅ Done |
| 3 | Measure and fix the algorithms: accumulated cost, nodes expanded, wall-clock time | Planned |
| 4 | New terrain generator with 2D coherence | Planned |
| 5 | Interactive / animated visualization of the search process | Planned |

## Known Issues

The list below is catalogued from an initial review. Each item has an open question.
Only #7 (random seed) is addressed, in Phase 2; the rest are reproduced faithfully by
the package and left for Phase 3 onwards.

1. [[bug] Unreachable goal silently returns a path](https://github.com/Erick-GR/grid-planning-playground/issues/1)
2. [[enhancement] Comparison uses step count, not accumulated cost](https://github.com/Erick-GR/grid-planning-playground/issues/2)
3. [[question] Connectivity: is the grid 4- or 8-connected intentionally?](https://github.com/Erick-GR/grid-planning-playground/issues/3)
4. [[enhancement] A* heuristic is barely more informed than Dijkstra](https://github.com/Erick-GR/grid-planning-playground/issues/4)
5. [[performance] O(n²) neighbors search and O(n) BFS queue](https://github.com/Erick-GR/grid-planning-playground/issues/5)
6. [[refactor] Dijkstra and A* share near-identical code; helpers are tripled](https://github.com/Erick-GR/grid-planning-playground/issues/6)
7. [[reproducibility] No random seed; results cannot be reproduced](https://github.com/Erick-GR/grid-planning-playground/issues/7)
8. [[bug] Minor defects: create_block crash, negative goal cost, unused parameter, stale docstring](https://github.com/Erick-GR/grid-planning-playground/issues/8)
9. [[enhancement] Terrain generator lacks 2D coherence](https://github.com/Erick-GR/grid-planning-playground/issues/9)

## Authorship

Algorithms, terrain generator, and notebook written by Erick García.
Repository structure, README, and issues prepared with [Claude Code](https://claude.ai/code).
The Phase 2 extraction into the `gridplan` package, the tests, and the CI were also done
with Claude Code; the algorithm and terrain logic is still Erick's original code.

---

## Nota en español

Cuaderno de exploración escrito en 2024 mientras cursaba *Planning, Search, and
Reasoning Under Uncertainty* en la maestría (MSAI, UT Austin). No es una tarea; fue
hecho aparte para afianzar intuición sobre los algoritmos. Se publica tal cual, con los
hallazgos registrados como issues para trabajarlos en fases siguientes.
