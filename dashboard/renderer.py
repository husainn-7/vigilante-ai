import pygame

from core.config import CONFIG


class SimulationRenderer:

    def __init__(self, world):

        pygame.init()

        self.world = world
        self.cell_size = CONFIG.CELL_SIZE
        self.header_height = 80

        self.width = world.width * self.cell_size

        self.height = (
            world.height * self.cell_size
            + self.header_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "VIGILANTE AI | Simulation Engine"
        )

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(
            "consolas", 24, bold=True
        )

        self.info_font = pygame.font.SysFont(
            "consolas", 14
        )

        self.running = True

    def draw_header(self):

        title = self.title_font.render(
            "VIGILANTE AI",
            True,
            (0, 180, 255)
        )

        self.screen.blit(title, (15, 12))

        stats = self.world.get_statistics()

        info = (
            f"GRID: {self.world.width}x{self.world.height}"
            f" | OBSTACLES: {stats['obstacles']}"
            f" | WALKABLE: {stats['walkable_cells']}"
        )

        info_surface = self.info_font.render(
            info,
            True,
            (160, 175, 190)
        )

        self.screen.blit(info_surface, (15, 45))

        pygame.draw.line(
            self.screen,
            CONFIG.GRID_COLOR,
            (0, self.header_height - 1),
            (self.width, self.header_height - 1)
        )

    def draw_world(self):

        for y in range(self.world.height):

            for x in range(self.world.width):

                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size + self.header_height,
                    self.cell_size,
                    self.cell_size
                )

                if self.world.grid[y, x] == CONFIG.OBSTACLE:

                    pygame.draw.rect(
                        self.screen,
                        CONFIG.OBSTACLE_COLOR,
                        rect
                    )

                pygame.draw.rect(
                    self.screen,
                    CONFIG.GRID_COLOR,
                    rect,
                    1
                )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                elif event.key == pygame.K_r:
                    self.world.generate_obstacles()

    def run(self):

        while self.running:

            self.handle_events()

            self.screen.fill(
                CONFIG.BACKGROUND_COLOR
            )

            self.draw_header()
            self.draw_world()

            pygame.display.flip()

            self.clock.tick(CONFIG.FPS)

        pygame.quit()