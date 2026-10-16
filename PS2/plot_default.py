import matplotlib.pyplot as plt
import pandas as pd

# 1. Daten einlesen (nur data_default.txt aus dem aktuellen Ordner)
df = pd.read_csv("data_default.txt", sep=r"\s+")

# 2. Plot erstellen
plt.figure(figsize=(8, 5))

# Farben und Marker für die 3 Programme
styles = {
    "Slow": {"color": "#e74c3c", "marker": "o"},  # Rot
    "Medium": {"color": "#f39c12", "marker": "s"},  # Orange
    "Fast": {"color": "#27ae60", "marker": "^"},  # Grün
}

# 3. Kurven zeichnen
for prog in ["Slow", "Medium", "Fast"]:
    plt.plot(
        df["Cores"],
        df[prog],
        label=prog,
        color=styles[prog]["color"],
        marker=styles[prog]["marker"],
        linewidth=2,
        markersize=6,
    )

# 4. Design & Achsenbeschriftung
plt.title(
    "OpenMP Scaling Comparison", fontsize=13, fontweight="bold"
)
plt.xlabel("Number of Cores", fontsize=11)
plt.ylabel("Execution Time (seconds)", fontsize=11)
plt.xticks(df["Cores"])
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(title="Implementation", fontsize=10)

plt.tight_layout()

# 5. Speichern unter deinem Wunschnamen im selben Ordner
plt.savefig("Figure_NoFlags.png", dpi=300)