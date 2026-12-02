import random

from core.config import CONFIG


class EventEngine:

    def __init__(self, world, seed=42):

        self.world = world
        self.rng = random.Random(seed)

        self.events = []
        self.dynamic_obstacles = set()

        self.obstacles_created = 0
        self.obstacles_removed = 0

    def add_obstacle(self, position, agents, tick):

        protected = {
            agent.position
            for agent in agents
        }

        protected.update(
            agent.goal
            for agent in agents
            if agent.goal is not None
        )

        if position in protected:
            return False

        if not self.world.is_walkable(*position):
            return False

        x, y = position

        self.world.grid[y, x] = CONFIG.OBSTACLE

        self.dynamic_obstacles.add(position)

        self.obstacles_created += 1

        self.events.append({
            "tick": tick,
            "type": "OBSTACLE_CREATED",
            "position": position
        })

        return True

    def remove_obstacle(self, position, tick):

        if position not in self.dynamic_obstacles:
            return False

        x, y = position

        self.world.grid[y, x] = CONFIG.EMPTY

        self.dynamic_obstacles.remove(position)

        self.obstacles_removed += 1

        self.events.append({
            "tick": tick,
            "type": "OBSTACLE_REMOVED",
            "position": position
        })

        return True

    def generate_event(self, agents, tick):

        if self.dynamic_obstacles and self.rng.random() < 0.35:

            position = self.rng.choice(
                sorted(self.dynamic_obstacles)
            )

            return self.remove_obstacle(position, tick)

        candidates = sorted({
            position
            for agent in agents
            for position in agent.path
        })

        self.rng.shuffle(candidates)

        for position in candidates:

            if self.add_obstacle(position, agents, tick):
                return True

        return False

    def get_statistics(self):

        return {
            "total_events": len(self.events),
            "obstacles_created": self.obstacles_created,
            "obstacles_removed": self.obstacles_removed,
            "active_dynamic_obstacles": len(
                self.dynamic_obstacles
            )
        }