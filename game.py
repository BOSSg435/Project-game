import pygame
import random
import sys
from player import Player
from bullet import Bullet
from meteor import Meteor

# ================= НАСТРОЙКИ =================

WIDTH = 800
HEIGHT = 600
FPS = 60

PLAYER_SPEED = 6
BULLET_SPEED = -10
METEOR_MIN_SPEED = 2
METEOR_MAX_SPEED = 6

SPAWN_TIME = 900
LIVES = 3

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)

# ================= ИНИЦИАЛИЗАЦИЯ =================

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Meteor Shooter")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# ================= СПРАЙТЫ =================

player_img = pygame.image.load(
r"C:\Users\Maxim\Pictures\game\spaceship.png"
).convert_alpha()

player_img = pygame.transform.scale(player_img,(70,70))

meteor_img = pygame.image.load(
r"C:\Users\Maxim\Pictures\game\meteor.png"
).convert_alpha()

meteor_img = pygame.transform.scale(meteor_img,(60,60))

bullet_img = pygame.Surface((6,18))
bullet_img.fill(WHITE)

# ================= КЛАССЫ =================
# Классы Player, Bullet, Meteor импортируются из отдельных файлов

# ================= ФУНКЦИИ =================

def draw_text(text,x,y,color=WHITE):

    img = font.render(text,True,color)
    screen.blit(img,(x,y))


def collisions(player,meteors):

    score = 0
    hit = False

    for bullet in player.bullets[:]:

        for meteor in meteors[:]:

            if bullet.rect.colliderect(meteor.rect):

                if bullet in player.bullets:
                    player.bullets.remove(bullet)

                if meteor in meteors:
                    meteors.remove(meteor)

                score += 10
                break

    for meteor in meteors[:]:

        if meteor.rect.colliderect(player.rect):

            meteors.remove(meteor)
            hit = True

    return hit,score


# ================= ИГРА =================

def game():
    player = Player(player_img, screen, WIDTH, HEIGHT, PLAYER_SPEED, Bullet, bullet_img)
    meteors = []

    score = 0
    lives = LIVES
    game_over = False

    pygame.time.set_timer(pygame.USEREVENT+1,SPAWN_TIME)

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE and not game_over:
                    player.shoot()

                if event.key == pygame.K_r and game_over:
                    return

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            if event.type == pygame.USEREVENT+1 and not game_over:

                meteors.append(Meteor(meteor_img, WIDTH, HEIGHT, METEOR_MIN_SPEED, METEOR_MAX_SPEED))

        if not game_over:

            keys = pygame.key.get_pressed()

            if keys[pygame.K_LEFT]:
                player.move(-PLAYER_SPEED)

            if keys[pygame.K_RIGHT]:
                player.move(PLAYER_SPEED)

            player.update(BULLET_SPEED)

            for meteor in meteors[:]:

                meteor.update()

                if meteor.rect.top > HEIGHT:
                    meteors.remove(meteor)

            hit,add = collisions(player,meteors)

            score += add

            if hit:

                lives -= 1

                if lives <= 0:
                    game_over = True

        screen.fill(BLACK)

        player.draw()

        for meteor in meteors:
            meteor.draw(screen)

        draw_text(f"Score: {score}",10,10)
        draw_text(f"Lives: {lives}",10,40)

        if game_over:

            draw_text("GAME OVER",WIDTH//2-100,HEIGHT//2-40,RED)
            draw_text("Press R to restart",WIDTH//2-120,HEIGHT//2)

        pygame.display.flip()
        clock.tick(FPS)


# ================= ЗАПУСК =================

while True:
    game()