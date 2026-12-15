
"""A simple generator of Mondrian-style colored rectangles.
Based on an original JavaScript implementation by Max Halford
at https://maxhalford.github.io/blog/mondrian/
"""

import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mondrian")

COLORS = [
    pygame.Color("white"),
    pygame.Color("lavender"),
    pygame.Color("pink"),
    pygame.Color("lightpink"),
    pygame.Color("lightblue"),
    pygame.Color("mintcream"),
    pygame.Color("peachpuff"),
    pygame.Color("plum"),
]

X_PADDING = int(WIDTH * 0.03)
Y_PADDING = int(HEIGHT * 0.03)
LINE_WIDTH = 3
RECURSION_DEPTH = 7


def draw_and_split(rect, depth):
    # Draw and outline the rectangle
    pygame.draw.rect(screen, random.choice(COLORS), rect)
    pygame.draw.rect(screen, pygame.Color("black"), rect, LINE_WIDTH)

    # Stop recursion when the depth reaches zero
    if depth == 0:
        return

    # Stop if the rectangle is too small
    if rect.width < 2 * X_PADDING or rect.height < 2 * Y_PADDING:
        return

    # Split the rectangle along its longer side
    if rect.width > rect.height:
        x = random.randint(rect.left + X_PADDING, rect.right - X_PADDING)
        r1 = pygame.Rect(rect.left, rect.top, x - rect.left, rect.height)
        r2 = pygame.Rect(x, rect.top, rect.right - x, rect.height)
    else:
        y = random.randint(rect.top + Y_PADDING, rect.bottom - Y_PADDING)
        r1 = pygame.Rect(rect.left, rect.top, rect.width, y - rect.top)
        r2 = pygame.Rect(rect.left, y, rect.width, rect.bottom - y)

    # Recursively draw the smaller rectangles
    draw_and_split(r1, depth - 1)
    draw_and_split(r2, depth - 1)


def draw_scene():
    screen.fill(pygame.Color("white"))
    outer_rectangle = pygame.Rect(0, 0, WIDTH, HEIGHT)
    draw_and_split(outer_rectangle, RECURSION_DEPTH)
    pygame.display.flip()


# Generate a new image whenever the mouse is clicked
draw_scene()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
        elif event.type == pygame.MOUSEBUTTONDOWN:
            draw_scene()
