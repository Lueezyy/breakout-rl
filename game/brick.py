import pygame
from constants import BRICK_WIDTH, BRICK_HEIGHT, BRICK_COLOR

class Brick:
    def __init__(self, x, y, score_value):
        self.x = x
        self.y = y
        self.width = BRICK_WIDTH
        self.height = BRICK_HEIGHT
        self.alive = True
        self.score_value = score_value
        self.color = BRICK_COLOR

    def draw(self, screen):
        if self.alive:
            pygame.draw.rect(screen, self.color, pygame.Rect(self.x, self.y, self.width, self.height))