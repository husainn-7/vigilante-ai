import pytest

from environment.grid_world import GridWorld
from pathfinding.search import PathfindingEngine
from agents.agent import Agent
from simulation.engine import SimulationEngine
from simulation.adaptive_engine import AdaptiveSimulationEngine
from events.event_engine import EventEngine
from learning.rl_environment import RLEnvironment
from learning.q_agent import QLearningAgent
from intelligence.fact_engine import FactEngine


def test_grid_dimensions():

    world = GridWorld()

    assert world.grid.shape == (20, 30)


def test_invalid_grid_dimensions():

    with pytest.raises(ValueError):
        GridWorld(width=0)


def test_reproducible_environment():

    first = GridWorld(seed=42)
    second = GridWorld(seed=42)

    assert (first.grid == second.grid).all()


def test_boundary_validation():

    world = GridWorld()

    assert not world.is_walkable(-1, 0)
    assert not world.is_walkable(30, 20)


def test_empty_environment():

    world = GridWorld(obstacle_density=0)

    assert world.get_statistics()["obstacles"] == 0


def test_pathfinding_optimality():

    world = GridWorld(
        width=10,
        height=10,
        obstacle_density=0
    )

    astar = PathfindingEngine.search(
        world, (0, 0), (9, 9), "astar"
    )

    dijkstra = PathfindingEngine.search(
        world, (0, 0), (9, 9), "dijkstra"
    )

    assert astar["success"]
    assert dijkstra["success"]

    assert astar["path_length"] == 18
    assert dijkstra["path_length"] == 18


def test_unreachable_destination():

    world = GridWorld(
        width=5,
        height=5,
        obstacle_density=0
    )

    world.grid[:, 2] = 1

    result = PathfindingEngine.search(
        world, (0, 0), (4, 4)
    )

    assert not result["success"]
    assert result["path"] == []


def test_agent_invalid_movement():

    world = GridWorld(obstacle_density=0)

    agent = Agent("TEST-001", world, 0, 0)

    assert not agent.move((-1, 0))
    assert not agent.move((5, 5))

    assert agent.position == (0, 0)


def test_agent_goal_navigation():

    world = GridWorld(obstacle_density=0)

    agent = Agent("TEST-001", world, 0, 0)

    assert agent.set_goal((5, 5))

    for _ in range(20):
        agent.update()

    assert agent.position == (5, 5)
    assert agent.status == "GOAL_REACHED"
    assert agent.steps == 10


def test_multi_agent_spawning():

    world = GridWorld()

    engine = SimulationEngine(
        world, agent_count=10
    )

    positions = [
        agent.position
        for agent in engine.agents
    ]

    assert len(positions) == 10
    assert len(set(positions)) == 10


def test_multi_agent_collision_prevention():

    world = GridWorld()

    engine = SimulationEngine(
        world, agent_count=10
    )

    engine.assign_all_goals()

    for _ in range(100):

        engine.update()

        positions = [
            agent.position
            for agent in engine.agents
        ]

        assert len(positions) == len(set(positions))

        assert all(
            world.is_walkable(*position)
            for position in positions
        )


def test_dynamic_obstacle_creation():

    world = GridWorld(obstacle_density=0)

    events = EventEngine(world)

    assert events.add_obstacle((5, 5), [], 1)

    assert not world.is_walkable(5, 5)

    assert events.remove_obstacle((5, 5), 2)

    assert world.is_walkable(5, 5)


def test_agent_position_protection():

    world = GridWorld(obstacle_density=0)

    agent = Agent("TEST-001", world, 0, 0)

    events = EventEngine(world)

    assert not events.add_obstacle(
        (0, 0), [agent], 1
    )


def test_adaptive_simulation():

    world = GridWorld(seed=42)

    engine = AdaptiveSimulationEngine(
        world,
        agent_count=10,
        seed=42,
        event_interval=5
    )

    engine.assign_all_goals()

    for _ in range(300):

        engine.update()

        positions = [
            agent.position
            for agent in engine.agents
        ]

        assert len(positions) == len(set(positions))

        assert all(
            world.is_walkable(*position)
            for position in positions
        )

        if all(
            agent.status == "GOAL_REACHED"
            for agent in engine.agents
        ):
            break

    stats = engine.get_statistics()

    assert stats["total_events"] > 0
    assert stats["goals_reached"] == 10


def test_rl_invalid_action_penalty():

    environment = RLEnvironment()

    state = environment.reset()

    next_state, reward, done = environment.step(0)

    assert state == next_state
    assert reward == -10
    assert not done


def test_q_table_dimensions():

    agent = QLearningAgent(10, 10)

    assert agent.q_table.shape == (10, 10, 4)


def test_q_learning_terminal_update():

    agent = QLearningAgent(
        10, 10,
        learning_rate=0.1
    )

    agent.learn(
        (8, 9),
        3,
        100,
        (9, 9),
        True
    )

    assert agent.q_table[9, 8, 3] == pytest.approx(10)


def test_q_table_persistence(tmp_path):

    agent = QLearningAgent(10, 10)

    agent.q_table[0, 0, 3] = 25

    path = tmp_path / "model.npy"

    agent.save(path)

    restored = QLearningAgent(10, 10)

    restored.load(path)

    assert restored.q_table[0, 0, 3] == 25


def test_experimental_ranking():

    facts = FactEngine()

    scenarios = facts.rank_scenarios()

    rates = [
        item["mission_success_probability"]
        for item in scenarios
    ]

    assert rates == sorted(rates, reverse=True)


def test_experimental_data_integrity():

    facts = FactEngine()

    for scenario in facts.experiments():

        assert (
            scenario["successful_trials"]
            + scenario["failed_trials"]
            == scenario["total_trials"]
        )

        expected = (
            scenario["successful_trials"]
            / scenario["total_trials"] * 100
        )

        assert scenario[
            "mission_success_probability"
        ] == pytest.approx(expected, abs=0.01)