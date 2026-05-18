import math
import pygame
import random

from ball import Ball, BALL_RADIUS
from path import Path, PATH_WIDTH
from projectile import Projectile

# Initialize environment
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

LINE_Y = HEIGHT // 2
path = Path(LINE_Y)

# Multiple match config
pending_match_check = False
match_check_timer = 0
MATCH_DELAY = 20

# Lose position
LOSE_X = WIDTH - 10
LOSE_Y = path.get_y(LOSE_X)

COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

# Create balls chain
chain = []
for i in range(5):
    x = 100 + i * (BALL_RADIUS * 2)
    y = path.get_y(x)

    chain.append(
        Ball(screen, x, y, random.choice(COLORS))
    )

# Prepare shooter and projectiles
projectiles = []
shooter_pos = (WIDTH // 2, HEIGHT - 50)


def check_collision(p, ball):
    dist = math.hypot(p.x - ball.x, p.y - ball.y)
    return dist < BALL_RADIUS * 2


def insert_ball(projectile):
    global chain

    closest_index = None
    min_dist = float("inf")

    for i, ball in enumerate(chain):
        d = abs(projectile.x - ball.x)
        if d < min_dist:
            min_dist = d
            closest_index = i

    if projectile.x < chain[closest_index].x:
        insert_index = closest_index
    else:
        insert_index = closest_index + 1

    y = path.get_y(projectile.x)

    chain.insert(
        insert_index,
        Ball(screen, projectile.x, y, projectile.color)
    )

    return insert_index


def remove_matches(index):
    global chain
    global pending_match_check
    global match_check_timer

    if index < 0 or index >= len(chain):
        return

    color = chain[index].color

    left = index
    while left > 0 and chain[left - 1].color == color:
        left -= 1

    right = index
    while right < len(chain) - 1 and chain[right + 1].color == color:
        right += 1

    if right - left + 1 >= 3:
        del chain[left:right + 1]
        # activate delayed check
        pending_match_check = True
        match_check_timer = MATCH_DELAY


# Run game
running = True
current_color = random.choice(COLORS)
while running:
    screen.fill((30, 30, 30))

    # draw path for balls
    top_points = []
    bottom_points = []

    for x in range(0, WIDTH, 5):
        center_y = path.get_y(x)

        top_points.append(
            (x, center_y - PATH_WIDTH // 2)
        )

        bottom_points.append(
            (x, center_y + PATH_WIDTH // 2)
        )

    pygame.draw.lines(
        screen,
        (255, 255, 255),
        False,
        top_points,
        3
    )

    pygame.draw.lines(
        screen,
        (255, 255, 255),
        False,
        bottom_points,
        3
    )

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            projectiles.append(
                Projectile(screen, shooter_pos[0], shooter_pos[1], mx, my, current_color)
            )
            current_color = random.choice(COLORS)

    # move chain
    SPACING = BALL_RADIUS * 2
    SPEED = 0.5
    chain[0].x += SPEED
    chain[0].y = path.get_y(chain[0].x)
    for i in range(1, len(chain)):
        prev = chain[i - 1]
        curr = chain[i]

        desired_x = prev.x - SPACING
        curr.x += (desired_x - curr.x) * 0.5
        curr.y = path.get_y(curr.x)

    # delayed combo check
    if pending_match_check:
        match_check_timer -= 1
        if match_check_timer <= 0:
            pending_match_check = False
            for i in range(len(chain) - 1):
                if chain[i].color == chain[i + 1].color:
                    remove_matches(i)
                    break

    # check lose condition for X position
    if chain:
        head = chain[0]

        dist_to_end = math.hypot(
            head.x - LOSE_X,
            head.y - LOSE_Y
        )

        if dist_to_end < BALL_RADIUS:
            screen.fill((30, 30, 30))

            font = pygame.font.SysFont(None, 60)
            text = font.render("HAI PERSO!", True, (255, 0, 0))
            rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(text, rect)

            pygame.display.flip()
            pygame.time.wait(3000)
            running = False

    # check collision between projectiles and ball chain
    for p in projectiles[:]:
        p.update()

        for ball in chain:
            if check_collision(p, ball):
                idx = insert_ball(p)
                remove_matches(idx)
                projectiles.remove(p)
                break

    # check victory
    if len(chain) == 0:
        screen.fill((30, 30, 30))

        font = pygame.font.SysFont(None, 60)
        text = font.render("HAI VINTO!", True, (255, 255, 0))
        rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, rect)
        pygame.display.flip()

        pygame.time.wait(3000)
        running = False

    # draw ball chain
    for ball in chain:
        ball.draw()

    # draw projectiles
    for p in projectiles:
        p.draw()

    # draw shooter
    pygame.draw.circle(screen, current_color, shooter_pos, 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
