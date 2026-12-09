
"""An animation of a flying house landing, controlled by the user.

The house starts in the air. Press the down arrow key to descend.
Press the up arrow key near the ground to raise the nose and land.
After touching down, press down again to lower the nose.
Press Return to brake.
When stopped, press right arrow to start moving again.
When fast enough, press up arrow to take off.
Collect balloons while flying for points.
"""

# math is for rotation, random is for balloon positions and colors.
# dataclass automatically creates the __init__ method.
import math
import random
from dataclasses import dataclass
import pygame

# Size of the window in pixels
WIDTH, HEIGHT = 1024, 600

# Background colors using RGB values (red, green, blue)
SKY_COLOR = (185, 225, 250)
GRASS_COLOR = (165, 215, 130)

GRASS_HEIGHT = 100

# In Pygame, y increases going down instead of up.
# The grass starts at y = 500.
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)

# The house is considered landed when its y reaches 550.
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)

TREE_SPACING = 173
MAX_PLANE_SPEED = 23

# Smaller y value means the house is higher up.
CRUISING_ALTITUDE = 90

# Clouds
CLOUD_COLOR = (255, 255, 255)
CLOUD_SPACING = 300
CLOUD_HEIGHT = 100

# Runway
RUNWAY_COLOR = (90, 90, 90)
RUNWAY_HEIGHT = 55
RUNWAY_TOP = HEIGHT - RUNWAY_HEIGHT

# Colors for the house and other objects
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (120, 75, 35)
ROOF_COLOR = (170, 60, 50)
HOUSE_COLOR = (245, 220, 165)
WINDOW_COLOR = (190, 230, 255)
DOOR_COLOR = (125, 85, 45)

# Different shades of pink for the cherry blossom trees
DARK_PINK = (225, 125, 165)
PINK = (255, 175, 200)
LIGHT_PINK = (255, 215, 230)
PETAL_COLOR = (255, 230, 240)

# List of colors so the balloons aren't all the same
BALLOON_COLORS = [
    (255, 0, 0),
    (255, 100, 0),
    (255, 220, 0),
    (0, 170, 255),
    (80, 0, 200),
    (255, 0, 180),
    (0, 200, 100),
]

# Setting up Pygame before drawing anything
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Up House Lander")

# Clock is used later to control the frame rate.
clock = pygame.time.Clock()

# Two font sizes, one for regular text and one for bigger messages
font = pygame.font.SysFont("Arial", 20)
big_font = pygame.font.SysFont("Arial", 30)


