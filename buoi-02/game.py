"""Buoi 2 — Bat sao roi."""
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buoi 2 - Bat sao")
clock = pygame.time.Clock()

x, y, size, speed = 375, 520, 50, 6
star_size, star_speed = 30, 4
star_x = random.randint(0, WIDTH - star_size)
star_y = -star_size
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    x = max(0, min(x, WIDTH - size))

    star_y += star_speed
    if star_y > HEIGHT:
        star_y = -star_size
        star_x = random.randint(0, WIDTH - star_size)

    player = pygame.Rect(x, y, size, size)
    star = pygame.Rect(star_x, star_y, star_size, star_size)
    if player.colliderect(star):
        print("Bat duoc!")
        star_y = -star_size
        star_x = random.randint(0, WIDTH - star_size)

    screen.fill((20, 24, 48))
    pygame.draw.rect(screen, (80, 200, 255), player)
    pygame.draw.ellipse(screen, (255, 220, 50), star)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
