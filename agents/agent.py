import random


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

    @property
    def position(self):

        return self.x, self.y

    def perceive(self):

        return self.world.get_neighbors(
            self.x,
            self.y
        )

    def decide(self):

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

        self.move(decision)

    def get_statistics(self):

        return {
            "agent_id": self.agent_id,
            "position": self.position,
            "steps": self.steps,
            "unique_cells": len(self.visited),
            "status": self.status
        }