from environment.grid_world import GridWorld
from pathfinding.search import PathfindingEngine


class RLEnvironment:

    ACTIONS = {
        0: (0, -1),
        1: (0, 1),
        2: (-1, 0),
        3: (1, 0)
    }

    def __init__(self, seed=42):

        self.world = GridWorld(
            width=10,
            height=10,
            obstacle_density=0.15,
            seed=seed
        )

        self.start = (0, 0)
        self.goal = (9, 9)

        self.world.grid[0, 0] = 0
        self.world.grid[9, 9] = 0

        result = PathfindingEngine.search(
            self.world,
            self.start,
            self.goal
        )

        if not result["success"]:
            raise RuntimeError("Training goal unreachable.")

        self.optimal_path_length = result["path_length"]

        self.state = self.start
        self.steps = 0
        self.done = False

    def reset(self):

        self.state = self.start
        self.steps = 0
        self.done = False

        return self.state

    def step(self, action):

        if self.done:
            raise RuntimeError("Episode already completed.")

        if action not in self.ACTIONS:
            raise ValueError("Invalid action.")

        dx, dy = self.ACTIONS[action]

        x, y = self.state

        next_state = (x + dx, y + dy)

        self.steps += 1

        if not self.world.is_walkable(*next_state):

            return self.state, -10, False

        self.state = next_state

        if self.state == self.goal:

            self.done = True

            return self.state, 100, True

        return self.state, -1, False