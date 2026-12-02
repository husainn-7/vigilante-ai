from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationConfig:
    GRID_WIDTH: int = 30
    GRID_HEIGHT: int = 20

    CELL_SIZE: int = 30
    FPS: int = 30

    OBSTACLE_DENSITY: float = 0.15
    RANDOM_SEED: int = 42

    EMPTY: int = 0
    OBSTACLE: int = 1

    BACKGROUND_COLOR: tuple = (12, 16, 23)
    GRID_COLOR: tuple = (35, 45, 58)
    OBSTACLE_COLOR: tuple = (85, 100, 115)
    AGENT_COLOR: tuple = (0, 180, 255)
    GOAL_COLOR: tuple = (0, 220, 120)


CONFIG = SimulationConfig()