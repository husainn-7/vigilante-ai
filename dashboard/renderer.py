import pygame

from core.config import CONFIG
from agents.agent import Agent


class SimulationRenderer:

    def __init__(self, world):

        pygame.init()

        self.world = world

        self.cell_size = CONFIG.CELL_SIZE
        self.header_height = 130

        self.width = world.width * self.cell_size

        self.height = (
            world.height * self.cell_size
            + self.header_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "VIGILANTE AI | Intelligent Navigation"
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

        self.show_search = True

        self.agent = self.spawn_agent()

        self.move_interval = 100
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

    def cell_rect(self, x, y):

        return pygame.Rect(
            x * self.cell_size,
            y * self.cell_size + self.header_height,
            self.cell_size,
            self.cell_size
        )

    def cell_center(self, position):

        x, y = position

        return (
            x * self.cell_size + self.cell_size // 2,
            y * self.cell_size
            + self.cell_size // 2
            + self.header_height
        )

    def draw_header(self):

        title = self.title_font.render(
            "VIGILANTE AI",
            True,
            (0, 180, 255)
        )

        self.screen.blit(title, (15, 8))

        stats = self.agent.get_statistics()

        status = (
            "PAUSED"
            if self.paused
            else stats["status"]
        )

        lines = [
            (
                f"MODE: {stats['mode']}"
                f" | STATUS: {status}"
                f" | ALGORITHM: {stats['algorithm'].upper()}"
            ),
            (
                f"POSITION: {stats['position']}"
                f" | GOAL: {stats['goal']}"
                f" | STEPS: {stats['steps']}"
                f" | REMAINING: {stats['remaining_steps']}"
            )
        ]

        result = self.agent.search_result

        if result:

            lines.append(
                f"PATH: {result['path_length']}"
                f" | SEARCHED: {result['nodes_explored']}"
                f" | TIME: {result['execution_ms']} ms"
            )

        else:

            lines.append(
                "SELECT A DESTINATION TO BEGIN PATHFINDING"
            )

        lines.append(
            "CLICK: GOAL | 1: A* | 2: DIJKSTRA | E: EXPLORE"
            " | V: SEARCH | R: RESET"
        )

        for i, line in enumerate(lines):

            surface = self.info_font.render(
                line,
                True,
                (160, 175, 190)
            )

            self.screen.blit(
                surface,
                (15, 40 + i * 20)
            )

    def draw_world(self):

        result = self.agent.search_result

        explored = (
            result["explored"]
            if result and self.show_search
            else set()
        )

        for y in range(self.world.height):

            for x in range(self.world.width):

                rect = self.cell_rect(x, y)

                if not self.world.is_walkable(x, y):

                    color = CONFIG.OBSTACLE_COLOR

                elif (x, y) in explored:

                    color = (22, 42, 65)

                elif (x, y) in self.agent.visited:

                    color = (12, 48, 65)

                else:

                    color = CONFIG.BACKGROUND_COLOR

                pygame.draw.rect(
                    self.screen,
                    color,
                    rect
                )

                pygame.draw.rect(
                    self.screen,
                    CONFIG.GRID_COLOR,
                    rect,
                    1
                )

    def draw_path(self):

        if not self.agent.path:
            return

        points = [
            self.cell_center(self.agent.position)
        ]

        points.extend(
            self.cell_center(position)
            for position in self.agent.path
        )

        if len(points) > 1:

            pygame.draw.lines(
                self.screen,
                (0, 180, 255),
                False,
                points,
                3
            )

    def draw_goal(self):

        if self.agent.goal is None:
            return

        center = self.cell_center(
            self.agent.goal
        )

        color = (
            (255, 70, 70)
            if self.agent.status == "UNREACHABLE"
            else (0, 220, 120)
        )

        pygame.draw.circle(
            self.screen,
            color,
            center,
            self.cell_size // 3,
            2
        )

        pygame.draw.circle(
            self.screen,
            color,
            center,
            4
        )

    def draw_agent(self):

        center = self.cell_center(
            self.agent.position
        )

        pygame.draw.circle(
            self.screen,
            (0, 60, 90),
            center,
            self.cell_size // 2 - 2
        )

        pygame.draw.circle(
            self.screen,
            self.agent.color,
            center,
            self.cell_size // 3
        )

    def handle_mouse(self, position):

        mx, my = position

        if my < self.header_height:
            return

        x = mx // self.cell_size

        y = (
            my - self.header_height
        ) // self.cell_size

        if self.world.is_walkable(x, y):

            self.agent.set_goal((x, y))

            self.last_move = pygame.time.get_ticks()

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                self.running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    self.handle_mouse(event.pos)

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    self.running = False

                elif event.key == pygame.K_SPACE:

                    self.paused = not self.paused

                elif event.key == pygame.K_1:

                    self.agent.set_algorithm("astar")

                elif event.key == pygame.K_2:

                    self.agent.set_algorithm("dijkstra")

                elif event.key == pygame.K_e:

                    self.agent.enable_exploration()

                elif event.key == pygame.K_v:

                    self.show_search = not self.show_search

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

            self.screen.fill(
                CONFIG.BACKGROUND_COLOR
            )

            self.draw_header()
            self.draw_world()
            self.draw_path()
            self.draw_goal()
            self.draw_agent()

            pygame.display.flip()

            self.clock.tick(CONFIG.FPS)

        print("\nAGENT SESSION REPORT")

        for key, value in self.agent.get_statistics().items():

            print(f"{key}: {value}")

        if self.agent.search_result:

            print("\nPATHFINDING REPORT")

            for key, value in self.agent.search_result.items():

                if key not in ("path", "explored"):

                    print(f"{key}: {value}")

        pygame.quit()