"""Terrain generation, moved verbatim from ``Maze`` in ``notebooks/maze.ipynb``.

The only change from the notebook is that every ``np.random.*`` call goes through
an injected ``np.random.RandomState`` (``rng``), consumed in the same order as the
original code, so ``RandomState(s)`` reproduces ``np.random.seed(s)`` exactly.
"""
import numpy as np


TERRAINS_PROBS = {
    10: {'prob': [0.1, 0.9], 'neighbors': [10, 20, 20]},
    20: {'prob': [0.4, 0.6], 'neighbors': [20, 30, 10]},
    30: {'prob': [0.4, 0.6], 'neighbors': [30, 40, 20]},
    40: {'prob': [0.3, 0.5], 'neighbors': [40, 50, 30]},
    50: {'prob': [0.45, 0.5], 'neighbors': [50, 40, 40]}
}


def create_block(rng, size=1):
    x_idx = np.arange(rng.randint(1, size))
    y_idx = np.arange(rng.randint(1, size))

    return np.zeros((x_idx.max()+1, y_idx.max()+1))


def get_prev_terrain(maze, sel_terrain, i, j):
    count = 0
    eqs = 0
    if i == 0:
        if maze[i, j-1] == sel_terrain:
            return 0.5
        else:
            return 1
    elif j == 0:
        if maze[i-1, j] == sel_terrain:
            return 0.5
        else:
            return 1
    else:
        if maze[i-1, j] == sel_terrain:
            eqs += 1
            count += 1
        else:

            count += 1
        if maze[i, j-1] == sel_terrain:
            eqs += 1
            count += 1
        else:
            count += 1

        return 1 # eqs/count


def create_maze(rng, x, y, blocks, size_x):
    '''
        0 - blocked
        1 - open
        S - start
        F - end

        Returns (maze, maze_mask, start, end). ``blocks`` and ``size_x`` are the
        notebook's ``self.blocks`` and ``self.x``.
    '''
    maze = np.ones((x, y))
    maze_mask = np.ones((x, y))

    # for i in range(x):
    #     for j in range(y):
    #         # if np.random.rand() > self.threshold:
    #         if maze[i, j] != -1 and maze[i, j] != -2 and maze[i, j] != 0:
    #             maze[i, j] = np.random.randint(self.x//2, self.x)
    #             maze_mask[i, j] = 1
    terrains_probs = TERRAINS_PROBS

    sel_terrain = rng.choice(list(terrains_probs.keys()))
    c_i, c_j = 0, 0
    while np.count_nonzero(maze == 1) > 0:
        if c_i == c_j:
            for i in range(c_i, x):
                if i == 0 and c_j == 0:
                    maze[i, c_j] = sel_terrain
                elif rng.rand() <= get_prev_terrain(maze, sel_terrain, i, c_j):
                    if rng.rand() > terrains_probs[sel_terrain]['prob'][1]:
                        sel_terrain = terrains_probs[sel_terrain]['neighbors'][1]
                        maze[i, c_j] = sel_terrain
                    elif rng.rand() < terrains_probs[sel_terrain]['prob'][0]:
                        sel_terrain = terrains_probs[sel_terrain]['neighbors'][-1]
                        maze[i, c_j] = sel_terrain
                    else:
                        maze[i, c_j] = sel_terrain
                else:
                    maze[i, c_j] = sel_terrain
            c_j += 1
        else:
            for j in range(c_j, y):
                if rng.rand() <= get_prev_terrain(maze, sel_terrain, c_i, j):
                    if rng.rand() > terrains_probs[sel_terrain]['prob'][1]:
                        sel_terrain = terrains_probs[sel_terrain]['neighbors'][1]
                        maze[c_i, j] = sel_terrain
                    elif rng.rand() < terrains_probs[sel_terrain]['prob'][0]:
                        sel_terrain = terrains_probs[sel_terrain]['neighbors'][-1]
                        maze[c_i, j] = sel_terrain
                    else:
                        maze[c_i, j] = sel_terrain
                else:
                    maze[c_i, j] = sel_terrain
            c_i += 1

    for _ in range(blocks):
        block = create_block(rng, rng.randint(2, size_x//10))
        x_idx = rng.randint(0, x-block.shape[0])
        y_idx = rng.randint(0, y-block.shape[1])
        maze[x_idx:x_idx+block.shape[0], y_idx:y_idx+block.shape[1]] = block
        maze_mask[x_idx:x_idx+block.shape[0], y_idx:y_idx+block.shape[1]] = block

    start = (x//2, 0)
    end = (rng.randint(0, x), rng.randint(0, y))
    maze[start] = -1
    maze[end] = -2
    maze_mask[start] = -1
    maze_mask[end] = -2

    return maze, maze_mask, start, end
