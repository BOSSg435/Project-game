import pygame

class Bullet:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, bullet_speed):
        self.rect.y += bullet_speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)
