import random
import numpy as np


class QLearningAgent:

    def __init__(
        self,
        width,
        height,
        learning_rate=0.1,
        discount_factor=0.95,
        epsilon=1.0,
        epsilon_decay=0.997,
        minimum_epsilon=0.05,
        seed=42
    ):

        self.learning_rate = learning_rate
        self.discount_factor = discount_factor

        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.minimum_epsilon = minimum_epsilon

        self.rng = random.Random(seed)

        self.q_table = np.zeros(
            (height, width, 4),
            dtype=np.float64
        )

    def select_action(self, state, training=True):

        x, y = state

        if training and self.rng.random() < self.epsilon:

            return self.rng.randrange(4)

        values = self.q_table[y, x]

        best_actions = np.flatnonzero(
            values == np.max(values)
        )

        return int(self.rng.choice(best_actions))

    def learn(
        self,
        state,
        action,
        reward,
        next_state,
        done
    ):

        x, y = state
        nx, ny = next_state

        current_q = self.q_table[y, x, action]

        if done:

            target = reward

        else:

            future_q = np.max(
                self.q_table[ny, nx]
            )

            target = (
                reward
                + self.discount_factor * future_q
            )

        self.q_table[y, x, action] = (
            current_q
            + self.learning_rate
            * (target - current_q)
        )

    def decay_exploration(self):

        self.epsilon = max(
            self.minimum_epsilon,
            self.epsilon * self.epsilon_decay
        )

    def save(self, path):

        np.save(path, self.q_table)

    def load(self, path):

        table = np.load(path)

        if table.shape != self.q_table.shape:
            raise ValueError("Incompatible Q-table shape.")

        self.q_table = table