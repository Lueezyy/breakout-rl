import pygame
from constants import *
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

    keys = pygame.key.get_pressed()

    if keys[pygame.K_a]:
        direction = 'left'
    elif keys[pygame.K_d]:
        direction = 'right'
    else:
        direction = 'still'

    game.update(direction)
    screen.fill(BACKGROUND_COLOR)
    game.draw(screen)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()