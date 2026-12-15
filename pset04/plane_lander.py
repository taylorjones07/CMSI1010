
"""An Up-inspired flying house game.

Collect balloons for points and land the house safely.
Use the arrow keys to control the house and Enter to brake.
Press R to restart after crashing.
"""

import math
import random
from dataclasses import dataclass

import pygame

WIDTH, HEIGHT = 1024, 600
FPS = 60

SKY_COLOR = (185, 225, 250)
GRASS_COLOR = (165, 215, 130)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GROUND_LEVEL = HEIGHT - GRASS_HEIGHT // 2

MAX_HOUSE_SPEED = 23
CRUISING_ALTITUDE = 90
LANDING_DISTANCE = 100
VERTICAL_SPEED = 0.1
BRAKING_SPEED = 0.12
ACCELERATION = 0.1

TREE_SPACING = 173
CLOUD_COLOR = (255, 255, 255)
CLOUD_SPACING = 300
CLOUD_HEIGHT = 100
CLOUD_SPEED = 0.3

RUNWAY_COLOR = (90, 90, 90)
RUNWAY_HEIGHT = 55
RUNWAY_TOP = HEIGHT - RUNWAY_HEIGHT
RUNWAY_MARKING_SPACING = 100

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (120, 75, 35)
ROOF_COLOR = (170, 60, 50)
HOUSE_COLOR = (245, 220, 165)
WINDOW_COLOR = (190, 230, 255)
DOOR_COLOR = (125, 85, 45)

DARK_PINK = (225, 125, 165)
PINK = (255, 175, 200)
LIGHT_PINK = (255, 215, 230)
PETAL_COLOR = (255, 230, 240)

BALLOON_COLORS = [
    (255, 0, 0),
    (255, 100, 0),
    (255, 220, 0),
    (0, 170, 255),
    (80, 0, 200),
    (255, 0, 180),
    (0, 200, 100),
]

BALLOON_POSITIONS = [
    (-20, -65),
    (-5, -82),
    (12, -72),
    (26, -88),
    (8, -95),
    (-12, -95),
    (30, -65),
    (-28, -80),
]

BALLOON_COUNT = 18
FIRST_BALLOON_X = 650
BALLOON_MIN_SPACING = 220
BALLOON_MAX_SPACING = 380
BALLOON_MIN_HEIGHT = 90
BALLOON_MAX_HEIGHT = 260
BALLOON_COLLECT_X = 55
BALLOON_COLLECT_Y = 65

BALLOON_POINTS = 1
LANDING_POINTS = 10
CRASH_PENALTY = 5

HOUSE_SURFACE_SIZE = 260

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Up House Lander")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)
big_font = pygame.font.SysFont("Arial", 30)


