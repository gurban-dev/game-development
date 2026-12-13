import pygame


class Enemy(pygame.sprite.Sprite):
    # x and y are the starting coordinates of the image's top-left
    # corner.
    def __init__(self, x, y, size, color, image_path):
        super().__init__()

        # Prepare the image once; convert_alpha keeps any transparency in it.
        loaded_image = pygame.image.load(image_path).convert_alpha()

        # The picture the Group draws for the enemy.
        self.image = pygame.transform.scale(loaded_image, (size, size))

        # Gives the picture's position and is also used for collision checks.
        # Place the top-left corner of the rectangle at (x, y).
        self.rect = self.image.get_rect(topleft=(x, y))

        # Use pygame.Vector2(x, y) when you want to implement two-dimensional
        # movement.
        self.position = pygame.Vector2(x, y)
        self.speed = 80
        self.direction = 1

        # Define the left and right boundaries within which
        # an enemy is allowed to move.

        # If the enemy start at x = 200:
        # Left boundary = 140
        # Right boundary = 260
        # Total patrol distance = 120 pixels

        # In this case, the enemy cannot move further left than
        # position 140 and cannot further right than position
        # 260.
        self.left_limit = x - 60
        self.right_limit = x + 60

        # The 60 limits the size of the distance that the enemy
        # patrols.

    def update(self, keys, dt, screen_width, screen_height, walls):
        previous_x = self.position.x
        self.position.x += self.direction * self.speed * dt
        self.rect.x = round(self.position.x)

        for wall in walls:
            if self.rect.colliderect(wall):
                self.position.x = previous_x
                self.rect.x = round(self.position.x)
                self.direction *= -1
                break

        # For the enemy to be located at the same location or
        # left of the left_limit, the enemy's x-position, it
        # would have to be less than or equal to self.left_limit.
        if self.position.x <= self.left_limit:
            self.position.x = self.left_limit

            self.direction = 1
        elif self.position.x >= self.right_limit:
            self.position.x = self.right_limit

            self.direction = -1

        self.rect.x = round(self.position.x)