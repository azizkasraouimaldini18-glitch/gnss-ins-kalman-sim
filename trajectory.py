"""Day 2: the true trajectory of a simple 2D rocket ascent.

x = horizontal distance (downrange), y = altitude. Units: metres, seconds.
"""
import numpy as np
import matplotlib.pyplot as plt

G = 9.81  # gravity [m/s^2]


def make_trajectory(duration=600.0, dt=0.1):
    """Return time, position, velocity and acceleration of the rocket.

    Each of pos, vel, acc is an array with one row per time step
    and two columns: [x, y].
    """
    t = np.arange(0.0, duration, dt)
    n = t.size

    pos = np.zeros((n, 2))
    vel = np.zeros((n, 2))
    acc = np.zeros((n, 2))

    for k in range(n):
        # Pitch angle: straight up for 10 s, then tilt slowly toward horizontal
        if t[k] < 10.0:
            pitch = np.radians(90.0)
        else:
            frac = (t[k] - 10.0) / (duration - 10.0)
            pitch = np.radians(90.0 - 80.0 * frac)  # from 90 deg down to 10 deg

        # Engine pushes along the pitch direction, gravity pulls down
        thrust = 20.0  # thrust acceleration [m/s^2]
        acc[k] = [thrust * np.cos(pitch), thrust * np.sin(pitch) - G]

        # Step forward in time (simple Euler integration)
        if k + 1 < n:
            vel[k + 1] = vel[k] + acc[k] * dt
            pos[k + 1] = pos[k] + vel[k] * dt

    return t, pos, vel, acc


if __name__ == "__main__":
    t, pos, vel, acc = make_trajectory()
    speed = np.linalg.norm(vel, axis=1)

    print(f"Final altitude: {pos[-1, 1] / 1000:.0f} km")
    print(f"Final downrange: {pos[-1, 0] / 1000:.0f} km")
    print(f"Final speed: {speed[-1]:.0f} m/s")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].plot(pos[:, 0] / 1000, pos[:, 1] / 1000)
    axes[0].set_xlabel("downrange [km]")
    axes[0].set_ylabel("altitude [km]")
    axes[0].set_title("True trajectory")
    axes[0].grid(True)

    axes[1].plot(t, speed)
    axes[1].set_xlabel("time [s]")
    axes[1].set_ylabel("speed [m/s]")
    axes[1].set_title("Speed")
    axes[1].grid(True)

    plt.tight_layout()
    plt.savefig("trajectory.png", dpi=120)
    print("Saved trajectory.png")