@dataclass
class FlyingHouse:
    # A dataclass stores the attributes of the house.
    # Floats allow the speed and position to change by decimals.
    x: float
    y: float

    # Default values for when a house is first created
    state: str = "flying"
    speed: float = MAX_PLANE_SPEED
    rotation: float = 0
    color: tuple = HOUSE_COLOR

    def draw(self):
        # The house stays in the middle horizontally.
        # The background moves instead of the house going offscreen.
        center_x = WIDTH // 2
        center_y = int(self.y)

        # Points used to make the polygon shape
        base_points = [
            (-18, 14), (18, 14), (18, -8), (0, -24), (-18, -8)
        ]

        # Sin and cos are used to rotate the points.
        # Only this polygon rotates, not the whole house.
        rotated_points = [
            (
                x * math.cos(self.rotation) - y * math.sin(self.rotation),
                x * math.sin(self.rotation) + y * math.cos(self.rotation),
            )
            for x, y in base_points
        ]

        # Multiply by 2.5 to make the shape bigger.
        # Then add the center coordinates to position it on the screen.
        roof_points = [
            (
                center_x + int(px * 2.5),
                center_y + int(py * 2.5)
            )
            for px, py in rotated_points
        ]

        pygame.draw.polygon(screen, self.color, roof_points)

        # The 2 at the end makes an outline instead of a filled shape.
        pygame.draw.polygon(screen, BLACK, roof_points, 2)

        # House body
        # Rect uses x, y, width, and height.
        body = pygame.Rect(center_x - 40, center_y - 10, 80, 55)
        pygame.draw.rect(screen, self.color, body)
        pygame.draw.rect(screen, BLACK, body, 2)

        # Triangle for the roof
        roof = [
            (center_x - 48, center_y - 10),
            (center_x, center_y - 45),
            (center_x + 48, center_y - 10)
        ]
        pygame.draw.polygon(screen, ROOF_COLOR, roof)
        pygame.draw.polygon(screen, BLACK, roof, 2)

        # Door in the middle of the house
        pygame.draw.rect(screen, DOOR_COLOR,
                         (center_x - 10, center_y + 12, 20, 33))
        pygame.draw.rect(screen, BLACK,
                         (center_x - 10, center_y + 12, 20, 33), 2)

        # Windows on both sides of the door
        pygame.draw.rect(screen, WINDOW_COLOR,
                         (center_x - 32, center_y + 4, 16, 16))
        pygame.draw.rect(screen, WINDOW_COLOR,
                         (center_x + 16, center_y + 4, 16, 16))

        # Black outlines around the windows
        pygame.draw.rect(screen, BLACK,
                         (center_x - 32, center_y + 4, 16, 16), 2)
        pygame.draw.rect(screen, BLACK,
                         (center_x + 16, center_y + 4, 16, 16), 2)

        # Positions of the balloons relative to the house.
        # Negative y values put them above the house.
        balloon_positions = [
            (-20, -65), (-5, -82), (12, -72), (26, -88),
            (8, -95), (-12, -95), (30, -65), (-28, -80)
        ]

        # enumerate gives both the index and the actual position.
        for i, (bx, by) in enumerate(balloon_positions):

            # Modulo (%) loops back through the colors if we run out.
            color = BALLOON_COLORS[i % len(BALLOON_COLORS)]

            # Draw a line from the house to each balloon for the string.
            pygame.draw.line(
                screen,
                BLACK,
                (center_x, center_y - 28),
                (center_x + bx, center_y + by),
                1,
            )

            # Ellipses instead of circles to make them balloon shaped
            pygame.draw.ellipse(
                screen,
                color,
                (center_x + bx - 8, center_y + by - 12, 16, 22),
            )

            # Outline of the balloon
            pygame.draw.ellipse(
                screen,
                BLACK,
                (center_x + bx - 8, center_y + by - 12, 16, 22),
                1,
            )

    # Different states of the house:
    # flying = normal in air
    # descending = going down
    # landing = user pressed up at the right time
    # touching = first touch on ground
    # down = house is fully down
    # braking = slowing down
    # stopped = not moving
    # starting = speeding up again
    # rising = taking off
    # crashed = didn't land properly

    def move(self):
        # x keeps track of the distance traveled.
        # It isn't the actual x position of the house on the screen.
        if self.state != "stopped":
            self.x += self.speed

        if self.state == "flying":
            # pass means nothing else needs to happen here.
            pass

        elif self.state == "descending":
            # Adding to y moves the house down.
            # Multiplying by 0.1 makes the descent slower.
            self.y += self.speed * 0.1

            # If the house reaches the ground without preparing to land,
            # it crashes and stops moving.
            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.speed = 0
                self.y = GROUND_LEVEL

        elif self.state == "landing":
            # Similar to descending, but the user pressed up in time.
            self.y += self.speed * 0.1

            if self.y >= GROUND_LEVEL:
                self.state = "touching"

                # Keeps the house from continuing below the landing point.
                self.y = GROUND_LEVEL

        elif self.state == "touching":
            pass

        elif self.state == "down":
            pass

        elif self.state == "braking":
            # Subtract a little from the speed every frame.
            self.speed -= 0.12

            # Make sure the speed doesn't become negative.
            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"

        elif self.state == "starting":
            # Keep the house on the ground while it speeds up.
            self.y = GROUND_LEVEL
            self.speed += 0.1

            # Stops the speed from going past the max speed.
            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED

        elif self.state == "rising":
            # Subtracting from y moves the house up.
            self.y -= self.speed * 0.1

            # Once high enough, go back to the flying state.
            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0

        elif self.state == "crashed":
            pass


