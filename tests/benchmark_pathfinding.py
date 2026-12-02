from environment.grid_world import GridWorld
from pathfinding.search import PathfindingEngine


def main():

    world = GridWorld()

    start = (0, 0)
    goal = (29, 19)

    print("=" * 55)
    print("VIGILANTE AI - PATHFINDING BENCHMARK")
    print("=" * 55)

    print(f"\nStart: {start}")
    print(f"Goal: {goal}")

    results = {}

    for algorithm in ("astar", "dijkstra"):

        result = PathfindingEngine.search(
            world,
            start,
            goal,
            algorithm
        )

        results[algorithm] = result

        print(f"\nALGORITHM: {algorithm.upper()}")
        print("-" * 40)

        for key, value in result.items():

            if key not in ("path", "explored"):

                print(f"{key}: {value}")

    astar = results["astar"]
    dijkstra = results["dijkstra"]

    print("\nCOMPARATIVE ANALYSIS")
    print("-" * 40)

    if astar["success"] and dijkstra["success"]:

        reduction = (
            1 - astar["nodes_explored"]
            / dijkstra["nodes_explored"]
        ) * 100

        print(
            "Equal path lengths:",
            astar["path_length"] == dijkstra["path_length"]
        )

        print(
            f"A* search space reduction: {reduction:.2f}%"
        )

    else:

        print("Destination unreachable by one or both searches.")

    print("\nBenchmark completed.")


if __name__ == "__main__":
    main()