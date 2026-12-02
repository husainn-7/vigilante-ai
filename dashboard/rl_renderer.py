import pygame
import numpy as np

from core.config import CONFIG
from learning.rl_environment import RLEnvironment
from learning.q_agent import QLearningAgent
from pathfinding.search import PathfindingEngine


class RLRenderer:

    def __init__(self):

        pygame.init()

        self.environment = RLEnvironment(seed=42)
        self.world = self.environment.world

        self.agent = QLearningAgent(
            width=self.world.width,
            height=self.world.height
        )

        self.agent.load("data/learning/q_table.npy")

        self.cell_size = 48
        self.header_height = 110
        self.sidebar_width = 300

        self.grid_width = self.world.width * self.cell_size

        self.width = self.grid_width + self.sidebar_width

        self.height = (
            self.world.height * self.cell_size
            + self.header_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "VIGILANTE AI | Reinforcement Learning Lab"
        )

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("consolas", 14)

        self.title_font = pygame.font.SysFont(
            "consolas", 24, bold=True
        )

        self.running = True
        self.paused = True

        self.show_policy = True
        self.show_astar = True

        self.move_interval = 250

        self.last_move = pygame.time.get_ticks()

        self.astar_result = PathfindingEngine.search(
            self.world,
            self.environment.start,
            self.environment.goal
        )

        self.reset()

    def reset(self):

        self.state = self.environment.reset()

        self.history = [self.state]

        self.total_reward = 0
        self.done = False
        self.timed_out = False

        self.paused = True

        self.last_move = pygame.time.get_ticks()

    def write(self, text, x, y,
              color=(160, 175, 190), title=False):

        font = self.title_font if title else self.font

        surface = font.render(
            str(text), True, color
        )

        self.screen.blit(surface, (x, y))

    def cell_center(self, position):

        x, y = position

        return (
            x * self.cell_size + self.cell_size // 2,
            y * self.cell_size + self.cell_size // 2
            + self.header_height
        )

    def draw_header(self):

        self.write(
            "VIGILANTE AI",
            15, 10,
            (0, 180, 255),
            title=True
        )

        status = (
            "GOAL_REACHED" if self.done
            else "TIMEOUT" if self.timed_out
            else "PAUSED" if self.paused
            else "EXECUTING LEARNED POLICY"
        )

        self.write(
            f"REINFORCEMENT LEARNING | {status}",
            15, 43
        )

        self.write(
            "SPACE: RUN/PAUSE | R: RESET",
            15, 65
        )

        self.write(
            "P: POLICY | A: A* ROUTE | ESC: EXIT",
            15, 85
        )

    def draw_policy_arrow(self, x, y):

        values = self.agent.q_table[y, x]

        if np.allclose(values, 0):
            return

        action = int(np.argmax(values))

        dx, dy = self.environment.ACTIONS[action]

        cx, cy = self.cell_center((x, y))

        end_x = cx + dx * 12
        end_y = cy + dy * 12

        color = (75, 125, 150)

        pygame.draw.line(
            self.screen,
            color,
            (cx - dx * 7, cy - dy * 7),
            (end_x, end_y),
            2
        )

        pygame.draw.polygon(
            self.screen,
            color,
            [
                (end_x, end_y),
                (
                    end_x - dx * 6 - dy * 4,
                    end_y - dy * 6 + dx * 4
                ),
                (
                    end_x - dx * 6 + dy * 4,
                    end_y - dy * 6 - dx * 4
                )
            ]
        )

    def draw_world(self):

        visited = set(self.history)

        for y in range(self.world.height):

            for x in range(self.world.width):

                position = (x, y)

                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size + self.header_height,
                    self.cell_size,
                    self.cell_size
                )

                if not self.world.is_walkable(x, y):

                    color = CONFIG.OBSTACLE_COLOR

                elif position == self.environment.goal:

                    color = (0, 100, 65)

                elif position in visited:

                    color = (12, 48, 65)

                else:

                    color = CONFIG.BACKGROUND_COLOR

                pygame.draw.rect(
                    self.screen, color, rect
                )

                pygame.draw.rect(
                    self.screen,
                    CONFIG.GRID_COLOR,
                    rect, 1
                )

                if (
                    self.show_policy
                    and self.world.is_walkable(x, y)
                    and position != self.environment.goal
                ):

                    self.draw_policy_arrow(x, y)

    def draw_routes(self):

        if self.show_astar:

            points = [
                self.cell_center(position)
                for position in self.astar_result["path"]
            ]

            if len(points) > 1:

                pygame.draw.lines(
                    self.screen,
                    (230, 170, 40),
                    False,
                    points,
                    3
                )

        if len(self.history) > 1:

            pygame.draw.lines(
                self.screen,
                (0, 180, 255),
                False,
                [
                    self.cell_center(position)
                    for position in self.history
                ],
                3
            )

    def draw_agent(self):

        center = self.cell_center(self.state)

        pygame.draw.circle(
            self.screen,
            (0, 60, 90),
            center,
            18
        )

        pygame.draw.circle(
            self.screen,
            (0, 180, 255),
            center,
            11
        )

        pygame.draw.circle(
            self.screen,
            (0, 220, 120),
            self.cell_center(self.environment.goal),
            16, 3
        )

    def draw_sidebar(self):

        x = self.grid_width + 15

        pygame.draw.rect(
            self.screen,
            (17, 23, 32),
            (
                self.grid_width,
                self.header_height,
                self.sidebar_width,
                self.height - self.header_height
            )
        )

        self.write(
            "LEARNED POLICY TELEMETRY",
            x, 125,
            (0, 180, 255)
        )

        metrics = [
            "Algorithm: Q-learning",
            "Model: q_table.npy",
            f"State: {self.state}",
            f"Steps: {self.environment.steps}",
            f"Reward: {self.total_reward}",
            f"A* optimal: {self.astar_result['path_length']}",
            f"Goal reached: {self.done}"
        ]

        y = 155

        for metric in metrics:

            self.write(metric, x, y)
            y += 22

        if self.done:

            efficiency = (
                self.astar_result["path_length"]
                / self.environment.steps * 100
            )

            self.write(
                f"Efficiency: {efficiency:.2f}%",
                x, y,
                (0, 220, 120)
            )

        y += 35

        self.write(
            "CURRENT STATE Q-VALUES",
            x, y,
            (0, 180, 255)
        )

        y += 28

        sx, sy = self.state

        values = self.agent.q_table[sy, sx]

        actions = ["UP", "DOWN", "LEFT", "RIGHT"]

        best = int(np.argmax(values))

        for i, action in enumerate(actions):

            color = (
                (0, 220, 120)
                if i == best and not self.done
                else (160, 175, 190)
            )

            self.write(
                f"{action:6s} : {values[i]:8.3f}",
                x, y, color
            )

            y += 23

        y += 15

        self.write(
            "Blue: Learned route",
            x, y,
            (0, 180, 255)
        )

        self.write(
            "Gold: A* optimal route",
            x, y + 22,
            (230, 170, 40)
        )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                self.running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    self.running = False

                elif event.key == pygame.K_SPACE:

                    self.paused = not self.paused

                elif event.key == pygame.K_r:

                    self.reset()

                elif event.key == pygame.K_p:

                    self.show_policy = not self.show_policy

                elif event.key == pygame.K_a:

                    self.show_astar = not self.show_astar

    def update(self):

        if self.paused or self.done or self.timed_out:
            return

        now = pygame.time.get_ticks()

        if now - self.last_move < self.move_interval:
            return

        action = self.agent.select_action(
            self.state,
            training=False
        )

        self.state, reward, self.done = (
            self.environment.step(action)
        )

        self.total_reward += reward

        self.history.append(self.state)

        if self.environment.steps >= 200 and not self.done:

            self.timed_out = True

        self.last_move = now

    def run(self):

        while self.running:

            self.handle_events()

            if not self.running:
                break

            self.update()

            self.screen.fill(CONFIG.BACKGROUND_COLOR)

            self.draw_header()
            self.draw_world()
            self.draw_routes()
            self.draw_agent()
            self.draw_sidebar()

            pygame.display.flip()

            self.clock.tick(CONFIG.FPS)

        print("\nVIGILANTE REINFORCEMENT LEARNING REPORT")

        print(f"Goal reached: {self.done}")
        print(f"Steps: {self.environment.steps}")
        print(f"Reward: {self.total_reward}")
        print(
            f"A* optimal steps: "
            f"{self.astar_result['path_length']}"
        )

        if self.done:

            efficiency = (
                self.astar_result["path_length"]
                / self.environment.steps * 100
            )

            print(f"Path efficiency: {efficiency:.2f}%")

        pygame.quit()