import pygame

from core.config import CONFIG
from agents.agent import Agent


class SimulationRenderer:

    def __init__(self, world):

        pygame.init()

        self.world = world
        self.cell_size = CONFIG.CELL_SIZE
        self.header_height = 100

        self.width = world.width * self.cell_size
        self.height = (
            world.height * self.cell_size
            + self.header_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "VIGILANTE AI | Autonomous Simulation"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "consolas", 24, bold=True
        )

        self.info_font = pygame.font.SysFont(
            "consolas", 14
        )

        self.running = True
        self.paused = False

        self.agent = self.spawn_agent()

        self.move_interval = 150
        self.last_move = pygame.time.get_ticks()

    def spawn_agent(self):

        for y in range(self.world.height):

            for x in range(self.world.width):

                if self.world.is_walkable(x, y):

                    return Agent(
                        "AGENT-001",
                        self.world,
                        x,
                        y
                    )

        raise RuntimeError("No valid spawn position.")

    def draw_header(self):

        title = self.title_font.render(
            "VIGILANTE AI",
            True,
            (0, 180, 255)
        )

        self.screen.blit(title, (15, 10))

        stats = self.agent.get_statistics()

        status = (
            "PAUSED"
            if self.paused
            else stats["status"]
        )

        lines = [
            (
                f"AGENT: {stats['agent_id']}"
                f" | STATUS: {status}"
                f" | POSITION: {stats['position']}"
            ),
            (
                f"STEPS: {stats['steps']}"
                f" | EXPLORED: {stats['unique_cells']}"
                f" | SPACE: PAUSE | R: RESET"
            )
        ]

        for i, line in enumerate(lines):

            surface = self.info_font.render(
                line,
                True,
                (160, 175, 190)
            )

            self.screen.blit(
                surface,
                (15, 45 + i * 22)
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

                    pygame.draw.rect(
                        self.screen,
                        CONFIG.OBSTACLE_COLOR,
                        rect
                    )

                elif (x, y) in self.agent.visited:

                    pygame.draw.rect(
                        self.screen,
                        (12, 48, 65),
                        rect
                    )

                pygame.draw.rect(
                    self.screen,
                    CONFIG.GRID_COLOR,
                    rect,
                    1
                )

    def draw_agent(self):

        center_x = (
            self.agent.x * self.cell_size
            + self.cell_size // 2
        )

        center_y = (
            self.agent.y * self.cell_size
            + self.cell_size // 2
            + self.header_height
        )

        pygame.draw.circle(
            self.screen,
            (0, 60, 90),
            (center_x, center_y),
            self.cell_size // 2 - 2
        )

        pygame.draw.circle(
            self.screen,
            self.agent.color,
            (center_x, center_y),
            self.cell_size // 3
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

                    self.world.generate_obstacles()
                    self.agent = self.spawn_agent()
                    self.last_move = pygame.time.get_ticks()

    def update(self):

        if self.paused:
            return

        current_time = pygame.time.get_ticks()

        if current_time - self.last_move >= self.move_interval:

            self.agent.update()

            self.last_move = current_time

    def run(self):

        while self.running:

            self.handle_events()

            self.update()

            self.screen.fill(CONFIG.BACKGROUND_COLOR)

            self.draw_header()
            self.draw_world()
            self.draw_agent()

            pygame.display.flip()

            self.clock.tick(CONFIG.FPS)

        print("\nAGENT SESSION REPORT")

        for key, value in self.agent.get_statistics().items():

            print(f"{key}: {value}")

        pygame.quit()