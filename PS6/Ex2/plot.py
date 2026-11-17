import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

# Messdaten
threads = [1, 4, 8, 12]

data = {
    "static": {
        "times": [17.641516, 7.498117, 4.566593, 3.188425],
        "color": "#e74c3c",  # Rot
        "marker": "o",
        "linestyle": "-",
    },
    "dynamic": {
        "times": [17.678405, 4.598859, 2.285341, 1.534310],
        "color": "#2ecc71",  # Grün
        "marker": "s",
        "linestyle": "-",
    },
    "guided": {
        "times": [17.680069, 5.473676, 2.793579, 1.856574],
        "color": "#3498db",  # Blau
        "marker": "^",
        "linestyle": "-",
    },
    "auto": {
        "times": [17.721481, 4.613617, 2.306060, 1.552533],
        "color": "#9b59b6",  # Lila
        "marker": "d",
        "linestyle": "--",  # Gestrichelt
    },
}

fig, ax = plt.subplots(figsize=(9, 6))

for sched, info in data.items():
    ax.plot(
        threads,
        info["times"],
        label=sched.capitalize(),
        color=info["color"],
        marker=info["marker"],
        linestyle=info["linestyle"],
        linewidth=2,
        markersize=8,
    )

    # Endwerte bei 12 Threads beschriften
    final_time = info["times"][-1]
    ax.annotate(
        f"{final_time:.2f} s",
        (12, final_time),
        textcoords="offset points",
        xytext=(8, -3),
        fontsize=9,
        fontweight="bold",
        color=info["color"],
    )

# --- Logarithmische Y-Achse aktivieren ---
ax.set_yscale("log")

# Normale Dezimalzahlen statt 10^x auf der Y-Achse erzwingen
ax.yaxis.set_major_formatter(ScalarFormatter())
ax.set_yticks([1.5, 2, 3, 5, 8, 12, 18])

# Achsen & Layout konfigurieren
ax.set_title(
    "Mandelbrot OpenMP Performance: Scheduler Comparison (Log Scale)",
    fontsize=13,
    fontweight="bold",
    pad=15,
)
ax.set_xlabel("Number of Threads", fontsize=11)
ax.set_ylabel("Execution Time [seconds] (log scale)", fontsize=11)
ax.set_xticks(threads)
ax.set_xlim(0.5, 13.5)

# Gitterlinien für Haupt- und Zwischenschritte (both)
ax.grid(True, which="both", linestyle="--", alpha=0.5)
ax.legend(title="Scheduler", fontsize=10, title_fontsize=11)

plt.tight_layout()

# Als Bild speichern
plt.savefig("mandelbrot_scheduler_comparison_log.png", dpi=300)