@dataclass
class FlyingHouse:
    """The flying house controlled by the player."""

    x: float
    y: float
    state: str = "flying"
    speed: float = MAX_HOUSE_SPEED
    rotation: float = 0
    color: tuple = HOUSE_COLOR

    def draw_body(self, surface, x, y):
        body = pygame.Rect(x - 40, y - 10, 80, 55)
        pygame.draw.rect(surface, self.color, body)
        pygame.draw.rect(surface, BLACK, body, 2)

        roof = [
            (x - 48, y - 10),
            (x, y - 45),
            (x + 48, y - 10),
        ]

        pygame.draw.polygon(surface, ROOF_COLOR, roof)
        pygame.draw.polygon(surface, BLACK, roof, 2)

        door = pygame.Rect(x - 10, y + 12, 20, 33)
        pygame.draw.rect(surface, DOOR_COLOR, door)
        pygame.draw.rect(surface, BLACK, door, 2)

        windows = [
            pygame.Rect(x - 32, y + 4, 16, 16),
            pygame.Rect(x + 16, y + 4, 16, 16),
        ]

        for window in windows:
            pygame.draw.rect(surface, WINDOW_COLOR, window)
            pygame.draw.rect(surface, BLACK, window, 2)

    def draw_balloons(self, surface, x, y):
        for i, (bx, by) in enumerate(BALLOON_POSITIONS):
            color = BALLOON_COLORS[i % len(BALLOON_COLORS)]

            pygame.draw.line(
                surface,
                BLACK,
                (x, y - 28),
                (x + bx, y + by),
                1,
            )

            balloon = pygame.Rect(
                x + bx - 8, y + by - 12, 16, 22
            )

            pygame.draw.ellipse(surface, color, balloon)
            pygame.draw.ellipse(surface, BLACK, balloon, 1)

    def draw(self):
        # Draw the house on one surface so every part rotates together.
        surface = pygame.Surface(
            (HOUSE_SURFACE_SIZE, HOUSE_SURFACE_SIZE),
            pygame.SRCALPHA,
        )

        center = HOUSE_SURFACE_SIZE // 2

        self.draw_balloons(surface, center, center)
        self.draw_body(surface, center, center)

        rotated = pygame.transform.rotate(
            surface, -math.degrees(self.rotation)
        )

        position = rotated.get_rect(
            center=(WIDTH // 2, int(self.y))
        )

        screen.blit(rotated, position)

    def move(self):
        self.x += self.speed

        if self.state == "descending":
            self.y += self.speed * VERTICAL_SPEED

            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.speed = 0
                self.y = GROUND_LEVEL

        elif self.state == "landing":
            self.y += self.speed * VERTICAL_SPEED

            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL

        elif self.state == "braking":
            self.speed -= BRAKING_SPEED

            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"

        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed = min(
                self.speed + ACCELERATION,
                MAX_HOUSE_SPEED,
            )

        elif self.state == "rising":
            self.y -= self.speed * VERTICAL_SPEED

            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


@dataclass
class BalloonPickup:
    """A collectible balloon worth one point."""

    world_x: float
    y: float
    color: tuple
    collected: bool = False

    def draw(self, house_x):
        screen_x = self.world_x - house_x

        if -30 <= screen_x <= WIDTH + 30 and not self.collected:
            pygame.draw.line(
                screen,
                BLACK,
                (int(screen_x), int(self.y + 18)),
                (int(screen_x), int(self.y + 34)),
                1,
            )

            balloon = pygame.Rect(
                int(screen_x - 10),
                int(self.y - 8),
                20,
                26,
            )

            pygame.draw.ellipse(screen, self.color, balloon)
            pygame.draw.ellipse(screen, BLACK, balloon, 1)

    def check_collect(self, house_x, house_y):
        if self.collected:
            return False

        screen_x = self.world_x - house_x

        close_x = abs(screen_x - WIDTH // 2) < BALLOON_COLLECT_X
        close_y = abs(self.y - house_y) < BALLOON_COLLECT_Y

        self.collected = close_x and close_y
        return self.collected


def position_balloon(balloon, world_x):
    """Place a balloon ahead of the house."""

    balloon.world_x = world_x
    balloon.y = random.randint(
        BALLOON_MIN_HEIGHT, BALLOON_MAX_HEIGHT
    )
    balloon.color = random.choice(BALLOON_COLORS)
    balloon.collected = False


def make_balloon_pickups():
    pickups = []
    next_x = FIRST_BALLOON_X

    for _ in range(BALLOON_COUNT):
        balloon = BalloonPickup(0, 0, WHITE)
        position_balloon(
            balloon, next_x + random.randint(0, 200)
        )
        pickups.append(balloon)

        next_x += random.randint(
            BALLOON_MIN_SPACING, BALLOON_MAX_SPACING
        )

    return pickups


house = FlyingHouse(0, CRUISING_ALTITUDE)
balloon_pickups = make_balloon_pickups()

score = 0
landings = 0
crashes = 0
prev_state = house.state


def respawn_balloons():
    # Reuse balloons so the list does not grow forever.
    farthest = max(
        balloon.world_x for balloon in balloon_pickups
    )

    for balloon in balloon_pickups:
        if balloon.collected or balloon.world_x - house.x < -60:
            farthest += random.randint(
                BALLOON_MIN_SPACING,
                BALLOON_MAX_SPACING,
            )

            position_balloon(balloon, farthest)


def draw_tree(x, y):
    pygame.draw.rect(screen, BROWN, (x - 7, y - 65, 14, 65))

    pygame.draw.line(
        screen, BROWN, (x, y - 45), (x - 24, y - 82), 6
    )
    pygame.draw.line(
        screen, BROWN, (x, y - 50), (x + 24, y - 85), 6
    )

    # Layer the blossoms from darkest to lightest.
    pygame.draw.circle(screen, DARK_PINK, (x - 26, y - 88), 28)
    pygame.draw.circle(screen, DARK_PINK, (x + 26, y - 88), 28)
    pygame.draw.circle(screen, DARK_PINK, (x, y - 118), 30)

    pygame.draw.circle(screen, PINK, (x - 28, y - 108), 30)
    pygame.draw.circle(screen, PINK, (x + 28, y - 104), 30)
    pygame.draw.circle(screen, PINK, (x, y - 88), 32)
    pygame.draw.circle(screen, PINK, (x, y - 126), 26)

    pygame.draw.circle(screen, LIGHT_PINK, (x - 14, y - 118), 15)
    pygame.draw.circle(screen, LIGHT_PINK, (x + 18, y - 98), 16)
    pygame.draw.circle(screen, LIGHT_PINK, (x - 30, y - 84), 12)
    pygame.draw.circle(screen, LIGHT_PINK, (x + 2, y - 136), 12)

    pygame.draw.circle(screen, PETAL_COLOR, (x - 35, y - 110), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 35, y - 114), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x - 5, y - 95), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 8, y - 122), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 20, y - 132), 4)


