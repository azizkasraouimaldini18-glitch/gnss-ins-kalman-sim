"""Day 1 check: confirms numpy and matplotlib work and saves a test plot."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("numpy", np.__version__)
print("matplotlib", matplotlib.__version__)

rng = np.random.default_rng(seed=0)
t = np.arange(0, 60, 1.0)
true_pos = 0.5 * 2.0 * t**2
measured = true_pos + rng.normal(0, 50, t.size)

plt.plot(t, true_pos, label="true position")
plt.plot(t, measured, ".", label="noisy measurement")
plt.xlabel("time [s]")
plt.ylabel("position [m]")
plt.legend()
plt.title("Setup check")
plt.savefig("setup_check.png", dpi=120)
print("Saved setup_check.png - everything works.")
