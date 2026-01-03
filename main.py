import pygame
import random
import sys
import os

pygame.init()

# ---------------- CONFIG ----------------
WIDTH, HEIGHT = 800, 600
FPS = 60

SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 60, 60
ENEMY_WIDTH, ENEMY_HEIGHT = 50, 50
BULLET_WIDTH, BULLET_HEIGHT = 5, 10

WHITE = (255, 255, 255)
RED = (255, 0, 0)

ASSETS = "assets"

# ---------------- WINDOW ----------------
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()

# ---------------- ASSETS ----------------
def load_image(name, size):
    path = os.path.join(ASSETS, name)
    if not os.path.exists(path):
        print(f"❌ Missing asset: {path}")
        pygame.quit()
        sys.exit()
    return pygame.transform.scale(pygame.image.load(path), size)

background = load_image("background.jpeg", (WIDTH, HEIGHT))
spaceship = load_image("spaceship.png", (SPACESHIP_WIDTH, SPACESHIP_HEIGHT))
enemy_img = load_image("enemyship.png", (ENEMY_WIDTH, ENEMY_HEIGHT))

font = pygame.font.SysFont("comicsans", 30)
game_over_font = pygame.font.SysFont("comicsans", 64)

# ---------------- DRAW ----------------
def draw_window(player, bullets, enemies, score, start_ticks):
    WIN.blit(background, (0, 0))
    WIN.blit(spaceship, player.topleft)

    for bullet in bullets:
        pygame.draw.rect(WIN, RED, bullet)

    for enemy in enemies:
        WIN.blit(enemy_img, enemy.topleft)

    score_text = font.render(f"Score: {score}", True, WHITE)
    time_text = font.render(
        f"Time: {(pygame.time.get_ticks() - start_ticks)//1000}s",
        True,
        WHITE
    )

    WIN.blit(score_text, (10, 10))
    WIN.blit(time_text, (WIDTH - 160, 10))
    pygame.display.update()

# ---------------- GAME OVER ----------------
def game_over(score):
    while True:
        WIN.blit(background, (0, 0))

        WIN.blit(
            game_over_font.render("GAME OVER", True, WHITE),
            (WIDTH//2 - 200, HEIGHT//2 - 100)
        )
        WIN.blit(
            font.render(f"Your Score: {score}", True, WHITE),
            (WIDTH//2 - 100, HEIGHT//2 - 10)
        )
        WIN.blit(
            font.render("R = Restart | Q = Quit", True, WHITE),
            (WIDTH//2 - 130, HEIGHT//2 + 40)
        )

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return "restart"
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# ---------------- MAIN ----------------
def main():
    player = pygame.Rect(
        WIDTH//2 - SPACESHIP_WIDTH//2,
        HEIGHT - SPACESHIP_HEIGHT - 10,
        SPACESHIP_WIDTH,
        SPACESHIP_HEIGHT
    )

    bullets = []
    enemies = []

    bullet_speed = 7
    enemy_speed = 3
    shoot_delay = 0
    score = 0

    start_ticks = pygame.time.get_ticks()

    running = True
    while running:
        clock.tick(FPS)
        shoot_delay += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= 5
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += 5
        if keys[pygame.K_UP] and player.top > 0:
            player.y -= 5
        if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
            player.y += 5

        if keys[pygame.K_SPACE] and shoot_delay > 10:
            bullets.append(
                pygame.Rect(player.centerx, player.y, BULLET_WIDTH, BULLET_HEIGHT)
            )
            shoot_delay = 0

        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.bottom < 0:
                bullets.remove(bullet)

        if random.randint(0, 60) == 1:
            enemies.append(
                pygame.Rect(
                    random.randint(0, WIDTH - ENEMY_WIDTH),
                    -ENEMY_HEIGHT,
                    ENEMY_WIDTH,
                    ENEMY_HEIGHT
                )
            )

        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.top > HEIGHT:
                enemies.remove(enemy)

        for enemy in enemies[:]:
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 1
                    break

        for enemy in enemies:
            if enemy.colliderect(player):
                result = game_over(score)
                if result == "restart":
                    return
                else:
                    running = False

        draw_window(player, bullets, enemies, score, start_ticks)

# ---------------- LOOP ----------------
while True:
    main()
