from simulation.engine import SimulationEngine
from events.event_engine import EventEngine


class AdaptiveSimulationEngine(SimulationEngine):

    def __init__(
        self,
        world,
        agent_count=5,
        seed=42,
        event_interval=5
    ):

        super().__init__(world, agent_count, seed)

        if event_interval <= 0:
            raise ValueError("Event interval must be positive.")

        self.event_engine = EventEngine(world, seed)

        self.event_interval = event_interval

        self.environmental_replans = 0
        self.environmental_replan_failures = 0

    def update(self):

        next_tick = self.tick_count + 1

        if next_tick % self.event_interval == 0:

            self.event_engine.generate_event(
                self.agents,
                next_tick
            )

        occupied = {
            agent.position
            for agent in self.agents
        }

        for agent in self.agents:

            if agent.goal is None:
                continue

            if agent.position == agent.goal:
                continue

            invalid_path = (
                not agent.path
                or any(
                    not self.world.is_walkable(*position)
                    for position in agent.path
                )
            )

            if invalid_path:

                self.environmental_replans += 1

                success = self.replan(agent, occupied)

                if not success:

                    self.environmental_replan_failures += 1

                    agent.path = []
                    agent.status = "WAITING"

        super().update()

        for agent in self.agents:

            if (
                agent.goal is not None
                and agent.position != agent.goal
                and not agent.path
            ):
                agent.status = "WAITING"

    def get_statistics(self):

        stats = super().get_statistics()

        # Historical coverage may include cells
        # that have since become obstacles.

        currently_walkable_visited = sum(
            self.world.is_walkable(*position)
            for position in self.shared_memory
        )

        walkable = self.world.get_statistics()[
            "walkable_cells"
        ]

        stats["coverage_percentage"] = round(
            currently_walkable_visited / walkable * 100,
            2
        )

        stats.update({
            "environmental_replans":
                self.environmental_replans,

            "environmental_replan_failures":
                self.environmental_replan_failures
        })

        stats.update(
            self.event_engine.get_statistics()
        )

        return stats