@dataclass
class BalloonPickup:
    # Separate class for the balloons the player can collect.
    world_x: float
    y: float
    color: tuple

    # Every balloon starts out as not collected.
    collected: bool = False

    def draw(self, house_x):
        # World position is different from the position on the screen.
        # Subtracting house_x makes the balloon move left as we fly.
        screen_x = self.world_x - house_x

        # Only draw balloons near the screen that haven't been collected.
        if -30 <= screen_x <= WIDTH + 30 and not self.collected:

            # String
            pygame.draw.line(
                screen,
                BLACK,
                (int(screen_x), int(self.y + 18)),
                (int(screen_x), int(self.y + 34)),
                1,
            )

            # Balloon
            pygame.draw.ellipse(
                screen,
                self.color,
                (int(screen_x - 10), int(self.y - 8), 20, 26),
            )

            # Balloon outline
            pygame.draw.ellipse(
                screen,
                BLACK,
                (int(screen_x - 10), int(self.y - 8), 20, 26),
                1,
            )

    def check_collect(self, house_x, house_y):
        # Don't collect a balloon that was already collected.
        if self.collected:
            return False

        screen_x = self.world_x - house_x
        house_screen_x = WIDTH // 2

        # abs gives the distance without worrying about negatives.
        # Check how close the balloon is horizontally and vertically.
        close_x = abs(screen_x - house_screen_x) < 55
        close_y = abs(self.y - house_y) < 65

        # Both have to be true for the balloon to count as collected.
        # This is basically a simple rectangular collision area.
        if close_x and close_y:
            self.collected = True
            return True

        return False


# Create the house object and start it in the air.
house = FlyingHouse(0, y=CRUISING_ALTITUDE)

# Starting values for the score and counters
score = 0
landings = 0
crashes = 0

# Remember the previous state to avoid adding points every frame.
prev_state = house.state


def make_balloon_pickups():
    # Make a list of balloons ahead of the house.
    pickups = []
    next_x = 650

    # The underscore means the loop variable itself isn't needed.
    # There will be 18 collectible balloon objects.
    for _ in range(18):
        pickups.append(
            BalloonPickup(
                # randint chooses a random integer in the given range.
                world_x=next_x + random.randint(0, 200),
                y=random.randint(90, 260),

                # choice picks a random color from the list.
                color=random.choice(BALLOON_COLORS),
            )
        )

        # Random spacing so the balloons aren't evenly spread out.
        next_x += random.randint(220, 380)

    return pickups


# Call the function to create the starting list of balloons.
balloon_pickups = make_balloon_pickups()


def respawn_balloons():
    # Instead of making new balloons forever, reuse the existing ones.
    global balloon_pickups

    # max finds the x position of the balloon farthest ahead.
    farthest = max(balloon.world_x for balloon in balloon_pickups)

    for balloon in balloon_pickups:

        # Move it if it was collected OR has gone past the left side.
        if balloon.collected or balloon.world_x - house.x < -60:

            # Give it a new position farther ahead.
            farthest += random.randint(220, 380)
            balloon.world_x = farthest

            # Change its height and color too.
            balloon.y = random.randint(90, 260)
            balloon.color = random.choice(BALLOON_COLORS)

            # Reset this so it can be collected again.
            balloon.collected = False


