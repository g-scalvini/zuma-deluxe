import math
import pygame

from ball import BALL_RADIUS


class Projectile:

    def __init__(self, screen, x, y, target_x, target_y, color):
        self.screen = screen
        self.x = x
        self.y = y
        self.color = color

        dx = target_x - x
        dy = target_y - y
        dist = math.hypot(dx, dy)

        self.vx = dx / dist * 8
        self.vy = dy / dist * 8

    def update(self):
        self.x += self.vx
        self.y += self.vy

    def draw(self):
        pygame.draw.circle(self.screen, self.color, (int(self.x), int(self.y)), BALL_RADIUS)
