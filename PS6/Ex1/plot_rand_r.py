import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

# 1. Daten einlesen mit dem Standard-CSV-Modul
data = {}
with open("results_rand_r.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        prog = row["program"]
        threads = int(row["threads"])
        time_sec = float(row["time_seconds"])

        if prog not in data:
            data[prog] = {}
        data[prog][threads] = time_sec

# Farben & Konfiguration
colors = {
    "critical_rand_r": "#d9534f",  # Rot
    "atomic_rand_r": "#f0ad4e",  # Orange
    "reduction_rand_r": "#5cb85c",  # Grün
    "serial": "#0275d8",  # Blau
}

thread_counts = [1, 4, 8, 12]
programs = ["critical_rand_r", "atomic_rand_r", "reduction_rand_r"]
serial_time = data["serial"][1]

# 2. Plot erstellen
plt.figure(figsize=(8, 6))

# Parallele Linien zeichnen
for prog in programs:
    times = [data[prog][t] for t in thread_counts]
    plt.plot(
        thread_counts,
        times,
        marker="o",
        linewidth=2,
        markersize=6,
        label=prog,
        color=colors[prog],
    )

# Serielle Baseline als gestrichelte Linie
plt.axhline(
    y=serial_time,
    color=colors["serial"],
    linestyle="--",
    linewidth=1.5,
    label=f"serial baseline ({serial_time:.1f}s)",
)

# --- LOGARITHMISCHE SKALIERUNG ---
plt.yscale("log")
plt.ylim(0.5, 250)  # Log-Skala darf nicht bei 0 beginnen! Deckt ~0.8s bis 180s+ ab

# Schönere Ticks & Zahlen statt 10^1, 10^2
y_ticks = [0.5, 1, 2, 5, 10, 20, 50, 100, 200]
plt.yticks(y_ticks, [str(t) for t in y_ticks])
plt.gca().yaxis.set_major_formatter(ScalarFormatter())

# Beschriftungen und Formatierung
plt.title(
    "Runtime vs. Number of Threads (Monte Carlo Pi with rand_r)",
    fontsize=13,
    fontweight="bold",
)
plt.xlabel("Number of Threads", fontsize=11)
plt.ylabel("Runtime in seconds (log scale)", fontsize=11)
plt.xticks(thread_counts)

plt.legend(fontsize=10)
# Gitter für Haupt- und Zwischenlinien bei Log-Skala
plt.grid(True, which="both", linestyle=":", alpha=0.6)

# Bild speichern
plt.tight_layout()
plt.savefig("runtime_vs_threads_rand_r.png", dpi=300)
print("Fertig! Plot als 'runtime_vs_threads_rand_r.png' gespeichert.")