import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

# 1. Daten einlesen mit dem Standard-CSV-Modul
data = {}
with open("results.csv", "r") as f:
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
    "critical": "#d9534f",  # Rot
    "atomic": "#f0ad4e",  # Orange
    "reduction": "#5cb85c",  # Grün
    "serial": "#0275d8",  # Blau
}

thread_counts = [1, 4, 8, 12]
programs = ["critical", "atomic", "reduction"]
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
plt.ylim(10, 400)  # Deckt den Bereich von ~17s bis 318s optimal ab

# Schön lesbare Ticks an der Y-Achse
y_ticks = [10, 20, 50, 100, 200, 300, 400]
plt.yticks(y_ticks, [str(t) for t in y_ticks])
plt.gca().yaxis.set_major_formatter(ScalarFormatter())

# Beschriftungen und Formatierung
plt.title(
    "Runtime vs. Number of Threads (Monte Carlo Pi with standard rand)",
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
plt.savefig("runtime_vs_threads_rand.png", dpi=300)
print("Fertig! Plot als 'runtime_vs_threads_rand.png' gespeichert.")