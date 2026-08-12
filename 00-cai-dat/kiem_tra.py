import pygame
import time

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("May da san sang!")
screen.fill((20, 20, 40))
pygame.display.flip()
time.sleep(2)
pygame.quit()
print("OK — Pygame chay tot!")
