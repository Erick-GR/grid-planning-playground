"""Command-line entry point: ``python -m gridplan``.

Runs the same flow as ``Maze.solve_maze`` (prints the step count per algorithm,
exactly as the notebook does) and then shows the figure, or saves it with --out.
"""
import argparse

ALGOS = ['bfs', 'dijkstra', 'a_star']


def default_blocks(size):
    # The notebook uses 200 blocks on a 250x250 map; scale by area.
    return max(1, int(200 * (size / 250) ** 2))


def build_parser():
    p = argparse.ArgumentParser(prog='python -m gridplan', description=__doc__.splitlines()[0])
    p.add_argument('--size', type=int, default=120, help='map side N (N x N), default 120; must be >= 30')
    p.add_argument('--blocks', type=int, default=None, help='number of obstacle blocks (default: 200 scaled by area from 250x250)')
    p.add_argument('--seed', type=int, default=0, help='random seed (default 0)')
    p.add_argument('--algos', nargs='+', choices=ALGOS, default=ALGOS, help='algorithms to run (default: all)')
    p.add_argument('--out', default=None, help='save the figure to this path instead of showing it')
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    blocks = args.blocks if args.blocks is not None else default_blocks(args.size)

    if args.out is not None:
        import matplotlib
        matplotlib.use('Agg')

    from .maze import Maze

    maze = Maze(args.size, args.size, 0.2, blocks, seed=args.seed)

    # Same loop as Maze.solve_maze, without its built-in plt.show().
    for mthd in args.algos:
        METHOD = maze.models[mthd]['model']

        parent, start, end = METHOD.algorithm(maze.maze)
        maze.solution[mthd] = METHOD.get_path(parent, start, end)
        print(f'{mthd} solution: {len(maze.solution[mthd])}')

    maze.vis_maze(method=args.algos, save_path=args.out)
    if args.out is not None:
        print(f'figure saved to {args.out}')


if __name__ == '__main__':
    main()
