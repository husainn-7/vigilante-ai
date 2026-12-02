import random

from pathfinding.search import PathfindingEngine


class Agent:

    def __init__(self, agent_id, world, x=0, y=0):

        if not world.is_walkable(x, y):
            raise ValueError("Invalid agent spawn position.")

        self.agent_id = agent_id
        self.world = world

        self.x = x
        self.y = y

        self.steps = 0
        self.visited = {(x, y)}
        self.history = [(x, y)]

        self.status = "ACTIVE"
        self.color = (0, 180, 255)

        self.goal = None
        self.path = []

        self.algorithm = "astar"
        self.search_result = None

        self.mode = "EXPLORATION"

    @property
    def position(self):

        return self.x, self.y

    def perceive(self):

        return self.world.get_neighbors(
            self.x,
            self.y
        )

    def set_goal(self, goal):

        if not self.world.is_walkable(*goal):
            return False

        self.goal = goal
        self.mode = "NAVIGATION"

        result = PathfindingEngine.search(
            self.world,
            self.position,
            goal,
            self.algorithm
        )

        self.search_result = result

        self.path = result["path"][1:]

        if not result["success"]:

            self.status = "UNREACHABLE"

            return False

        if self.position == self.goal:

            self.status = "GOAL_REACHED"

        else:

            self.status = "NAVIGATING"

        return True

    def set_algorithm(self, algorithm):

        if algorithm not in ("astar", "dijkstra"):

            raise ValueError("Unsupported algorithm.")

        self.algorithm = algorithm

        if self.goal is not None:

            self.set_goal(self.goal)

    def explore(self):

        neighbors = self.perceive()

        if not neighbors:

            self.status = "BLOCKED"

            return None

        unexplored = [
            position
            for position in neighbors
            if position not in self.visited
        ]

        self.status = "EXPLORING"

        if unexplored:

            return random.choice(unexplored)

        return random.choice(neighbors)

    def navigate(self):

        if self.position == self.goal:

            self.status = "GOAL_REACHED"

            return None

        if not self.path:

            self.status = "UNREACHABLE"

            return None

        self.status = "NAVIGATING"

        return self.path[0]

    def decide(self):

        if self.mode == "NAVIGATION":

            return self.navigate()

        return self.explore()

    def move(self, position):

        if position is None:

            return False

        if position not in self.perceive():

            return False

        self.x, self.y = position

        self.steps += 1

        self.visited.add(position)
        self.history.append(position)

        return True

    def update(self):

        decision = self.decide()

        moved = self.move(decision)

        if moved and self.mode == "NAVIGATION":

            if self.path:

                self.path.pop(0)

            if self.position == self.goal:

                self.status = "GOAL_REACHED"

    def enable_exploration(self):

        self.mode = "EXPLORATION"

        self.goal = None
        self.path = []
        self.search_result = None

        self.status = "EXPLORING"

    def get_statistics(self):

        return {
            "agent_id": self.agent_id,
            "position": self.position,
            "steps": self.steps,
            "unique_cells": len(self.visited),
            "status": self.status,
            "mode": self.mode,
            "algorithm": self.algorithm,
            "goal": self.goal,
            "remaining_steps": len(self.path)
        }