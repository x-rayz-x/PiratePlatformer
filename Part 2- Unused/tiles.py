import pygame

# create a tile
class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
        # x and y size for the image
        self.image = pygame.Surface((size, size))
        self.image.fill('grey')
        self.rect = self.image.get_rect( topleft = pos)
    
    def update(self, x_shift):
        self.rect.x += x_shift