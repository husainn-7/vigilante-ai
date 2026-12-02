import pygame

from core.config import CONFIG
from environment.grid_world import GridWorld
from simulation.engine import SimulationEngine


class MultiAgentRenderer:

    def __init__(self):

        pygame.init()

        self.cell_size = 24
        self.header_height = 120
        self.sidebar_width = 280

        self.agent_count = 5
        self.seed = 42

        self.move_interval = 120
        self.last_move = pygame.time.get_ticks()

        self.running = True
        self.paused = False

        self.show_paths = True
        self.show_memory = True

        self.reset()

        self.grid_width = (
            self.world.width * self.cell_size
        )

        self.width = (
            self.grid_width + self.sidebar_width
        )

        self.height = (
            self.world.height * self.cell_size
            + self.header_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "VIGILANTE AI | Multi-Agent Intelligence"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "consolas", 25, bold=True
        )

        self.font = pygame.font.SysFont(
            "consolas", 13
        )

    def reset(self):

        self.world = GridWorld(seed=self.seed)

        self.engine = SimulationEngine(
            self.world,
            agent_count=self.agent_count,
            seed=self.seed
        )

        self.engine.assign_all_goals()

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

        stats = self.engine.get_statistics()

        self.write(
            "VIGILANTE AI",
            15, 10,
            (0, 180, 255),
            title=True
        )

        complete = (
            stats["goals_reached"] == stats["agents"]
        )

        status = (
            "COMPLETE" if complete
            else "PAUSED" if self.paused
            else "RUNNING"
        )

        self.write(
            f"MULTI-AGENT SIMULATION | {status}",
            15, 42
        )

        self.write(
            f"AGENTS: {stats['agents']} | "
            f"TICKS: {stats['ticks']} | "
            f"COMPLETION: {stats['completion_percentage']}%",
            15, 65
        )

        self.write(
            "SPACE: PAUSE | R: RESET | N: NEW MAP | "
            "P: PATHS | M: MEMORY",
            15, 88
        )

    def draw_world(self):

        for y in range(self.world.height):

            for x in range(self.world.width):

                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size
                    + self.header_height,
                    self.cell_size,
                    self.cell_size
                )

                if not self.world.is_walkable(x, y):

                    color = CONFIG.OBSTACLE_COLOR

                elif (
                    self.show_memory
                    and (x, y) in self.engine.shared_memory
                ):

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

    def draw_agents(self):

        for agent in self.engine.agents:

            if self.show_paths and agent.path:

                points = [
                    self.cell_center(agent.position)
                ]

                points.extend(
                    self.cell_center(position)
                    for position in agent.path
                )

                if len(points) > 1:

                    pygame.draw.lines(
                        self.screen,
                        agent.color,
                        False,
                        points,
                        2
                    )

            if agent.goal is not None:

                pygame.draw.circle(
                    self.screen,
                    agent.color,
                    self.cell_center(agent.goal),
                    8, 2
                )

        for agent in self.engine.agents:

            center = self.cell_center(
                agent.position
            )

            pygame.draw.circle(
                self.screen,
                agent.color,
                center, 7
            )

            if agent.status == "WAITING":

                pygame.draw.circle(
                    self.screen,
                    (255, 60, 60),
                    center, 10, 2
                )

            elif agent.status == "GOAL_REACHED":

                pygame.draw.circle(
                    self.screen,
                    (255, 255, 255),
                    center, 10, 1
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
            "MISSION TELEMETRY",
            x, self.header_height + 12,
            (0, 180, 255)
        )

        stats = self.engine.get_statistics()

        metrics = [
            f"Completed: {stats['goals_reached']}"
            f"/{stats['agents']}",

            f"Total moves: {stats['total_steps']}",

            f"Coverage: {stats['coverage_percentage']}%",

            f"Blocked moves: {stats['prevented_collisions']}",

            f"Replans: {stats['replanning_attempts']}",

            f"Successful: {stats['successful_replans']}",

            f"Failed: {stats['failed_replans']}",

            f"Waiting: {stats['currently_waiting']}"
        ]

        y = self.header_height + 38

        for metric in metrics:

            self.write(metric, x, y)
            y += 19

        y += 12

        self.write(
            "AGENT STATUS",
            x, y,
            (0, 180, 255)
        )

        y += 25

        for agent in self.engine.agents:

            self.write(
                f"{agent.agent_id} | {agent.status}",
                x, y, agent.color
            )

            y += 18

        y += 15

        self.write(
            "1: 3 agents | 2: 5 agents",
            x, y
        )

        self.write(
            "3: 8 agents | 4: 10 agents",
            x, y + 18
        )

        self.write(
            f"+/- Speed | {self.move_interval} ms",
            x, y + 36
        )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                self.running = False

            elif event.type == pygame.KEYDOWN:

                key = event.key

                if key == pygame.K_ESCAPE:

                    self.running = False

                elif key == pygame.K_SPACE:

                    self.paused = not self.paused

                elif key == pygame.K_r:

                    self.reset()

                elif key == pygame.K_n:

                    self.seed += 1
                    self.reset()

                elif key == pygame.K_p:

                    self.show_paths = not self.show_paths

                elif key == pygame.K_m:

                    self.show_memory = not self.show_memory

                elif key in (
                    pygame.K_1,
                    pygame.K_2,
                    pygame.K_3,
                    pygame.K_4
                ):

                    counts = {
                        pygame.K_1: 3,
                        pygame.K_2: 5,
                        pygame.K_3: 8,
                        pygame.K_4: 10
                    }

                    self.agent_count = counts[key]

                    self.reset()

                elif key in (
                    pygame.K_EQUALS,
                    pygame.K_KP_PLUS
                ):

                    self.move_interval = max(
                        20, self.move_interval - 20
                    )

                elif key in (
                    pygame.K_MINUS,
                    pygame.K_KP_MINUS
                ):

                    self.move_interval = min(
                        1000, self.move_interval + 20
                    )

    def update(self):

        if self.paused:
            return

        if all(
            agent.status == "GOAL_REACHED"
            for agent in self.engine.agents
        ):
            return

        now = pygame.time.get_ticks()

        if now - self.last_move >= self.move_interval:

            self.engine.update()

            self.last_move = now

    def run(self):

        while self.running:

            self.handle_events()

            if not self.running:
                break

            self.update()

            self.screen.fill(
                CONFIG.BACKGROUND_COLOR
            )

            self.draw_header()
            self.draw_world()
            self.draw_agents()
            self.draw_sidebar()

            pygame.display.flip()

            self.clock.tick(CONFIG.FPS)

        print("\nVIGILANTE MULTI-AGENT SESSION REPORT")

        print(f"seed: {self.seed}")

        for key, value in self.engine.get_statistics().items():

            print(f"{key}: {value}")

        pygame.quit()