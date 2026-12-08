import pygame


class World:
    TILE_SIZE = 50
    FLOOR = 0
    WALL = 1

    # In each of the methods, self references the instance of
    # the class that invoked the method.

    def __init__(self):
        # A two-dimensional list is a list that contains one or
        # more lists.

        # 12 rows and 16 columns
        # 0 is a floor tile
        # 1 is a wall tile
        self.tile_map = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
        ]

        floor_surface = pygame.Surface((self.TILE_SIZE, self.TILE_SIZE))
        floor_surface.fill((35, 40, 55))

        # floor_surface is the Surface on which drawing will occur.
        # floor_surface.get_rect() rectangle's position and dimensions.
        # 1 specifies how thick the outline should be in pixels.
        pygame.draw.rect(
            floor_surface,
            (48, 55, 72),
            floor_surface.get_rect(),
            1
        )

        wall_surface = pygame.Surface((self.TILE_SIZE, self.TILE_SIZE))
        wall_surface.fill((90, 95, 120))

        pygame.draw.rect(
            wall_surface,
            (145, 150, 175),
            wall_surface.get_rect(),
            3
        )

        self.tile_images = {
            self.FLOOR: floor_surface,
            self.WALL: wall_surface
        }

        self.walls = []

        for row_index, row in enumerate(self.tile_map):
            for column, tile_id in enumerate(row):
                if tile_id == self.WALL:
                    x = column * self.TILE_SIZE
                    y = row_index * self.TILE_SIZE

                    self.walls.append(
                        pygame.Rect(x, y, self.TILE_SIZE, self.TILE_SIZE)
                    )

    def draw(self, screen):
        for row_index, row in enumerate(self.tile_map):
            for column, tile_id in enumerate(row):
                tile_surface = self.tile_images[tile_id]

                position = (
                    column * self.TILE_SIZE,
                    row_index * self.TILE_SIZE
                )

                screen.blit(tile_surface, position)