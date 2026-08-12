"""Buoi 7 — Ve dep hon (khong bat buoc can anh)."""
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Buoi 7 - Nhan vat dep hon")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)
title_font = pygame.font.SysFont(None, 90)
GAME_NAME = "Sao Roi"


def draw_player(surface, px, py, color=(80, 200, 255)):
    pygame.draw.rect(surface, color, (px + 10, py + 15, 30, 30))
    pygame.draw.polygon(surface, (255, 255, 255), [(px + 25, py), (px + 10, py + 18), (px + 40, py + 18)])
    pygame.draw.circle(surface, (40, 80, 140), (px + 25, py + 28), 6)


def new_star():
    return {"x": random.randint(0, WIDTH - 30), "y": random.randint(-400, -30), "speed": random.uniform(2.5, 4.5), "size": 30}


def new_rock():
    return {"x": random.randint(0, WIDTH - 40), "y": random.randint(-500, -40), "speed": random.uniform(3.0, 5.0), "size": 40}


def start_round():
    return 375, 0, 3, [new_star() for _ in range(3)], [new_rock() for _ in range(1)]


x, score, lives, stars, rocks = start_round()
y, size, speed, best, state = 520, 50, 6, 0, "menu"
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state == "menu":
                x, score, lives, stars, rocks = start_round()
                state = "playing"
            elif state == "game_over":
                state = "menu"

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
            if player.colliderect(pygame.Rect(star["x"], star["y"], star["size"], star["size"])):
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
            if player.colliderect(pygame.Rect(rock["x"], rock["y"], rock["size"], rock["size"])):
                lives -= 1
                rock.update(new_rock())
                if lives <= 0:
                    state = "game_over"

    screen.fill((12, 16, 36))
    for i in range(40):
        pygame.draw.circle(screen, (80, 90, 120), ((i * 97) % WIDTH, (i * 53) % HEIGHT), 1)

    if state == "menu":
        title = title_font.render(GAME_NAME, True, (255, 220, 100))
        tip = font.render("Nhan SPACE de bat dau", True, (230, 230, 230))
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
        screen.blit(tip, (WIDTH // 2 - tip.get_width() // 2, 320))
        draw_player(screen, WIDTH // 2 - 25, 400)
    else:
        color = (80, 200, 255) if lives > 1 else (255, 160, 80)
        draw_player(screen, x, y, color)
        for star in stars:
            pygame.draw.ellipse(screen, (255, 220, 50), (star["x"], star["y"], star["size"], star["size"]))
        for rock in rocks:
            pygame.draw.rect(screen, (220, 60, 60), (rock["x"], rock["y"], rock["size"], rock["size"]), border_radius=8)
        screen.blit(font.render(f"Diem: {score}", True, (255, 255, 255)), (20, 20))
        screen.blit(font.render(f"Mang: {lives}", True, (255, 180, 180)), (20, 70))
        screen.blit(font.render(f"Best: {best}", True, (180, 220, 255)), (20, 120))
        if state == "game_over":
            over = big_font.render("GAME OVER", True, (255, 80, 80))
            tip = font.render("SPACE: ve menu", True, (230, 230, 230))
            screen.blit(over, (WIDTH // 2 - over.get_width() // 2, 220))
            screen.blit(tip, (WIDTH // 2 - tip.get_width() // 2, 300))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
