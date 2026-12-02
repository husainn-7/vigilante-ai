import random
import time
import numpy as np

from environment.grid_world import GridWorld
from simulation.engine import SimulationEngine
from simulation.adaptive_engine import AdaptiveSimulationEngine


class MonteCarloEngine:

    def __init__(
        self,
        trials=100,
        agent_count=10,
        obstacle_density=0.15,
        max_ticks=300,
        event_interval=5,
        seed=42,
        dynamic=True
    ):

        if min(trials, agent_count, max_ticks, event_interval) <= 0:
            raise ValueError("Parameters must be positive.")

        self.trials = trials
        self.agent_count = agent_count
        self.obstacle_density = obstacle_density
        self.max_ticks = max_ticks
        self.event_interval = event_interval
        self.seed = seed
        self.dynamic = dynamic

        self.results = []

    def run_trial(self, trial_seed):

        random.seed(trial_seed)

        world = GridWorld(
            obstacle_density=self.obstacle_density,
            seed=trial_seed
        )

        if self.dynamic:

            engine = AdaptiveSimulationEngine(
                world,
                agent_count=self.agent_count,
                seed=trial_seed,
                event_interval=self.event_interval
            )

        else:

            engine = SimulationEngine(
                world,
                agent_count=self.agent_count,
                seed=trial_seed
            )

        engine.assign_all_goals()

        start_time = time.perf_counter()

        for _ in range(self.max_ticks):

            engine.update()

            positions = [
                agent.position
                for agent in engine.agents
            ]

            if len(positions) != len(set(positions)):
                raise RuntimeError("Agent collision detected.")

            if not all(
                world.is_walkable(*position)
                for position in positions
            ):
                raise RuntimeError("Obstacle violation detected.")

            if all(
                agent.status == "GOAL_REACHED"
                for agent in engine.agents
            ):
                break

        stats = engine.get_statistics()

        stats["seed"] = trial_seed

        stats["mission_success"] = (
            stats["goals_reached"] == self.agent_count
        )

        stats["execution_ms"] = round(
            (time.perf_counter() - start_time) * 1000,
            4
        )

        return stats

    def run(self):

        self.results = []

        original_random_state = random.getstate()

        start_time = time.perf_counter()

        try:

            for trial in range(self.trials):

                trial_seed = self.seed + trial

                result = self.run_trial(trial_seed)

                self.results.append(result)

                if (
                    (trial + 1) % 10 == 0
                    or trial + 1 == self.trials
                ):

                    print(
                        f"Completed trials: "
                        f"{trial + 1}/{self.trials}"
                    )

        finally:

            random.setstate(original_random_state)

        self.execution_seconds = round(
            time.perf_counter() - start_time,
            3
        )

        return self.analyze()

    def analyze(self):

        if not self.results:

            raise RuntimeError("No simulation results.")

        total = len(self.results)

        successful = [
            result
            for result in self.results
            if result["mission_success"]
        ]

        completion_rates = [
            result["completion_percentage"]
            for result in self.results
        ]

        ticks = [
            result["ticks"]
            for result in self.results
        ]

        successful_ticks = [
            result["ticks"]
            for result in successful
        ]

        movements = [
            result["total_steps"]
            for result in self.results
        ]

        blocked_movements = [
            result["prevented_collisions"]
            for result in self.results
        ]

        replans = [
            result["replanning_attempts"]
            for result in self.results
        ]

        return {
            "total_trials": total,

            "agents_per_trial": self.agent_count,

            "dynamic_environment": self.dynamic,

            "successful_trials": len(successful),

            "failed_trials": total - len(successful),

            "mission_success_probability": round(
                len(successful) / total * 100, 2
            ),

            "average_completion": round(
                float(np.mean(completion_rates)), 2
            ),

            "average_ticks_all_trials": round(
                float(np.mean(ticks)), 2
            ),

            "average_successful_mission_ticks": (
                round(float(np.mean(successful_ticks)), 2)
                if successful_ticks else None
            ),

            "fastest_successful_mission": (
                min(successful_ticks)
                if successful_ticks else None
            ),

            "slowest_successful_mission": (
                max(successful_ticks)
                if successful_ticks else None
            ),

            "average_movements": round(
                float(np.mean(movements)), 2
            ),

            "average_blocked_movements": round(
                float(np.mean(blocked_movements)), 2
            ),

            "average_replans": round(
                float(np.mean(replans)), 2
            ),

            "total_execution_seconds":
                self.execution_seconds
        }