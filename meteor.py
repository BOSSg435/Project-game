import pygame
import random

class Meteor:
    def __init__(self, image, width, height, min_speed, max_speed):
        self.original_image = image
        self.image = self.original_image
        self.WIDTH = width
        self.HEIGHT = height
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, self.WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed_y = random.randint(min_speed, max_speed)
        self.speed_x = random.randint(-3, 3)
        self.angle = 0
        self.rotate_speed = random.randint(-6, 6)

    def update(self):
        self.rect.y += self.speed_y
        self.rect.x += self.speed_x
        if self.rect.left < 0 or self.rect.right > self.WIDTH:
            self.speed_x *= -1
        self.angle += self.rotate_speed
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect(center=self.rect.center)

    def draw(self, screen):
        screen.blit(self.image, self.rect)
