from environment.grid_world import GridWorld
from simulation.adaptive_engine import AdaptiveSimulationEngine


def main():

    world = GridWorld(seed=42)

    engine = AdaptiveSimulationEngine(
        world,
        agent_count=10,
        seed=42,
        event_interval=5
    )

    engine.assign_all_goals()

    print("=" * 60)
    print("VIGILANTE AI - DYNAMIC ENVIRONMENT BENCHMARK")
    print("=" * 60)

    print("\nAgents: 10")
    print("Environmental event interval: 5 ticks")

    print("\nRUNNING ADAPTIVE SIMULATION...")

    for tick in range(500):

        engine.update()

        positions = [
            agent.position
            for agent in engine.agents
        ]

        assert len(positions) == len(set(positions)), (
            "Agent collision detected!"
        )

        assert all(
            world.is_walkable(*position)
            for position in positions
        ), "Obstacle violation detected!"

        if all(
            agent.status == "GOAL_REACHED"
            for agent in engine.agents
        ):
            break

    print("\nENVIRONMENTAL EVENT LOG")

    for event in engine.event_engine.events:

        print(
            f"TICK {event['tick']} | "
            f"{event['type']} | "
            f"{event['position']}"
        )

    print("\nINDIVIDUAL AGENT REPORTS")

    for agent in engine.agents:

        print(
            f"{agent.agent_id} | "
            f"{agent.status} | "
            f"STEPS: {agent.steps}"
        )

    print("\nGLOBAL SIMULATION REPORT")

    for key, value in engine.get_statistics().items():

        print(f"{key}: {value}")

    print("\nSAFETY VALIDATION PASSED")
    print("No overlapping agents or obstacle violations.")

    print("\nBenchmark completed.")


if __name__ == "__main__":
    main()