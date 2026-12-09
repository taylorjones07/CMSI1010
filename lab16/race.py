
import pygame
from pod_racing import racers

pygame.init()

WIDTH, HEIGHT = 1100, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pod Racing")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 20)
title_font = pygame.font.SysFont("Arial", 36)

BACKGROUND = (25, 25, 40)
TRACK_COLOR = (65, 65, 80)
WHITE = (255, 255, 255)

COLORS = [
    (255, 100, 100),
    (100, 180, 255),
    (100, 255, 150),
    (255, 220, 100),
    (255, 130, 200),
    (180, 130, 255),
    (255, 160, 70),
]

TOTAL_TIME = 120
DT = 0.1

race_time = 0
paused = False
distances = [0.0 for pod in racers]

# Determine the scale of the racetrack
max_distance = max(
    pod.trajectory(TOTAL_TIME, DT)[-1][1]
    for pod in racers
)

TRACK_START = 220
TRACK_END = 800
TRACK_LENGTH = TRACK_END - TRACK_START


def update_race():
    global race_time

    if paused or race_time >= TOTAL_TIME:
        return

    step = min(DT, TOTAL_TIME - race_time)

    for i, pod in enumerate(racers):
        v1 = pod.velocity_at(race_time)
        v2 = pod.velocity_at(race_time + step)
        distances[i] += ((v1 + v2) / 2) * step

    race_time += step


def draw_scene():
    screen.fill(BACKGROUND)

    title = title_font.render("Pod Racing", True, WHITE)
    screen.blit(title, (20, 15))

    timer = font.render(
        f"Time: {race_time:.1f}s / {TOTAL_TIME}s",
        True, WHITE
    )
    screen.blit(timer, (20, 65))

    # Draw the racetracks and pods
    for i, pod in enumerate(racers):
        y = 130 + i * 70

        pygame.draw.rect(
            screen, TRACK_COLOR,
            (TRACK_START, y, TRACK_LENGTH, 40)
        )

        name = font.render(pod.name, True, COLORS[i])
        screen.blit(name, (15, y + 10))

        x = TRACK_START + (
            distances[i] / max_distance
        ) * (TRACK_LENGTH - 40)

        pygame.draw.ellipse(
            screen, COLORS[i],
            (int(x), y + 7, 40, 26)
        )

        pygame.draw.line(
            screen, WHITE,
            (TRACK_END, y),
            (TRACK_END, y + 40), 3
        )

    # Create the leaderboard
    standings = sorted(
        range(len(racers)),
        key=lambda i: distances[i],
        reverse=True
    )

    heading = font.render("Leaderboard", True, WHITE)
    screen.blit(heading, (825, 90))

    for place, i in enumerate(standings, start=1):
        name = font.render(
            f"{place}. {racers[i].name}",
            True, COLORS[i]
        )
        score = font.render(
            f"{distances[i]:.1f} m",
            True, WHITE
        )

        screen.blit(name, (825, 130 + (place - 1) * 60))
        screen.blit(score, (845, 155 + (place - 1) * 60))

    # Display game controls
    controls = font.render(
        "SPACE: Pause/Resume | R: Restart",
        True, WHITE
    )
    screen.blit(controls, (20, HEIGHT - 40))

    if paused:
        message = title_font.render("PAUSED", True, WHITE)
        screen.blit(message, (450, 65))

    if race_time >= TOTAL_TIME:
        winner = racers[standings[0]].name
        message = font.render(
            f"Winner: {winner}", True, WHITE
        )
        screen.blit(message, (450, 65))

    pygame.display.flip()


# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_r:
                race_time = 0
                paused = False
                distances = [0.0 for pod in racers]

    update_race()
    draw_scene()
    clock.tick(60)