def draw_cloud(x, y):
    pygame.draw.ellipse(screen, CLOUD_COLOR, (x, y, 100, 40))
    pygame.draw.ellipse(
        screen, CLOUD_COLOR, (x + 18, y - 20, 60, 50)
    )
    pygame.draw.ellipse(
        screen, CLOUD_COLOR, (x + 48, y - 10, 70, 45)
    )


def draw_runway():
    pygame.draw.rect(
        screen,
        RUNWAY_COLOR,
        (0, RUNWAY_TOP, WIDTH, RUNWAY_HEIGHT),
    )

    x = -(int(house.x) % RUNWAY_MARKING_SPACING)

    while x < WIDTH:
        pygame.draw.rect(
            screen, WHITE, (x, RUNWAY_TOP + 25, 50, 5)
        )
        x += RUNWAY_MARKING_SPACING


def draw_text():
    labels = [
        f"Speed: {house.speed:.1f}",
        f"Score: {score}",
        f"Landings: {landings}",
        f"Crashes: {crashes}",
    ]

    for i, label in enumerate(labels):
        text = font.render(label, True, BLACK)
        screen.blit(text, (10, 10 + i * 25))

    controls1 = font.render(
        "Down = descend / lower nose    "
        "Up = raise nose / take off",
        True,
        WHITE,
    )

    controls2 = font.render(
        "Enter = brake    Right = accelerate    "
        "R = restart after crash",
        True,
        WHITE,
    )

    screen.blit(
        controls1,
        (10, HEIGHT - controls1.get_height() - 28),
    )

    screen.blit(
        controls2,
        (10, HEIGHT - controls2.get_height() - 5),
    )

    if house.state == "crashed":
        message = big_font.render(
            "CRASHED - Press R to restart",
            True,
            (200, 0, 0),
        )

        screen.blit(
            message,
            ((WIDTH - message.get_width()) // 2, 30),
        )

    elif house.state == "stopped":
        message = font.render("Nice landing!", True, BLACK)

        screen.blit(
            message,
            ((WIDTH - message.get_width()) // 2, 30),
        )


def draw_scene():
    global score, landings, crashes, prev_state

    house.move()

    # Award points only when the state first changes.
    if prev_state != "stopped" and house.state == "stopped":
        score += LANDING_POINTS
        landings += 1

    if prev_state != "crashed" and house.state == "crashed":
        score -= CRASH_PENALTY
        crashes += 1

    prev_state = house.state

    screen.fill(SKY_COLOR)

    # Clouds move slower than the ground to create depth.
    x = -(int(house.x * CLOUD_SPEED) % CLOUD_SPACING)

    while x < WIDTH:
        draw_cloud(x, CLOUD_HEIGHT)
        draw_cloud(x + 140, CLOUD_HEIGHT + 50)
        x += CLOUD_SPACING

    pygame.draw.rect(
        screen,
        GRASS_COLOR,
        (0, GRASS_TOP, WIDTH, GRASS_HEIGHT),
    )

    x = -(int(house.x) % TREE_SPACING)

    while x < WIDTH:
        draw_tree(x, GRASS_TOP)
        x += TREE_SPACING

    draw_runway()

    for balloon in balloon_pickups:
        balloon.draw(house.x)

        if (
            house.state != "crashed"
            and balloon.check_collect(house.x, house.y)
        ):
            score += BALLOON_POINTS

    respawn_balloons()

    house.draw()
    draw_text()

    pygame.display.flip()
    clock.tick(FPS)


def restart_game():
    global house, balloon_pickups, prev_state

    # Keep the player's score and counters after a crash.
    house = FlyingHouse(0, CRUISING_ALTITUDE)
    balloon_pickups = make_balloon_pickups()
    prev_state = house.state


def handle_key(key):
    if key == pygame.K_r and house.state == "crashed":
        restart_game()

    elif key == pygame.K_DOWN and house.state == "flying":
        house.rotation = 0.12
        house.state = "descending"

    elif key == pygame.K_UP and house.state == "descending":
        house.rotation = -0.08

        if house.y < GROUND_LEVEL - LANDING_DISTANCE:
            house.state = "rising"
        else:
            house.state = "landing"

    elif key == pygame.K_DOWN and house.state == "touching":
        house.rotation = 0
        house.state = "down"

    elif key == pygame.K_RETURN and house.state == "down":
        house.state = "braking"

    elif key == pygame.K_RIGHT and house.state == "stopped":
        house.state = "starting"

    elif (
        key == pygame.K_UP
        and house.state == "starting"
        and house.speed >= MAX_HOUSE_SPEED
    ):
        house.rotation = -0.08
        house.state = "rising"


def main():
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                handle_key(event.key)

        if running:
            draw_scene()

    pygame.quit()


if __name__ == "__main__":
    main()
