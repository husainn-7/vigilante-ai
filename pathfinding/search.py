import heapq
import time


class PathfindingEngine:

    @staticmethod
    def heuristic(current, goal):

        return (
            abs(current[0] - goal[0])
            + abs(current[1] - goal[1])
        )

    @staticmethod
    def reconstruct_path(came_from, current):

        path = [current]

        while current in came_from:

            current = came_from[current]
            path.append(current)

        path.reverse()

        return path

    @classmethod
    def search(cls, world, start, goal, algorithm="astar"):

        if algorithm not in ("astar", "dijkstra"):
            raise ValueError("Unsupported algorithm.")

        if not world.is_walkable(*start):
            raise ValueError("Invalid start position.")

        if not world.is_walkable(*goal):
            raise ValueError("Invalid goal position.")

        start_time = time.perf_counter()

        frontier = [(0, 0, start)]

        came_from = {}
        costs = {start: 0}
        expanded = set()

        path = []

        while frontier:

            _, current_cost, current = heapq.heappop(
                frontier
            )

            if current_cost != costs[current]:
                continue

            if current in expanded:
                continue

            expanded.add(current)

            if current == goal:

                path = cls.reconstruct_path(
                    came_from, current
                )

                break

            for neighbor in world.get_neighbors(*current):

                new_cost = current_cost + 1

                if new_cost < costs.get(
                    neighbor, float("inf")
                ):

                    costs[neighbor] = new_cost

                    came_from[neighbor] = current

                    heuristic = (
                        cls.heuristic(neighbor, goal)
                        if algorithm == "astar"
                        else 0
                    )

                    priority = new_cost + heuristic

                    heapq.heappush(
                        frontier,
                        (priority, new_cost, neighbor)
                    )

        elapsed = (
            time.perf_counter() - start_time
        ) * 1000

        return {
            "algorithm": algorithm,
            "success": bool(path),
            "path": path,
            "path_length": len(path) - 1 if path else None,
            "nodes_explored": len(expanded),
            "execution_ms": round(elapsed, 4),
            "explored": expanded
        }