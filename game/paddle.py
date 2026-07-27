import pygame
from constants import PADDLE_HEIGHT, PADDLE_WIDTH,  PADDLE_Y, PADDLE_SPEED, SCREEN_WIDTH, PADDLE_COLOR

class Paddle:
    def __init__(self, x):
        self.x = x
        self.y = PADDLE_Y
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.speed = PADDLE_SPEED

    def move(self, direction):
        if direction == 'left':
            self.x -= self.speed
        elif direction == 'right':
            self.x += self.speed

        self.x = max(0, min(self.x, SCREEN_WIDTH - self.width))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def center_x(self):
        return self.x + (self.width / 2)

    def draw(self, screen):
        pygame.draw.rect(screen, PADDLE_COLOR, self.get_rect())