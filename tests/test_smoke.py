"""Basic sanity checks on the current behavior (not on what it *should* be).

Paths are not required to end at the goal: an unreachable goal silently returning
a path is known behavior (issue #1).
"""
import math

import matplotlib
import numpy as np
import pytest

import gridplan
from gridplan.__main__ import main

matplotlib.use("Agg")

N, BLOCKS, SEED = 50, 8, 1
ALGOS = ["bfs", "dijkstra", "a_star"]


@pytest.fixture(scope="module")
def solved():
    maze = gridplan.Maze(N, N, 0.2, BLOCKS, seed=SEED)
    for key in ALGOS:
        model = maze.models[key]["model"]
        parent, start, end = model.algorithm(maze.maze)
        maze.solution[key] = model.get_path(parent, start, end)
    return maze


def is_neighbor(a, b):
    # Current rule in get_neighbors: floor(euclidean distance) == 1 (8-connected).
    return math.floor(math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)) == 1


@pytest.mark.parametrize("key", ALGOS)
def test_path_shape(solved, key):
    path = solved.solution[key]
    assert path[0] == solved.start
    for a, b in zip(path, path[1:]):
        assert is_neighbor(a, b), f"{a} -> {b} is not a neighbor step"
    assert all(solved.maze[cell] != 0 for cell in path)


def test_same_seed_same_maze_and_global_rng_untouched():
    np.random.seed(123)
    before = np.random.get_state()[1].copy()
    a = gridplan.Maze(N, N, 0.2, BLOCKS, seed=7)
    b = gridplan.Maze(N, N, 0.2, BLOCKS, seed=7)
    np.testing.assert_array_equal(a.maze, b.maze)
    assert a.end == b.end
    np.testing.assert_array_equal(np.random.get_state()[1], before)


def test_vis_maze_save_path(solved, tmp_path):
    out = tmp_path / "maze.png"
    solved.vis_maze(method=ALGOS, save_path=out)
    assert out.stat().st_size > 0


def test_cli_writes_figure(tmp_path, capsys):
    out = tmp_path / "fig.png"
    main(["--size", "30", "--seed", "0", "--out", str(out)])
    printed = capsys.readouterr().out
    for key in ALGOS:
        assert f"{key} solution:" in printed
    assert out.stat().st_size > 0
