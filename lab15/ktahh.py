
import math
import random
import pygame
import pygame.freetype
from dataclasses import dataclass

pygame.init()
WIDTH, HEIGHT = 1024, 768
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("K'tah")
clock = pygame.time.Clock()

font = pygame.freetype.SysFont("sans", 100)
small_font = pygame.freetype.SysFont("sans", 25)

BACKGROUND_COLOR = (0, 100, 0)

frozen = False
UNFREEZE = pygame.USEREVENT + 1

scarecrow = None
REMOVE_SCARECROW = pygame.USEREVENT + 2

health = 100
last_hit = -1000
health_pickup = None
pickup_expiration = 0
next_pickup = 10000


@dataclass
class Agent:
    x: float
    y: float
    radius: int
    speed: float
    color: tuple

    def draw(self):
        pygame.draw.circle(
            screen, self.color,
            (int(self.x), int(self.y)), self.radius
        )

    def move_towards(self, target):
        dx = target[0] - self.x
        dy = target[1] - self.y
        distance = math.hypot(dx, dy)

        if distance > 3.0:
            self.x += (dx / distance) * self.speed
            self.y += (dy / distance) * self.speed

    def is_collided_with(self, other):
        distance = math.hypot(
            self.x - other.x,
            self.y - other.y
        )
        return distance < (self.radius + other.radius)


@dataclass
class Player(Agent):
    x: float = WIDTH // 2
    y: float = HEIGHT // 2
    radius: int = 20
    speed: float = 5
    color: tuple = (200, 200, 255)

    def teleport(self, pos):
        self.x, self.y = pos

    def is_caught_by_any_of(self, zombies):
        return any(
            self.is_collided_with(zombie)
            for zombie in zombies
        )


@dataclass
class Zombie(Agent):
    speed: float = 2
    radius: int = 20
    color: tuple = (80, 255, 0)


player = Player()

# Create eight zombies with different sizes and speeds
zombies = []

for _ in range(8):
    radius = random.randint(10, 35)
    x = random.randint(radius, WIDTH - radius)
    y = random.randint(radius, HEIGHT - radius)

    # Prevent zombies from spawning too close to the player
    while math.hypot(x - player.x, y - player.y) < 150:
        x = random.randint(radius, WIDTH - radius)
        y = random.randint(radius, HEIGHT - radius)

    zombies.append(
        Zombie(
            x=x,
            y=y,
            radius=radius,
            speed=random.uniform(0.9, 2.5),
            color=random.choice([
                (80, 255, 0),
                (100, 200, 50),
                (150, 255, 100),
                (40, 180, 80)
            ])
        )
    )


def draw_scene():
    global health, last_hit
    global health_pickup, pickup_expiration, next_pickup

    if health <= 0:
        font.render_to(
            screen, (20, 20),
            "GAME OVER", (255, 0, 0)
        )
        pygame.display.flip()
        return

    current_time = pygame.time.get_ticks()

    # Move the player toward the mouse
    player.move_towards(pygame.mouse.get_pos())

    # Move zombies toward the player or scarecrow
    for zombie in zombies:
        if not frozen:
            target = scarecrow or (player.x, player.y)
            zombie.move_towards(target)

            # Gradually increase zombie speed
            zombie.speed = min(zombie.speed + 0.0002, 4.5)

    # Lose health when caught by a zombie
    if player.is_caught_by_any_of(zombies):
        if current_time - last_hit >= 1000:
            health = max(0, health - 10)
            last_hit = current_time

    # Generate health pickups every ten seconds
    if current_time >= next_pickup:
        health_pickup = (
            random.randint(30, WIDTH - 30),
            random.randint(30, HEIGHT - 30)
        )
        pickup_expiration = current_time + 5000
        next_pickup = current_time + 10000

    # Remove expired health pickups
    if health_pickup is not None:
        if current_time >= pickup_expiration:
            health_pickup = None

    # Collect health pickups
    if health_pickup is not None:
        distance = math.hypot(
            player.x - health_pickup[0],
            player.y - health_pickup[1]
        )

        if distance < player.radius + 15:
            health = min(100, health + 20)
            health_pickup = None

    # Draw the background
    screen.fill(BACKGROUND_COLOR)

    # Draw the scarecrow
    if scarecrow is not None:
        pygame.draw.circle(
            screen, (255, 200, 0),
            (int(scarecrow[0]), int(scarecrow[1])), 20
        )

    # Draw the health pickup
    if health_pickup is not None:
        x, y = health_pickup
        pygame.draw.circle(
            screen, (255, 100, 150), health_pickup, 15
        )
        pygame.draw.line(
            screen, (255, 255, 255),
            (x - 7, y), (x + 7, y), 4
        )
        pygame.draw.line(
            screen, (255, 255, 255),
            (x, y - 7), (x, y + 7), 4
        )

    player.draw()

    for zombie in zombies:
        zombie.draw()

    # Display the player's health
    small_font.render_to(
        screen, (20, 20),
        f"Health: {health}/100", (255, 255, 255)
    )

    # Display controls
    small_font.render_to(
        screen, (20, HEIGHT - 35),
        "Click: Teleport | F: Freeze | S: Scarecrow",
        (255, 255, 255)
    )

    if frozen:
        small_font.render_to(
            screen, (20, 55),
            "Zombies Frozen!", (150, 220, 255)
        )

    pygame.display.flip()


# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if health > 0:
                player.teleport(event.pos)

        elif event.type == pygame.KEYDOWN:
            if health > 0:
                if event.key == pygame.K_f:
                    if not frozen:
                        frozen = True
                        pygame.time.set_timer(
                            UNFREEZE, 5000, loops=1
                        )

                elif event.key == pygame.K_s:
                    if scarecrow is None:
                        scarecrow = (player.x, player.y)
                        pygame.time.set_timer(
                            REMOVE_SCARECROW, 5000, loops=1
                        )

        elif event.type == UNFREEZE:
            frozen = False

        elif event.type == REMOVE_SCARECROW:
            scarecrow = None

    clock.tick(60)
    draw_scene()
