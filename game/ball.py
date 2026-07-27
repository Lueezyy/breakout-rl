import pygame
from constants import BALL_COLOR

class Ball:
    def __init__(self, x, y, dx, dy, radius):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radius = radius

    def update(self):
        self.x += self.dx
        self.y += self.dy

    def reset(self, paddle_x, paddle_y):
        self.x = paddle_x
        self.y = paddle_y - self.radius * 2
        self.dx = 4
        self.dy = -4

    def draw(self, screen):
        pygame.draw.circle(screen, BALL_COLOR, (round(self.x), round(self.y)), self.radius)