import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, color, image_path):
        super().__init__()

        # Prepare the image once; convert_alpha keeps any transparency in it.
        loaded_image = pygame.image.load(image_path).convert_alpha()

        # The picture the Group draws for the enemy.
        self.image = pygame.transform.scale(loaded_image, (size, size))

        # Gives the picture's position and is also used for collision checks.
        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, keys, dt, screen_width, screen_height, walls):
        pass