def draw_tree(x, y):
    # Brown rectangle for the trunk
    pygame.draw.rect(screen, BROWN, (x - 7, y - 65, 14, 65))

    # Branches going out in two directions
    # The 6 at the end is the thickness of the line.
    pygame.draw.line(screen, BROWN,
                     (x, y - 45), (x - 24, y - 82), 6)
    pygame.draw.line(screen, BROWN,
                     (x, y - 50), (x + 24, y - 85), 6)

    # Cherry blossoms made from overlapping circles.
    # Draw the darker ones first so they look like shadows.
    # Circles use a center position and a radius.
    pygame.draw.circle(screen, DARK_PINK, (x - 26, y - 88), 28)
    pygame.draw.circle(screen, DARK_PINK, (x + 26, y - 88), 28)
    pygame.draw.circle(screen, DARK_PINK, (x, y - 118), 30)

    # Main pink part of the tree
    pygame.draw.circle(screen, PINK, (x - 28, y - 108), 30)
    pygame.draw.circle(screen, PINK, (x + 28, y - 104), 30)
    pygame.draw.circle(screen, PINK, (x, y - 88), 32)
    pygame.draw.circle(screen, PINK, (x, y - 126), 26)

    # Smaller and lighter circles for more detail
    pygame.draw.circle(screen, LIGHT_PINK, (x - 14, y - 118), 15)
    pygame.draw.circle(screen, LIGHT_PINK, (x + 18, y - 98), 16)
    pygame.draw.circle(screen, LIGHT_PINK, (x - 30, y - 84), 12)
    pygame.draw.circle(screen, LIGHT_PINK, (x + 2, y - 136), 12)

    # Tiny blossom dots to make the trees look cuter
    pygame.draw.circle(screen, PETAL_COLOR, (x - 35, y - 110), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 35, y - 114), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x - 5, y - 95), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 8, y - 122), 4)
    pygame.draw.circle(screen, PETAL_COLOR, (x + 20, y - 132), 4)


def draw_cloud(x, y):
    # Three overlapping ellipses make the cloud shape.
    # They have different sizes and positions so they look fluffy.
    pygame.draw.ellipse(screen, CLOUD_COLOR, (x, y, 100, 40))
    pygame.draw.ellipse(screen, CLOUD_COLOR, (x + 18, y - 20, 60, 50))
    pygame.draw.ellipse(screen, CLOUD_COLOR, (x + 48, y - 10, 70, 45))


def draw_runway():
    # Gray rectangle at the bottom for the runway
    pygame.draw.rect(screen, RUNWAY_COLOR,
                     (0, RUNWAY_TOP, WIDTH, RUNWAY_HEIGHT))

    # Modulo gives the remainder after dividing by 100.
    # This makes the pattern repeat every 100 pixels.
    # Negative x makes the lines move to the left.
    x = -(int(house.x) % 100)

    # Keep drawing lines until we reach the right edge.
    while x < WIDTH:
        pygame.draw.rect(screen, WHITE, (x, RUNWAY_TOP + 25, 50, 5))
        x += 100


