import pygame

from constants import *
from ball import Ball
from paddle import Paddle

class BreakoutGame:
    def __init__(self):
        self.lives = LIVES
        self.score = 0
        self.game_over = False

        self.paddle = Paddle((SCREEN_WIDTH - PADDLE_WIDTH) / 2)
        self.ball = Ball(
            SCREEN_WIDTH / 2, PADDLE_Y - BALL_RADIUS * 2, BALL_SPEED, -BALL_SPEED, BALL_RADIUS)
        self.bricks = []

    def update(self, direction):
        self.paddle.move(direction)
        self.ball.update()
        self.handle_wall_collisions()

    def handle_wall_collisions(self):
        if self.ball.x - self.ball.radius <= 0:
            self.ball.x = self.ball.radius
            self.ball.dx = -self.ball.dx

        elif self.ball.x + self.ball.radius >= SCREEN_WIDTH:
            self.ball.x = SCREEN_WIDTH - self.ball.radius
            self.ball.dx = -self.ball.dx

        if self.ball.y - self.ball.radius <= 0:
            self.ball.y = self.ball.radius
            self.ball.dy = -self.ball.dy

        if self.ball.y - self.ball.radius > SCREEN_HEIGHT:
            self.lives -= 1
            self.ball.reset()

            if self.lives <= 0:
                self.game_over = True

    def draw(self, screen):
        self.paddle.draw(screen)
        self.ball.draw(screen)