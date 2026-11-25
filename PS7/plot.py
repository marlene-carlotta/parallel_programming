import matplotlib.pyplot as plt

# Data
threads = [1, 4, 8, 12]

snippet_a = [0.054587, 0.054331, 0.054272, 0.054388]
snippet_a_omp = [0.048419, 0.013021, 0.015221, 0.006515]

snippet_b = [0.079586, 0.079752, 0.080804, 0.080529]
snippet_b_omp = [0.087482, 0.023067, 0.014890, 0.012321]

snippet_c = [0.063975, 0.064236, 0.064887, 0.064926]
snippet_c_omp = [0.041682, 0.011059, 0.006964, 0.005988]

# Colors
colors = {'a': '#1f77b4', 'b': '#ff7f0e', 'c': '#2ca02c'}

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig, axes = plt.subplots(2, 2, figsize=(9.5, 7.5), constrained_layout=True)

def style_ax(ax, title):
    ax.set_title(title, fontsize=11, fontweight='bold', pad=8)
    ax.set_xlabel('Threads', fontsize=9)
    ax.set_ylabel('Time [s]', fontsize=9)
    ax.set_xticks(threads)
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.legend(frameon=True, facecolor='white', edgecolor='none', fontsize=9)

    ax.legend(loc='center right', frameon=True, facecolor='white', edgecolor='none', fontsize=9)


# 1. Snippet A
ax = axes[0, 0]
ax.plot(threads, snippet_a, color=colors['a'], linestyle='-', marker='o', label='Snippet A')
ax.plot(threads, snippet_a_omp, color=colors['a'], linestyle='--', marker='s', label='Snippet A (OMP)')
style_ax(ax, 'Snippet A')

# 2. Snippet B
ax = axes[0, 1]
ax.plot(threads, snippet_b, color=colors['b'], linestyle='-', marker='o', label='Snippet B')
ax.plot(threads, snippet_b_omp, color=colors['b'], linestyle='--', marker='s', label='Snippet B (OMP)')
style_ax(ax, 'Snippet B')

# 3. Snippet C
ax = axes[1, 0]
ax.plot(threads, snippet_c, color=colors['c'], linestyle='-', marker='o', label='Snippet C')
ax.plot(threads, snippet_c_omp, color=colors['c'], linestyle='--', marker='s', label='Snippet C (OMP)')
style_ax(ax, 'Snippet C')

# 4. Overview (All)
ax = axes[1, 1]
ax.plot(threads, snippet_a, color=colors['a'], linestyle='-', marker='o', label='A')
ax.plot(threads, snippet_a_omp, color=colors['a'], linestyle='--', marker='s', label='A (OMP)')
ax.plot(threads, snippet_b, color=colors['b'], linestyle='-', marker='o', label='B')
ax.plot(threads, snippet_b_omp, color=colors['b'], linestyle='--', marker='s', label='B (OMP)')
ax.plot(threads, snippet_c, color=colors['c'], linestyle='-', marker='o', label='C')
ax.plot(threads, snippet_c_omp, color=colors['c'], linestyle='--', marker='s', label='C (OMP)')
style_ax(ax, 'Overview')

plt.savefig('benchmark_plots.png', dpi=300)