def draw_text():
    # f-strings let variables be displayed inside the text.
    # .1f displays the speed with only one decimal place.
    speed_text = font.render(f"speed: {house.speed:.1f}", True, BLACK)
    score_text = font.render(f"score: {score}", True, BLACK)
    land_text = font.render(f"landings: {landings}", True, BLACK)
    crash_text = font.render(f"crashes: {crashes}", True, BLACK)

    # render creates the text surface.
    # blit places the actual text surface onto the screen.
    screen.blit(speed_text, (10, 10))
    screen.blit(score_text, (10, 35))
    screen.blit(land_text, (10, 60))
    screen.blit(crash_text, (10, 85))

    # Instructions at the bottom so the user knows what to press.
    controls1 = font.render(
        "down = descend / lower nose    up = land / take off",
        True, BLACK
    )
    controls2 = font.render(
        "enter = brake    right = start again",
        True, BLACK
    )

    screen.blit(controls1, (10, HEIGHT - 55))
    screen.blit(controls2, (10, HEIGHT - 30))

    # Only show this message if the player crashes.
    if house.state == "crashed":
        crash_msg = big_font.render("CRASHED", True, (200, 0, 0))
        screen.blit(crash_msg, (WIDTH // 2 - 70, 30))

    # Show a message when the house lands and fully stops.
    if house.state == "stopped":
        stop_msg = font.render("nice landing lol", True, BLACK)
        screen.blit(stop_msg, (WIDTH // 2 - 55, 30))


def draw_scene():
    # global allows this function to change these variables
    # even though they were created outside of the function.
    global score, landings, crashes, prev_state

    # Update the position and state of the house.
    house.move()

    # Give the player 10 points for landing and stopping.
    # Checking prev_state keeps this from happening every frame.
    if prev_state != "stopped" and house.state == "stopped":
        score += 10
        landings += 1

    # Take away 5 points for crashing.
    # Again, only do this when the state first changes.
    if prev_state != "crashed" and house.state == "crashed":
        score -= 5
        crashes += 1

    # Save the current state for the next time this function runs.
    prev_state = house.state

    # Clear the previous frame by filling the screen with the sky color.
    # Otherwise the drawings would leave trails behind them.
    screen.fill(SKY_COLOR)

    # Clouds move at 30% of the ground speed.
    # This makes them look farther away and gives the scene depth.
    x = -(int(house.x * 0.3) % CLOUD_SPACING)

    # Repeat the clouds across the screen.
    while x < WIDTH:
        draw_cloud(x, CLOUD_HEIGHT)
        draw_cloud(x + 140, CLOUD_HEIGHT + 50)
        x += CLOUD_SPACING

    # Draw the grass before the trees and runway.
    # Drawing order matters because new shapes cover older shapes.
    pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)

    # Modulo keeps the tree pattern repeating as the house moves.
    # The loop draws a tree every TREE_SPACING pixels.
    x = -(int(house.x) % TREE_SPACING)

    while x < WIDTH:
        draw_tree(x, GRASS_TOP)
        x += TREE_SPACING

    draw_runway()

    # Go through each collectible balloon in the list.
    for balloon in balloon_pickups:
        balloon.draw(house.x)

        # Don't let the player collect anything after crashing.
        if house.state != "crashed":

            # check_collect returns True if the balloon is close enough.
            if balloon.check_collect(house.x, house.y):
                score += 1

    # Reuse the balloons that were missed or collected.
    respawn_balloons()

    # Draw these last so they appear in front of the background.
    house.draw()
    draw_text()

    # Limits the game to a max of 60 frames per second.
    # Without this, the game could run way too fast.
    clock.tick(60)

    # Shows the finished frame after everything has been drawn.
    pygame.display.flip()


# Main event loop keeps the game running until the user closes it.
while True:

    # Check for events like key presses and closing the window.
    for event in pygame.event.get():

        # Exit the program when the window is closed.
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit

        # Only check the following controls when a key is pressed.
        if event.type == pygame.KEYDOWN:

            # Down arrow starts descending if the house is flying.
            if event.key == pygame.K_DOWN and house.state == "flying":
                house.rotation = -0.12
                house.state = "descending"

            elif event.key == pygame.K_UP and house.state == "descending":
                house.rotation = 0.08

                # If up is pressed too early, the house goes back up.
                # Otherwise, it prepares for landing.
                if house.y < GROUND_LEVEL - 100:
                    house.state = "rising"
                else:
                    house.state = "landing"

            # Down arrow after touching the ground levels out the house.
            elif event.key == pygame.K_DOWN and house.state == "touching":
                house.rotation = 0
                house.state = "down"

            # Enter starts braking once the house is fully down.
            elif event.key == pygame.K_RETURN and house.state == "down":
                house.state = "braking"

            # Right arrow starts accelerating again.
            elif event.key == pygame.K_RIGHT and house.state == "stopped":
                house.state = "starting"

            # Up arrow only allows takeoff if the house is moving
            # and has reached the max speed.
            elif event.key == pygame.K_UP and house.state == "starting" \
                    and house.speed >= MAX_PLANE_SPEED:
                house.rotation = 0.08
                house.state = "rising"

    # This is outside the event loop because the scene still needs
    # to update even when the player isn't pressing anything.
    draw_scene()
