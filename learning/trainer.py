import json
import numpy as np
from pathlib import Path

from learning.rl_environment import RLEnvironment
from learning.q_agent import QLearningAgent


class RLTrainer:

    def __init__(self, episodes=3000, max_steps=200):

        self.environment = RLEnvironment()

        self.agent = QLearningAgent(
            width=self.environment.world.width,
            height=self.environment.world.height
        )

        self.episodes = episodes
        self.max_steps = max_steps

        self.history = []

    def train(self):

        for episode in range(1, self.episodes + 1):

            state = self.environment.reset()

            total_reward = 0
            done = False

            for _ in range(self.max_steps):

                action = self.agent.select_action(state)

                next_state, reward, done = (
                    self.environment.step(action)
                )

                self.agent.learn(
                    state,
                    action,
                    reward,
                    next_state,
                    done
                )

                state = next_state
                total_reward += reward

                if done:
                    break

            self.agent.decay_exploration()

            self.history.append({
                "episode": episode,
                "reward": total_reward,
                "steps": self.environment.steps,
                "success": done,
                "epsilon": self.agent.epsilon
            })

            if episode % 300 == 0:

                recent = self.history[-300:]

                success_rate = np.mean([
                    item["success"]
                    for item in recent
                ]) * 100

                average_reward = np.mean([
                    item["reward"]
                    for item in recent
                ])

                print(
                    f"Episode {episode:4d} | "
                    f"Success: {success_rate:6.2f}% | "
                    f"Reward: {average_reward:8.2f} | "
                    f"Epsilon: {self.agent.epsilon:.3f}"
                )

    def evaluate(self, trials=100):

        results = []

        for _ in range(trials):

            state = self.environment.reset()

            total_reward = 0
            done = False

            for _ in range(self.max_steps):

                action = self.agent.select_action(
                    state,
                    training=False
                )

                state, reward, done = (
                    self.environment.step(action)
                )

                total_reward += reward

                if done:
                    break

            results.append({
                "success": done,
                "steps": self.environment.steps,
                "reward": total_reward
            })

        successful = [
            result
            for result in results
            if result["success"]
        ]

        average_steps = (
            float(np.mean([
                result["steps"]
                for result in successful
            ]))
            if successful else None
        )

        optimal = self.environment.optimal_path_length

        return {
            "evaluation_trials": trials,
            "successful_trials": len(successful),
            "success_rate": len(successful) / trials * 100,
            "average_successful_steps": average_steps,
            "astar_optimal_steps": optimal,
            "path_efficiency_percentage": (
                round(optimal / average_steps * 100, 2)
                if average_steps else None
            ),
            "average_reward": round(
                float(np.mean([
                    result["reward"]
                    for result in results
                ])), 2
            ),
            "final_epsilon": self.agent.epsilon
        }

    def save(self, report):

        directory = Path("data/learning")

        directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.agent.save(
            directory / "q_table.npy"
        )

        with (directory / "training_history.json").open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(self.history, file, indent=4)

        with (directory / "evaluation_report.json").open(
            "w", encoding="utf-8"
        ) as file:

            json.dump(report, file, indent=4)