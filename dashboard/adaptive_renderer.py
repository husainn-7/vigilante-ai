import pygame

from core.config import CONFIG
from environment.grid_world import GridWorld
from simulation.adaptive_engine import AdaptiveSimulationEngine
from dashboard.multi_renderer import MultiAgentRenderer


class AdaptiveRenderer(MultiAgentRenderer):

    def __init__(self):

        self.events_enabled = True

        super().__init__()

        pygame.display.set_caption(
            "VIGILANTE AI | Adaptive Intelligence"
        )

        self.move_interval = 250

    def reset(self):

        self.world = GridWorld(seed=self.seed)

        self.engine = AdaptiveSimulationEngine(
            self.world,
            agent_count=self.agent_count,
            seed=self.seed,
            event_interval=5
        )

        self.engine.assign_all_goals()

        self.last_move = pygame.time.get_ticks()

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
            f"ADAPTIVE SIMULATION | {status}",
            15, 42
        )

        self.write(
            f"AGENTS: {stats['agents']} | "
            f"TICKS: {stats['ticks']} | "
            f"COMPLETION: {stats['completion_percentage']}% | "
            f"EVENTS: {stats['total_events']}",
            15, 65
        )

        self.write(
            "B: EVENT | T: AUTO EVENTS | CLICK: OBSTACLE"
            " | SPACE: PAUSE | R: RESET",
            15, 88
        )

    def draw_world(self):

        super().draw_world()

        for x, y in self.engine.event_engine.dynamic_obstacles:

            rect = pygame.Rect(
                x * self.cell_size,
                y * self.cell_size + self.header_height,
                self.cell_size,
                self.cell_size
            )

            pygame.draw.rect(
                self.screen,
                (150, 35, 45),
                rect
            )

            pygame.draw.rect(
                self.screen,
                (255, 70, 80),
                rect,
                2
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

        stats = self.engine.get_statistics()

        y = self.header_height + 12

        self.write(
            "ADAPTIVE TELEMETRY",
            x, y,
            (0, 180, 255)
        )

        y += 27

        metrics = [
            f"Completed: {stats['goals_reached']}/{stats['agents']}",
            f"Total moves: {stats['total_steps']}",
            f"Blocked moves: {stats['prevented_collisions']}",
            f"Replans: {stats['replanning_attempts']}",
            f"Successful: {stats['successful_replans']}",
            f"Failed: {stats['failed_replans']}",
            f"Environmental: {stats['environmental_replans']}",
            f"Active obstacles: {stats['active_dynamic_obstacles']}",
            f"Auto events: {'ON' if self.events_enabled else 'OFF'}"
        ]

        for metric in metrics:

            self.write(metric, x, y)
            y += 18

        y += 12

        self.write(
            "ENVIRONMENTAL EVENT LOG",
            x, y,
            (0, 180, 255)
        )

        y += 25

        recent_events = (
            self.engine.event_engine.events[-6:]
        )

        for event in recent_events:

            created = (
                event["type"] == "OBSTACLE_CREATED"
            )

            color = (
                (255, 80, 90)
                if created
                else (0, 220, 120)
            )

            action = "ADDED" if created else "REMOVED"

            self.write(
                f"T{event['tick']} | {action} "
                f"{event['position']}",
                x, y, color
            )

            y += 18

        y += 15

        self.write(
            "AGENT POPULATION",
            x, y,
            (0, 180, 255)
        )

        self.write(
            "1: 3 | 2: 5 | 3: 8 | 4: 10",
            x, y + 22
        )

        self.write(
            f"Speed: {self.move_interval} ms",
            x, y + 42
        )

    def toggle_obstacle(self, mouse_position):

        mx, my = mouse_position

        if my < self.header_height:
            return

        if mx >= self.grid_width:
            return

        x = mx // self.cell_size

        y = (
            my - self.header_height
        ) // self.cell_size

        position = (x, y)

        events = self.engine.event_engine

        if position in events.dynamic_obstacles:

            events.remove_obstacle(
                position,
                self.engine.tick_count
            )

        else:

            events.add_obstacle(
                position,
                self.engine.agents,
                self.engine.tick_count
            )

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                self.running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    self.toggle_obstacle(event.pos)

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

                elif key == pygame.K_b:

                    self.engine.event_engine.generate_event(
                        self.engine.agents,
                        self.engine.tick_count
                    )

                elif key == pygame.K_t:

                    self.events_enabled = (
                        not self.events_enabled
                    )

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
                        20,
                        self.move_interval - 20
                    )

                elif key in (
                    pygame.K_MINUS,
                    pygame.K_KP_MINUS
                ):

                    self.move_interval = min(
                        1000,
                        self.move_interval + 20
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

            self.engine.event_interval = (
                5 if self.events_enabled else float("inf")
            )

            self.engine.update()

            self.last_move = now
            