"""``vis_maze``, moved verbatim from ``Maze`` in ``notebooks/maze.ipynb``.

Added (Phase 2): optional ``ax`` and ``save_path``. With both left as ``None``
it behaves exactly as the notebook (new figure + ``plt.show()``).
"""
import matplotlib.pyplot as plt


def vis_maze(maze, method=['bfs'], ax=None, save_path=None):
    show = ax is None and save_path is None
    if ax is None:
        fig, ax = plt.subplots()
    else:
        fig = ax.figure
    ax.imshow(maze.maze_mask, cmap='Greys')
    ax.imshow(maze.maze, cmap='viridis', alpha=0.5)
    # ax.imshow(self.maze, cmap='viridis', alpha=0.5)
    for mtdh in method:
        ax.plot([i[1] for i in maze.solution[mtdh]], [i[0] for i in maze.solution[mtdh]], maze.models[mtdh]['color'], label=mtdh)
    ax.set_aspect('equal')
    ax.legend()
    ax.plot(maze.start[1], maze.start[0], 'go', markersize=2)
    ax.plot(maze.end[1], maze.end[0], 'bo', markersize=2)

    if save_path is not None:
        fig.savefig(save_path)
        plt.close(fig)
    if show:
        plt.show()
