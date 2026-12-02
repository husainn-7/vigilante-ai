import numpy as np

from core.config import CONFIG


class GridWorld:

    def __init__(
        self,
        width=CONFIG.GRID_WIDTH,
        height=CONFIG.GRID_HEIGHT,
        obstacle_density=CONFIG.OBSTACLE_DENSITY,
        seed=CONFIG.RANDOM_SEED
    ):
        if width <= 0 or height <= 0:
            raise ValueError("Grid dimensions must be positive.")

        if not 0 <= obstacle_density <= 1:
            raise ValueError("Density must be between 0 and 1.")

        self.width = width
        self.height = height
        self.obstacle_density = obstacle_density

        self.rng = np.random.default_rng(seed)

        self.grid = np.zeros(
            (height, width),
            dtype=np.int8
        )

        self.generate_obstacles()

    def generate_obstacles(self):

        mask = self.rng.random(
            (self.height, self.width)
        ) < self.obstacle_density

        self.grid.fill(CONFIG.EMPTY)
        self.grid[mask] = CONFIG.OBSTACLE

    def in_bounds(self, x, y):

        return (
            0 <= x < self.width
            and 0 <= y < self.height
        )

    def is_walkable(self, x, y):

        if not self.in_bounds(x, y):
            return False

        return self.grid[y, x] == CONFIG.EMPTY

    def get_neighbors(self, x, y):

        directions = [
            (0, -1),
            (0, 1),
            (-1, 0),
            (1, 0)
        ]

        neighbors = []

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if self.is_walkable(nx, ny):
                neighbors.append((nx, ny))

        return neighbors

    def get_statistics(self):

        obstacles = int(
            np.sum(self.grid == CONFIG.OBSTACLE)
        )

        total = self.width * self.height

        return {
            "width": self.width,
            "height": self.height,
            "total_cells": total,
            "obstacles": obstacles,
            "walkable_cells": total - obstacles,
            "obstacle_percentage": round(
                obstacles / total * 100, 2
            )
        }