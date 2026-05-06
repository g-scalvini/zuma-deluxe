import pygame

LINE_Y = 350
BALL_RADIUS = 15

class Ball:
    def __init__(self, screen, x, color):
        self.screen = screen
        self.x = x
        self.y = LINE_Y
        self.color = color

    def draw(self):
        pygame.draw.circle(self.screen, self.color, (int(self.x), int(self.y)), BALL_RADIUS)
