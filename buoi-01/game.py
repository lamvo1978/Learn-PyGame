"""Buoi 1 — O vuong biet di. Dieu khien: mui ten."""
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buoi 1 - O vuong biet di")
clock = pygame.time.Clock()

x, y, size, speed = 400, 300, 50, 5
color = (255, 200, 0)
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
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    x = max(0, min(x, WIDTH - size))
    y = max(0, min(y, HEIGHT - size))

    screen.fill((30, 30, 60))
    pygame.draw.rect(screen, color, (x, y, size, size))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
