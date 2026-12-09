
import pygame
import random
from dataclasses import dataclass

WIDTH, HEIGHT = 800, 600
SKY_COLOR = (10, 10, 35)
MOON_COLOR = (230, 230, 240)
MOON_POSITION = (WIDTH - 100, 100)
MOON_RADIUS = 60
GRASS_COLOR = (20, 80, 40)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
STAR_COLOR = (255, 255, 220)
CLOUD_COLOR = (90, 90, 115)
TREE_COLOR = (15, 50, 30)
TRUNK_COLOR = (75, 45, 25)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invasion")
clock = pygame.time.Clock()


@dataclass
class UFO:
    x: float
    y: int
    width: int = 100
    height: int = 30
    color: tuple = (128, 128, 128)
    speed: float = 1

    def draw(self):
        pygame.draw.ellipse(
            screen, self.color,
            (self.x, self.y, self.width, self.height)
        )
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width // 4,
             self.y - self.height // 3,
             self.width // 2, self.height)
        )

    def move(self):
        self.x += self.speed
        if self.x > WIDTH:
            self.x = -self.width

        # Occasionally change the UFO's speed
        if random.randint(1, 300) == 1:
            self.speed = random.uniform(1, 5)


# Create UFOs with different sizes, colors, and speeds
ufos = [
    UFO(x=0, y=50),
    UFO(x=200, y=100, speed=3.5, width=80, height=20),
    UFO(x=400, y=150, color=(160, 160, 160), width=120, speed=3),
    UFO(x=600, y=200, speed=4),
    UFO(x=100, y=280, width=150, height=40,
        color=(150, 100, 200), speed=2),
    UFO(x=500, y=350, width=50, height=15,
        color=(100, 200, 180), speed=5),
]

# Generate stars
stars = [
    (random.randint(0, WIDTH - 1),
     random.randint(0, GRASS_TOP - 1))
    for _ in range(100)
]


def draw_cloud(x, y):
    pygame.draw.circle(screen, CLOUD_COLOR, (x, y), 25)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 25, y - 10), 30)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 50, y), 25)


def draw_tree(x):
    pygame.draw.rect(
        screen, TRUNK_COLOR,
        (x - 10, GRASS_TOP - 40, 20, 60)
    )
    pygame.draw.polygon(
        screen, TREE_COLOR,
        [(x - 45, GRASS_TOP - 20),
         (x, GRASS_TOP - 120),
         (x + 45, GRASS_TOP - 20)]
    )


def draw_scene():
    screen.fill(SKY_COLOR)

    # Draw stars
    for star in stars:
        pygame.draw.circle(screen, STAR_COLOR, star, 2)

    # Draw the moon and clouds
    pygame.draw.circle(
        screen, MOON_COLOR, MOON_POSITION, MOON_RADIUS
    )
    draw_cloud(100, 170)
    draw_cloud(350, 100)
    draw_cloud(550, 250)

    # Draw grass and trees
    pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)

    for x in range(50, WIDTH, 150):
        draw_tree(x)

    # Draw and animate the UFOs
    for ufo in ufos:
        ufo.draw()
        ufo.move()

    clock.tick(60)
    pygame.display.flip()


# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    draw_scene()
