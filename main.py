from environment.grid_world import GridWorld
from dashboard.renderer import SimulationRenderer


def main():

    print("=" * 50)
    print("VIGILANTE AI - SIMULATION ENGINE")
    print("=" * 50)

    world = GridWorld()

    print("\nENVIRONMENT STATISTICS")

    for key, value in world.get_statistics().items():
        print(f"{key}: {value}")

    print("\nLaunching simulation renderer...")
    print("Press R to regenerate the environment.")
    print("Press ESC to exit.")

    renderer = SimulationRenderer(world)

    renderer.run()

    print("\nSimulation terminated successfully.")


if __name__ == "__main__":
    main()