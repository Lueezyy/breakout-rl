import pygame
import time
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from breakout_game import BreakoutGame

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
game = BreakoutGame()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 20))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()