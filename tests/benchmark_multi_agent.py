from environment.grid_world import GridWorld
from simulation.engine import SimulationEngine


def main():

    world = GridWorld()

    engine = SimulationEngine(
        world,
        agent_count=5
    )

    print("=" * 55)
    print("VIGILANTE AI - MULTI-AGENT BENCHMARK")
    print("=" * 55)

    print("\nINITIAL AGENT POSITIONS")

    for agent in engine.agents:

        print(
            agent.agent_id,
            agent.position
        )

    engine.assign_all_goals()

    print("\nASSIGNED OBJECTIVES")

    for agent in engine.agents:

        print(
            f"{agent.agent_id} | "
            f"GOAL: {agent.goal} | "
            f"PATH: {len(agent.path)} steps"
        )

    print("\nRUNNING SIMULATION...")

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
        ), "Agent entered an obstacle!"

        if all(
            agent.status == "GOAL_REACHED"
            for agent in engine.agents
        ):
            break

    print("\nINDIVIDUAL AGENT REPORTS")

    for agent in engine.agents:

        print(f"\n{agent.agent_id}")

        for key, value in agent.get_statistics().items():

            print(f"{key}: {value}")

    print("\nGLOBAL SIMULATION REPORT")

    for key, value in engine.get_statistics().items():

        print(f"{key}: {value}")

    print("\nVALIDATION PASSED")
    print("No overlapping agents or obstacle violations.")


if __name__ == "__main__":
    main()