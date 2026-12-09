
import pygame

# Initialize Pygame and create the window
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Just a Simple Rectangle")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)


def draw_scene():
    screen.fill(WHITE)
    the_rectangle = (300, 225, 200, 150)
    pygame.draw.rect(screen, RED, the_rectangle)
    pygame.draw.rect(screen, BLACK, the_rectangle, 3)
    pygame.display.flip()


# Draw the rectangle and wait for the user to close the window
draw_scene()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
