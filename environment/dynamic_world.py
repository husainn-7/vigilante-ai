class DynamicWorld:

    def __init__(self, world, occupied):

        self.world = world
        self.occupied = set(occupied)

        self.width = world.width
        self.height = world.height

    def is_walkable(self, x, y):

        return (
            self.world.is_walkable(x, y)
            and (x, y) not in self.occupied
        )

    def get_neighbors(self, x, y):

        return [
            position
            for position in self.world.get_neighbors(x, y)
            if position not in self.occupied
        ]