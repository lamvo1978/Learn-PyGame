"""Buoi 4 — Thien thach + Game Over. SPACE: choi lai."""
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buoi 4 - Game Over")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)


def reset_faller(size=30):
    return random.randint(0, WIDTH - size), -size


x, y, size, speed, score = 375, 520, 50, 6, 0
state = "playing"
star_size, star_speed = 30, 4
rock_size, rock_speed = 40, 5
star_x, star_y = reset_faller(star_size)
rock_x, rock_y = reset_faller(rock_size)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and state == "game_over":
                state, score, x = "playing", 0, 375
                star_x, star_y = reset_faller(star_size)
                rock_x, rock_y = reset_faller(rock_size)

    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= speed
        if keys[pygame.K_RIGHT]:
            x += speed
        x = max(0, min(x, WIDTH - size))

        star_y += star_speed
        rock_y += rock_speed
        if star_y > HEIGHT:
            star_x, star_y = reset_faller(star_size)
        if rock_y > HEIGHT:
            rock_x, rock_y = reset_faller(rock_size)

        player = pygame.Rect(x, y, size, size)
        star = pygame.Rect(star_x, star_y, star_size, star_size)
        rock = pygame.Rect(rock_x, rock_y, rock_size, rock_size)
        if player.colliderect(star):
            score += 1
            star_x, star_y = reset_faller(star_size)
        if player.colliderect(rock):
            state = "game_over"

    screen.fill((20, 24, 48))
    pygame.draw.rect(screen, (80, 200, 255), (x, y, size, size))
    pygame.draw.ellipse(screen, (255, 220, 50), (star_x, star_y, star_size, star_size))
    pygame.draw.rect(screen, (220, 60, 60), (rock_x, rock_y, rock_size, rock_size))
    screen.blit(font.render(f"Diem: {score}", True, (255, 255, 255)), (20, 20))
    if state == "game_over":
        over = big_font.render("GAME OVER", True, (255, 80, 80))
        tip = font.render("Nhan SPACE de choi lai", True, (230, 230, 230))
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 220))
        screen.blit(tip, (WIDTH // 2 - tip.get_width() // 2, 300))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
