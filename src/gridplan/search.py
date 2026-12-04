"""BFS, Dijkstra and A_Star, moved verbatim from the classes nested in ``Maze``
in ``notebooks/maze.ipynb``.

The only change from the notebook is that ``np.random.shuffle`` goes through an
injected ``np.random.RandomState`` (``self.rng``), shared with the terrain
generator so the random stream is consumed in the original order.
"""
from queue import PriorityQueue

import numpy as np


class BFS:
    # def __init__(self):
    #     super.__init__(self.BFS)

    def __init__(self, rng):
        self.rng = rng

    def get_neighbors(self, maze, state):
        x_ind, y_ind = np.indices(maze.shape)
        # manhattan = np.abs(x_ind - state[0]) + np.abs(y_ind - state[1])
        distance = np.floor(np.sqrt(np.abs(x_ind - state[0])**2 + np.abs(y_ind - state[1])**2))
        locations = np.where(distance == 1)
        neighbors = list(zip(locations[0], locations[1]))
        self.rng.shuffle(neighbors)

        return neighbors

    def get_path(self, parent, start, end):
        solution = [end]
        while start not in solution:
            end = parent[end]
            solution.append(end)
        solution.reverse()
        return solution

    def algorithm(self, maze):
        u, v = np.where(maze == -1)
        u = u.item()
        v = v.item()
        start_state = (u, v)

        # Set frontier queue (FIFO)
        frontier = []
        frontier.append(start_state)
        # Parent node
        parent = {}
        parent[start_state] = None
        # Visited nodes
        visited = {}
        visited[start_state] = True

        while len(frontier) != 0:
            current = frontier.pop(0)
            if maze[current] == -2:
                print('GOAL!')
                break

            for next in self.get_neighbors(maze, current):
                if next not in visited and maze[next] != 0:
                    frontier.append(next)
                    visited[next] = True
                    parent[next] = current

        return parent, start_state, current


class Dijkstra:
    def __init__(self, rng):
        self.rng = rng

    def get_neighbors(self, maze, state):
        x_ind, y_ind = np.indices(maze.shape)
        # manhattan = np.abs(x_ind - state[0]) + np.abs(y_ind - state[1])
        distance = np.floor(np.sqrt(np.abs(x_ind - state[0])**2 + np.abs(y_ind - state[1])**2))
        locations = np.where(distance == 1)
        locations = list(zip(locations[0], locations[1]))
        neighbors = [(maze[f], f) for f in locations]

        self.rng.shuffle(neighbors)

        return neighbors

    def get_path(self, parent, start, end):
        solution = [end]
        while start not in solution:
            end = parent[end]
            solution.append(end)
        solution.reverse()
        return solution

    def algorithm(self, maze):
        u, v = np.where(maze == -1)
        u = u.item()
        v = v.item()
        start_state = (u, v)

        # Set PRIORITY queue
        frontier = PriorityQueue()
        frontier.put((0, start_state)) # cost of 0 in start of maze

        parent = {}
        parent[start_state] = None

        cost = {}
        cost[start_state] = 0

        while frontier.qsize() != 0:
            current = frontier.get()

            if maze[current[1]] == -2:
                print('GOAL!')
                break

            for next in self.get_neighbors(maze, current[1]):
                new_cost = cost[current[1]] + next[0]

                if maze[next[1]] != 0:
                    if next[1] not in cost or new_cost < cost[next[1]]:
                        cost[next[1]] = new_cost
                        frontier.put((new_cost, next[1]))
                        parent[next[1]] = current[1]

        return parent, start_state, current[1]


class A_Star:
    def __init__(self, rng):
        self.rng = rng

    def get_neighbors(self, maze, state):
        x_ind, y_ind = np.indices(maze.shape)
        # manhattan = np.abs(x_ind - state[0]) + np.abs(y_ind - state[1])
        distance = np.floor(np.sqrt(np.abs(x_ind - state[0])**2 + np.abs(y_ind - state[1])**2))
        locations = np.where(distance == 1)
        locations = list(zip(locations[0], locations[1]))
        neighbors = [(maze[f], f) for f in locations]

        self.rng.shuffle(neighbors)

        return neighbors

    def get_heuristic(self, state, goal):
        return np.sqrt((state[0] - goal[0])**2 + (state[1] - goal[1])**2)

    def get_path(self, parent, start, end):
        solution = [end]
        while start not in solution:
            end = parent[end]
            solution.append(end)
        solution.reverse()
        return solution

    def algorithm(self, maze):
        u, v = np.where(maze == -1)
        g_u, g_v = np.where(maze == -2)
        u = u.item()
        v = v.item()
        start_state = (u, v)

        # Set PRIORITY queue
        frontier = PriorityQueue()
        frontier.put((0, start_state)) # cost of 0 in start of maze

        parent = {}
        parent[start_state] = None

        cost = {}
        cost[start_state] = 0

        while frontier.qsize() != 0:
            current = frontier.get()

            if maze[current[1]] == -2:
                print('GOAL!')
                break

            for next in self.get_neighbors(maze, current[1]):
                new_cost = cost[current[1]] + next[0]

                if maze[next[1]] != 0:
                    if next[1] not in cost or new_cost < cost[next[1]]:
                        cost[next[1]] = new_cost
                        frontier.put((new_cost + self.get_heuristic(next[1], (g_u, g_v)), next[1]))
                        parent[next[1]] = current[1]

        return parent, start_state, current[1]
