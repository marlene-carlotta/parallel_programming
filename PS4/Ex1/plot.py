import matplotlib.pyplot as plt

# Measured data
threads = [1, 2, 4, 8, 12]
time = [9.81, 4.94, 4.14, 2.57, 1.81]

# Calculations
t1 = time[0]
speedup = [t1 / t for t in time]
efficiency = [s / p for s, p in zip(speedup, threads)]

# Create 1x3 subplot figure
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4.5))

# 1. Execution Time Plot
ax1.plot(threads, time, marker="o", color="#1f77b4", linewidth=2)
ax1.set_title("Execution Time")
ax1.set_xlabel("Number of Threads")
ax1.set_ylabel("Time [seconds]")
ax1.set_xticks(threads)
ax1.grid(True, linestyle="--", alpha=0.6)

# 2. Speedup Plot
ax2.plot(
    threads, speedup, marker="o", color="#2ca02c", linewidth=2, label="Measured"
)
ax2.plot(
    threads,
    threads,
    linestyle="--",
    color="gray",
    alpha=0.8,
    label="Ideal (Linear)",
)
ax2.set_title("Speedup")
ax2.set_xlabel("Number of Threads")
ax2.set_ylabel("Speedup $S_p$")
ax2.set_xticks(threads)
ax2.legend()
ax2.grid(True, linestyle="--", alpha=0.6)

# 3. Efficiency Plot
ax3.plot(
    threads,
    efficiency,
    marker="o",
    color="#d62728",
    linewidth=2,
    label="Measured",
)
ax3.axhline(1.0, linestyle="--", color="gray", alpha=0.8, label="Ideal (100%)")
ax3.set_title("Parallel Efficiency")
ax3.set_xlabel("Number of Threads")
ax3.set_ylabel("Efficiency $E_p$")
ax3.set_ylim(0, 1.1)
ax3.set_xticks(threads)
ax3.legend()
ax3.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.savefig("mandelbrot_scaling.png", dpi=300)