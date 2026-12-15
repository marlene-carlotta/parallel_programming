import matplotlib.pyplot as plt

# Daten
sizes = [1000, 10000, 100000]
speedups = [1.317388 / 0.329169, 13.110319 / 3.784098, 132.513016 / 55.895125]

# Grafik erstellen
plt.figure(figsize=(8, 5))
plt.plot(
    sizes,
    speedups,
    marker="o",
    linestyle="-",
    color="b",
    linewidth=2,
    markersize=8,
)

# X-Achse auf logarithmisch stellen, da die Problemgrößen exponentiell wachsen
plt.xscale("log")
plt.ylim(0, 4.5)

# Beschriftungen
plt.title("Speedup Auto-Vectorization vs. Problem Size", fontsize=12)
plt.xlabel("Problem Size (Vector Length) (log)", fontsize=10)
plt.ylabel("Speedup (Factor)", fontsize=10)

# Werte direkt an die Datenpunkte schreiben
for x, y in zip(sizes, speedups):
  plt.annotate(
      f"{y:.2f}x",
      (x, y),
      textcoords="offset points",
      xytext=(0, 10),
      ha="center",
  )

# Gitterlinien für bessere Lesbarkeit
plt.grid(True, which="both", linestyle="--", alpha=0.7)

# Layout optimieren und anzeigen
plt.tight_layout()
plt.savefig("speedup_plot.png", dpi=300)  # Speichert das Bild direkt ab