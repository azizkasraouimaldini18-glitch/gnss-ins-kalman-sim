"""Day 3: a simulated accelerometer, and the drift you get from integrating it.

The sensor measures the true acceleration, but with two errors:
- a bias: a small constant offset that never goes away
- noise: a small random error, different at every sample
"""
import numpy as np
import matplotlib.pyplot as plt

from trajectory import make_trajectory

BIAS = np.array([0.05, -0.03])  # constant error [m/s^2], x and y
NOISE_STD = 0.1                 # random noise, standard deviation [m/s^2]


def measure_acceleration(acc_true, bias=BIAS, noise_std=NOISE_STD, seed=1):
    """Return what the accelerometer reports: truth + bias + noise."""
    rng = np.random.default_rng(seed)
    noise = rng.normal(0.0, noise_std, size=acc_true.shape)
    return acc_true + bias + noise


def integrate(acc, dt, pos0, vel0):
    """Dead reckoning: integrate acceleration twice to get velocity and position."""
    n = acc.shape[0]
    pos = np.zeros((n, 2))
    vel = np.zeros((n, 2))
    pos[0] = pos0
    vel[0] = vel0
    for k in range(n - 1):
        vel[k + 1] = vel[k] + acc[k] * dt
        pos[k + 1] = pos[k] + vel[k] * dt
    return pos, vel


if __name__ == "__main__":
    t, pos_true, vel_true, acc_true = make_trajectory()
    dt = t[1] - t[0]

    acc_meas = measure_acceleration(acc_true)
    pos_ins, vel_ins = integrate(acc_meas, dt, pos_true[0], vel_true[0])

    error = np.linalg.norm(pos_ins - pos_true, axis=1)        # distance from truth [m]
    expected = 0.5 * np.linalg.norm(BIAS) * t**2              # bias-only theory

    print(f"Position error after  60 s: {error[t.searchsorted(60)]:.0f} m")
    print(f"Position error after 300 s: {error[t.searchsorted(300)]:.0f} m")
    print(f"Position error after 600 s: {error[-1]:.0f} m")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    axes[0].plot(t, acc_meas[:, 1], ".", ms=1, alpha=0.4, label="measured")
    axes[0].plot(t, acc_true[:, 1], label="true")
    axes[0].set_xlabel("time [s]")
    axes[0].set_ylabel("vertical acceleration [m/s²]")
    axes[0].set_title("Accelerometer: truth vs measurement")
    axes[0].legend()
    axes[0].grid(True)

    axes[1].plot(t, error / 1000, label="integration error")
    axes[1].plot(t, expected / 1000, "--", label="theory: ½·bias·t²")
    axes[1].set_xlabel("time [s]")
    axes[1].set_ylabel("position error [km]")
    axes[1].set_title("Drift from integrating twice")
    axes[1].legend()
    axes[1].grid(True)

    plt.tight_layout()
    plt.savefig("accelerometer_drift.png", dpi=120)
    print("Saved accelerometer_drift.png")