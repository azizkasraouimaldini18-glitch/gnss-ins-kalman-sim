"""Day 4: a simulated GNSS receiver.

It measures the true position directly, but:
- only once per second (the trajectory has 10 samples per second)
- with random noise of a few metres
- and with a 30 second outage where it gives nothing
"""
import numpy as np
import matplotlib.pyplot as plt

from trajectory import make_trajectory

GNSS_NOISE_STD = 5.0        # random position noise, standard deviation [m]
GNSS_PERIOD = 1.0           # one measurement per second [s]
OUTAGE = (300.0, 330.0)     # no signal between these times [s]


def measure_position(t, pos_true, noise_std=GNSS_NOISE_STD,
                     period=GNSS_PERIOD, outage=OUTAGE, seed=2):
    """Return GNSS measurements with the same length as t.

    Rows without a measurement (between fixes, or during the outage)
    are filled with NaN ("not a number"), which means "no data here".
    """
    rng = np.random.default_rng(seed)
    pos_meas = np.full(pos_true.shape, np.nan)

    dt = t[1] - t[0]
    step = int(round(period / dt))          # 1 s / 0.1 s = every 10th sample
    for k in range(0, t.size, step):
        in_outage = outage[0] <= t[k] < outage[1]
        if not in_outage:
            pos_meas[k] = pos_true[k] + rng.normal(0.0, noise_std, size=2)

    return pos_meas


if __name__ == "__main__":
    t, pos_true, vel_true, acc_true = make_trajectory()
    pos_gnss = measure_position(t, pos_true)

    has_fix = ~np.isnan(pos_gnss[:, 0])     # True where there is a measurement
    error = np.linalg.norm(pos_gnss[has_fix] - pos_true[has_fix], axis=1)

    print(f"Number of GNSS measurements: {has_fix.sum()}")
    print(f"Average position error: {error.mean():.1f} m")
    print(f"Largest position error: {error.max():.1f} m")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))

    # Left: zoom on one minute of flight, around the outage
    window = (t >= 280) & (t <= 350)
    axes[0].plot(t[window], pos_true[window, 1] / 1000, label="true altitude")
    axes[0].plot(t[window & has_fix], pos_gnss[window & has_fix, 1] / 1000,
                 "o", ms=3, label="GNSS")
    axes[0].axvspan(*OUTAGE, color="grey", alpha=0.2, label="outage")
    axes[0].set_xlabel("time [s]")
    axes[0].set_ylabel("altitude [km]")
    axes[0].set_title("GNSS measurements (zoom 280-350 s)")
    axes[0].legend()
    axes[0].grid(True)

    # Right: error of every GNSS measurement over the whole flight
    axes[1].plot(t[has_fix], error, ".", ms=3)
    axes[1].axvspan(*OUTAGE, color="grey", alpha=0.2, label="outage")
    axes[1].set_xlabel("time [s]")
    axes[1].set_ylabel("position error [m]")
    axes[1].set_title("GNSS error: noisy, but no drift")
    axes[1].legend()
    axes[1].grid(True)

    plt.tight_layout()
    plt.savefig("gnss_measurements.png", dpi=120)
    print("Saved gnss_measurements.png")