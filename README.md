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

**Phase 1 — original exploratory notebook, published as-is.**

The notebook is a lab notebook, not production code. It contains scratch cells, an old
cell that raises a `TypeError` on purpose, and commented-out lines from earlier
experiments. All of this is preserved intentionally as a snapshot of the original
exploration. See [Known Issues](#known-issues) for a catalogued list of things to fix in
later phases.

## How to Run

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
which generates the terrain and plots the three solution paths.

## Roadmap

| Phase | Goal |
|-------|------|
| 2 | Extract to a `.py` package with a fixed random seed and smoke tests |
| 3 | Measure and fix the algorithms: accumulated cost, nodes expanded, wall-clock time |
| 4 | New terrain generator with 2D coherence |
| 5 | Interactive / animated visualization of the search process |

## Known Issues

The list below is catalogued from an initial review. Each item has an open question —
no fixes yet.

1. [[bug] Unreachable goal silently returns a path](ISSUE_1_URL)
2. [[enhancement] Comparison uses step count, not accumulated cost](ISSUE_2_URL)
3. [[question] Connectivity: is the grid 4- or 8-connected intentionally?](ISSUE_3_URL)
4. [[enhancement] A* heuristic is barely more informed than Dijkstra](ISSUE_4_URL)
5. [[performance] O(n²) neighbors search and O(n) BFS queue](ISSUE_5_URL)
6. [[refactor] Dijkstra and A* share near-identical code; helpers are tripled](ISSUE_6_URL)
7. [[reproducibility] No random seed; results cannot be reproduced](ISSUE_7_URL)
8. [[bug] Minor defects: create_block crash, negative goal cost, unused parameter, stale docstring](ISSUE_8_URL)
9. [[enhancement] Terrain generator lacks 2D coherence](ISSUE_9_URL)

## Authorship

Algorithms, terrain generator, and notebook written by Erick García.
Repository structure, README, and issues prepared with [Claude Code](https://claude.ai/code).

---

## Nota en español

Cuaderno de exploración escrito en 2024 mientras cursaba *Planning, Search, and
Reasoning Under Uncertainty* en la maestría (MSAI, UT Austin). No es una tarea; fue
hecho aparte para afianzar intuición sobre los algoritmos. Se publica tal cual, con los
hallazgos registrados como issues para trabajarlos en fases siguientes.
