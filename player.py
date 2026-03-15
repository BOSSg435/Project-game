import pygame

class Player:
    def __init__(self, image, screen, width, height, player_speed, bullet_class, bullet_img):
        self.image = image
        self.screen = screen
        self.WIDTH = width
        self.HEIGHT = height
        self.PLAYER_SPEED = player_speed
        self.bullet_class = bullet_class
        self.bullet_img = bullet_img
        self.rect = self.image.get_rect()
        self.rect.centerx = self.WIDTH // 2
        self.rect.bottom = self.HEIGHT - 20
        self.bullets = []

    def move(self, dx):
        self.rect.x += dx
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > self.WIDTH:
            self.rect.right = self.WIDTH

    def shoot(self):
        bullet = self.bullet_class(self.rect.centerx, self.rect.top, self.bullet_img)
        self.bullets.append(bullet)

    def update(self, bullet_speed):
        for bullet in self.bullets[:]:
            bullet.update(bullet_speed)
            if bullet.rect.bottom < 0:
                self.bullets.remove(bullet)

    def draw(self):
        self.screen.blit(self.image, self.rect)
        for bullet in self.bullets:
            bullet.draw(self.screen)
