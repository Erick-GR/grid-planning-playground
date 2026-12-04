"""The extracted package must behave exactly like the original notebook.

The reference ``Maze`` is loaded straight from ``notebooks/maze.ipynb`` (the cell
that defines ``class Maze``, plus the imports cell) and executed in an isolated
namespace. It uses the global ``np.random`` state, seeded with
``np.random.seed(s)``; the package uses ``np.random.RandomState(s)``.
"""
import hashlib
from pathlib import Path

import matplotlib
import nbformat
import numpy as np
import pytest

import gridplan

matplotlib.use("Agg")

NOTEBOOK = Path(__file__).resolve().parents[1] / "notebooks" / "maze.ipynb"
NOTEBOOK_SHA256 = "aae7c78f79dafcf31ea736162e878422640b0f602be1f50dfa70af3ddb5d4407"

SIZES = [30, 50, 80]  # create_block fails below 30 (issue #8, not fixed)
SEEDS = [0, 1, 2, 3, 4]
ALGOS = ["bfs", "dijkstra", "a_star"]


def blocks_for(n):
    return max(1, int(200 * (n / 250) ** 2))


@pytest.fixture(scope="module")
def NotebookMaze():
    nb = nbformat.read(NOTEBOOK, as_version=4)
    code = [c.source for c in nb.cells if c.cell_type == "code"]
    imports = next(src for src in code if "import numpy" in src)
    maze_cell = next(src for src in code if "class Maze" in src)
    ns = {"__name__": "notebook_maze"}
    exec(compile(imports, "<notebook:imports>", "exec"), ns)
    exec(compile(maze_cell, "<notebook:Maze>", "exec"), ns)
    return ns["Maze"]


def run_all(maze):
    paths = []
    for key in ALGOS:
        model = maze.models[key]["model"]
        parent, start, end = model.algorithm(maze.maze)
        paths.append(model.get_path(parent, start, end))
    return paths


def test_notebook_unchanged():
    assert hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest() == NOTEBOOK_SHA256


@pytest.mark.parametrize("seed", SEEDS)
@pytest.mark.parametrize("n", SIZES)
def test_identical_to_notebook(NotebookMaze, n, seed):
    b = blocks_for(n)

    np.random.seed(seed)
    ref = NotebookMaze(n, n, 0.2, b)
    ref_paths = run_all(ref)

    new = gridplan.Maze(n, n, 0.2, b, seed=seed)
    new_paths = run_all(new)

    np.testing.assert_array_equal(new.maze, ref.maze)
    np.testing.assert_array_equal(new.maze_mask, ref.maze_mask)
    assert new.start == ref.start
    assert new.end == ref.end
    for key, new_path, ref_path in zip(ALGOS, new_paths, ref_paths):
        assert new_path == ref_path, f"{key} path differs"
