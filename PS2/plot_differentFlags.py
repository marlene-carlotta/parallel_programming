import matplotlib.pyplot as plt
import pandas as pd

# 1. Load data from the text files
df_default = pd.read_csv("data_default.txt", sep=r"\s+")
df_o2 = pd.read_csv("data_O2.txt", sep=r"\s+")
df_ofast = pd.read_csv("data_Ofast.txt", sep=r"\s+")

# 2. Define programs and subplots (sharey=True fixes Y-axis across all 3 plots)
programs = ["Slow", "Medium", "Fast"]
fig, axes = plt.subplots(1, 3, figsize=(16, 5), sharey=True)

# Styling for the different optimization flags
flag_styles = {
    "No Flags": {
        "data": df_default,
        "color": "#7f8c8d",
        "marker": "o",
    },  # Gray
    "-O2": {"data": df_o2, "color": "#2980b9", "marker": "s"},  # Blue
    "-Ofast": {"data": df_ofast, "color": "#27ae60", "marker": "^"},  # Green
}

# 3. Create plots (one subplot per program)
for ax, prog in zip(axes, programs):
    for label, conf in flag_styles.items():
        df = conf["data"]
        ax.plot(
            df["Cores"],
            df[prog],
            label=label,
            color=conf["color"],
            marker=conf["marker"],
            linewidth=2,
            markersize=6,
        )

    # Subplot configuration
    ax.set_title(f"Program: {prog}", fontsize=13, fontweight="bold")
    ax.set_xlabel("Number of Cores", fontsize=11)
    ax.set_xticks(df_default["Cores"])
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(title="Optimization Flag")

# Y-axis styling and fixed limit
axes[0].set_ylabel("Execution Time (seconds)", fontsize=11)
axes[0].set_ylim(-0.2, 7.2)  # Fixed scale to fit the peak of ~6.65s

plt.suptitle(
    "Impact of Compiler Optimization Flags per Implementation",
    fontsize=15,
    fontweight="bold",
    y=1.02,
)
plt.tight_layout()

# Save high-res image and display
plt.savefig("benchmark_per_program_en.png", dpi=300, bbox_inches="tight")
plt.show()