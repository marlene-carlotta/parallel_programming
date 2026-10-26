import matplotlib.pyplot as plt
import numpy as np

categories = ['fs2 (1P)', 'fs2 (2P)', 'fs (1P)', 'fs (2P)']
x = np.arange(len(categories))
width = 0.35

# Daten
l1_load  = [10830, 10906, 16803796, 10876902]
l1_store = [988, 955, 7201879, 4214245]

llc_load  = [714, 877, 774, 1152858]
llc_store = [60, 79, 88, 1469321]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: L1 Data Cache
ax1.bar(x - width/2, l1_load, width, label='L1 Load Misses', color='#2ca02c')
ax1.bar(x + width/2, l1_store, width, label='L1 Store Misses', color='#1f77b4')
ax1.set_yscale('log')
ax1.set_title('L1-Cache', fontsize=12, fontweight='bold')
ax1.set_ylabel('Misses (Log-Skala)')
ax1.set_xticks(x)
ax1.set_xticklabels(categories)
ax1.legend()
ax1.grid(axis='y', linestyle='--', alpha=0.6)

# Plot 2: LLC Cache
ax2.bar(x - width/2, llc_load, width, label='LLC Load Misses', color='#ff7f0e')
ax2.bar(x + width/2, llc_store, width, label='LLC Store Misses', color='#d62728')
ax2.set_yscale('log')
ax2.set_title('LLC (L3)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Misses (Log-Skala)')
ax2.set_xticks(x)
ax2.set_xticklabels(categories)
ax2.legend()
ax2.grid(axis='y', linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('cache_misses_comparison.png', dpi=300)