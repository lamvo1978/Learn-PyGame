"""Buoi 5 — Nhieu sao + tang do kho."""
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buoi 5 - Do kho")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)


def new_star():
    return {
        "x": random.randint(0, WIDTH - 30),
        "y": random.randint(-400, -30),
        "speed": random.uniform(2.5, 4.5),
        "size": 30,
    }


def new_rock():
    return {
        "x": random.randint(0, WIDTH - 40),
        "y": random.randint(-500, -40),
        "speed": random.uniform(3.0, 5.0),
        "size": 40,
    }


x, y, size, speed = 375, 520, 50, 6
score, best, state = 0, 0, "playing"
stars = [new_star() for _ in range(3)]
rocks = [new_rock() for _ in range(1)]
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and state == "game_over":
                state, score, x = "playing", 0, 375
                stars = [new_star() for _ in range(3)]
                rocks = [new_rock() for _ in range(1)]

    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= speed
        if keys[pygame.K_RIGHT]:
            x += speed
        x = max(0, min(x, WIDTH - size))
        player = pygame.Rect(x, y, size, size)

        for star in stars:
            star["y"] += star["speed"]
            if star["y"] > HEIGHT:
                star.update(new_star())
            rect = pygame.Rect(star["x"], star["y"], star["size"], star["size"])
            if player.colliderect(rect):
                score += 1
                best = max(best, score)
                star.update(new_star())
                if score % 5 == 0:
                    for s in stars:
                        s["speed"] = min(s["speed"] + 0.4, 12)
                    for r in rocks:
                        r["speed"] = min(r["speed"] + 0.4, 12)

        for rock in rocks:
            rock["y"] += rock["speed"]
            if rock["y"] > HEIGHT:
                rock.update(new_rock())
            rect = pygame.Rect(rock["x"], rock["y"], rock["size"], rock["size"])
            if player.colliderect(rect):
                state = "game_over"

    screen.fill((20, 24, 48))
    pygame.draw.rect(screen, (80, 200, 255), (x, y, size, size))
    for star in stars:
        pygame.draw.ellipse(screen, (255, 220, 50), (star["x"], star["y"], star["size"], star["size"]))
    for rock in rocks:
        pygame.draw.rect(screen, (220, 60, 60), (rock["x"], rock["y"], rock["size"], rock["size"]))
    screen.blit(font.render(f"Diem: {score}", True, (255, 255, 255)), (20, 20))
    screen.blit(font.render(f"Best: {best}", True, (180, 220, 255)), (20, 70))
    if state == "game_over":
        over = big_font.render("GAME OVER", True, (255, 80, 80))
        tip = font.render("Nhan SPACE de choi lai", True, (230, 230, 230))
        screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 220))
        screen.blit(tip, (WIDTH // 2 - tip.get_width() // 2, 300))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
