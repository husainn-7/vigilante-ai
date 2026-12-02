import random

from agents.agent import Agent


class SimulationEngine:

    COLORS = [
        (0, 180, 255),
        (255, 190, 40),
        (180, 100, 255),
        (255, 80, 110),
        (0, 220, 120),
        (255, 140, 40)
    ]

    def __init__(self, world, agent_count=5, seed=42):

        self.world = world
        self.rng = random.Random(seed)

        self.agents = []

        self.tick_count = 0
        self.prevented_collisions = 0

        self.shared_memory = set()

        self.spawn_agents(agent_count)

    def spawn_agents(self, count):

        available = [
            (x, y)
            for y in range(self.world.height)
            for x in range(self.world.width)
            if self.world.is_walkable(x, y)
        ]

        if count < 1 or count > len(available):
            raise ValueError("Invalid agent count.")

        positions = self.rng.sample(available, count)

        for i, (x, y) in enumerate(positions):

            agent = Agent(
                f"AGENT-{i + 1:03d}",
                self.world,
                x,
                y
            )

            agent.color = self.COLORS[
                i % len(self.COLORS)
            ]

            self.agents.append(agent)

            self.shared_memory.add(agent.position)

    def assign_random_goal(self, agent):

        occupied = {
            other.position
            for other in self.agents
        }

        available = [
            (x, y)
            for y in range(self.world.height)
            for x in range(self.world.width)
            if self.world.is_walkable(x, y)
            and (x, y) not in occupied
        ]

        self.rng.shuffle(available)

        for goal in available:

            if agent.set_goal(goal):
                return True

        agent.enable_exploration()

        return False

    def assign_all_goals(self):

        for agent in self.agents:

            self.assign_random_goal(agent)

    def update(self):

        self.tick_count += 1

        occupied = {
            agent.position
            for agent in self.agents
        }

        # Rotate priority to reduce movement starvation.
        offset = self.tick_count % len(self.agents)

        ordered_agents = (
            self.agents[offset:]
            + self.agents[:offset]
        )

        for agent in ordered_agents:

            decision = agent.decide()

            if decision is None:
                continue

            if decision in occupied:

                self.prevented_collisions += 1
                agent.status = "WAITING"

                continue

            previous = agent.position

            moved = agent.move(decision)

            if not moved:
                continue

            occupied.remove(previous)
            occupied.add(agent.position)

            self.shared_memory.add(agent.position)

            if agent.mode == "NAVIGATION":

                if agent.path:
                    agent.path.pop(0)

                if agent.position == agent.goal:

                    agent.status = "GOAL_REACHED"

    def get_statistics(self):

        walkable = self.world.get_statistics()[
            "walkable_cells"
        ]

        reached = sum(
            agent.status == "GOAL_REACHED"
            for agent in self.agents
        )

        total_steps = sum(
            agent.steps
            for agent in self.agents
        )

        return {
            "agents": len(self.agents),
            "ticks": self.tick_count,
            "total_steps": total_steps,
            "goals_reached": reached,
            "shared_explored_cells": len(
                self.shared_memory
            ),
            "coverage_percentage": round(
                len(self.shared_memory)
                / walkable * 100, 2
            ),
            "prevented_collisions":
                self.prevented_collisions
        }