"""``Maze`` facade with the same API as the class in ``notebooks/maze.ipynb``.

Phase 2 changes (the only ones):
  1. ``seed`` argument -> ``self.rng = np.random.RandomState(seed)``, shared by the
     terrain generator and the three search classes (issue #7).
  2. ``vis_maze`` accepts optional ``ax`` and ``save_path``.
  3. BFS / Dijkstra / A_Star are module-level classes (still reachable as
     ``Maze.BFS`` etc.).
"""
import numpy as np

from . import terrain
from .search import BFS, Dijkstra, A_Star
from .viz import vis_maze as _vis_maze


class Maze:
    BFS = BFS
    Dijkstra = Dijkstra
    A_Star = A_Star

    def __init__(self, x, y, threshold, blocks, seed=None):
        self.rng = np.random.RandomState(seed)
        self.threshold = threshold
        self.blocks = blocks
        self.x = x
        self.y = y
        self.maze, self.maze_mask = self.create_maze(x, y)
        self.solution = {}
        self.models = {
            'bfs': {'model': self.BFS(self.rng), 'color': 'r'},
            'dijkstra': {'model': self.Dijkstra(self.rng), 'color': 'cyan'},
            'a_star': {'model': self.A_Star(self.rng), 'color': 'magenta'}
        }

    def create_block(self, size=1):
        return terrain.create_block(self.rng, size)

    def get_prev_terrain(self, maze, sel_terrain, i, j):
        return terrain.get_prev_terrain(maze, sel_terrain, i, j)

    def create_maze(self, x, y):
        maze, maze_mask, self.start, self.end = terrain.create_maze(self.rng, x, y, self.blocks, self.x)
        return maze, maze_mask

    def solve_maze(self, method=['bfs']):
        for mthd in method:
            METHOD = self.models[mthd]['model']

            parent, start, end = METHOD.algorithm(self.maze)
            self.solution[mthd] = METHOD.get_path(parent, start, end)
            print(f'{mthd} solution: {len(self.solution[mthd])}')

        self.vis_maze(method=method)

    def vis_maze(self, method=['bfs'], ax=None, save_path=None):
        _vis_maze(self, method=method, ax=ax, save_path=save_path)
