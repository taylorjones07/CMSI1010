
from dataclasses import dataclass
from typing import Callable
import math
import matplotlib.pyplot as plt


@dataclass
class Pod:
    name: str
    velocity_at: Callable[[float], float]

    def trajectory(self, total_time, dt):
        distance = 0
        points = [(0, 0)]
        t = 0

        while t < total_time:
            step = min(dt, total_time - t)
            v_t = self.velocity_at(t)
            v_t_plus_dt = self.velocity_at(t + step)
            distance += ((v_t + v_t_plus_dt) / 2) * step
            t += step
            points.append((t, distance))

        return points


# Racing pods with different velocity functions
racers = [
    Pod("Solid Performer", lambda t: t if t < 20 else 20),
    Pod("Slow Starter", lambda t: 0 if t < 30 else min(25, (t - 30) / 2)),
    Pod("To Infinity and Beyond", lambda t: t * 0.75),
    Pod("Jerky", lambda t: 15 if (t // 10) % 2 == 0 else -5),

    # Additional challenge racers
    Pod("Speed Demon", lambda t: min(35, t * 2)),
    Pod("Broken Engine", lambda t: min(t, 25) if t < 60 else 0),
    Pod("Roller Coaster", lambda t: 15 + 10 * math.sin(t / 5)),
]


def print_trajectories(pods, total_time, dt):
    for pod in pods:
        print(f"Trajectory for {pod.name}:")
        for t, d in pod.trajectory(total_time, dt):
            print(f"  At t={t}s: {d:.2f}m")
        print()


# Plot distance over time
def plot_trajectories(pods, total_time, dt):
    plt.figure(figsize=(10, 6))

    for pod in pods:
        times, distances = zip(*pod.trajectory(total_time, dt))
        plt.plot(times, distances, label=pod.name)

    plt.xlabel("Time (s)")
    plt.ylabel("Distance (m)")
    plt.title("Pod Racing Trajectories")
    plt.legend()
    plt.grid()
    plt.show()


# Additional challenge: plot velocity over time
def plot_velocities(pods, total_time):
    plt.figure(figsize=(10, 6))
    times = range(total_time + 1)

    for pod in pods:
        velocities = [pod.velocity_at(t) for t in times]
        plt.plot(times, velocities, label=pod.name)

    plt.xlabel("Time (s)")
    plt.ylabel("Velocity (m/s)")
    plt.title("Pod Racing Velocities")
    plt.legend()
    plt.grid()
    plt.show()


# Additional challenge: compare final distances
def plot_results(pods, total_time, dt):
    names = [pod.name for pod in pods]
    distances = [
        pod.trajectory(total_time, dt)[-1][1]
        for pod in pods
    ]

    plt.figure(figsize=(10, 6))
    plt.barh(names, distances)
    plt.xlabel("Final Distance (m)")
    plt.title("Pod Racing Results")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print_trajectories(racers, total_time=120, dt=10)
    plot_trajectories(racers, total_time=120, dt=1)
    plot_velocities(racers, total_time=120)
    plot_results(racers, total_time=120, dt=1)
