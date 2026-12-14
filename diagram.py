

import numpy as np
import matplotlib.pyplot as plt

# 1. Your input list and a target value to highlight (optional)
data = [-1.2539292203054933, -0.8881998643830576, -0.5224705084606222, 0.15674115253818666, 0.9404469152291198, 1.5674115253818663]
target_value = 16  # Produces z = -1.36 for this list

# 2. Calculate Mean (μ), Standard Deviation (σ), and Z-score
mu = np.mean(data)
sigma = np.std(data)  # Population standard deviation
z_score = (target_value - mu) / sigma

# 3. Generate points for the bell curve (-4σ to +4σ)
x = np.linspace(mu - 4.2 * sigma, mu + 4.2 * sigma, 1000)
y = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
peak_y = np.max(y)

# 4. Set up the dark-themed figure
fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='#20242c')
ax.set_facecolor('#20242c')

# Plot main bell curve and subtle fill under it
ax.plot(x, y, color='white', linewidth=2.2, zorder=3)
ax.fill_between(x, y, color='#3a404d', alpha=0.45, zorder=1)

# Dashed vertical line at the mean (μ)
ax.plot([mu, mu], [0, peak_y], color='#a0a8b8', linestyle='--', linewidth=1.2, zorder=2)

# 5. Highlight the Z-score tail and callout badge
x_fill = x[x <= target_value]
y_fill = y[x <= target_value]
z_y = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * (z_score ** 2))

ax.fill_between(x_fill, y_fill, color='#4e8bc4', alpha=0.55, zorder=2)
ax.plot([target_value, target_value], [0, z_y], color='#7cc0ff', linewidth=2, zorder=4)
ax.scatter([target_value], [z_y], color='#7cc0ff', edgecolor='#20242c', s=65, linewidth=2, zorder=5)

ax.annotate(
    f'z = {z_score:.2f}',
    xy=(target_value, z_y),
    xytext=(target_value, z_y + peak_y * 0.16),
    ha='center', va='center',
    color='white', fontweight='bold', fontsize=10,
    bbox=dict(boxstyle='round,pad=0.45', facecolor='#2a3b4c', edgecolor='#7cc0ff', linewidth=1.5),
    arrowprops=dict(arrowstyle='-', color='#7cc0ff', linewidth=1.5),
    zorder=6
)

# 6. Format X-axis with σ steps and actual list values
ticks = [mu + i * sigma for i in range(-4, 5)]
labels = [
    f"μ\n{mu:g}" if i == 0 else f"{i:+d}σ\n{mu + i * sigma:.1f}"
    for i in range(-4, 5)
]
ax.set_xticks(ticks)
ax.set_xticklabels(labels, color='#d0d6e0', fontsize=9.5)
ax.tick_params(axis='x', length=0, pad=8)

# 7. Draw empirical rule brackets (68.2%, 95.4%, 99.7%) at the top
brackets = [
    (1, '68.2% (±1σ)', peak_y * 1.18),
    (2, '95.4% (±2σ)', peak_y * 1.28),
    (3, '99.7% (±3σ)', peak_y * 1.38),
]
for mult, text, height in brackets:
    left, right = mu - mult * sigma, mu + mult * sigma
    ax.plot([left, right], [height, height], color='#687080', linewidth=1)
    ax.plot([left, left], [height - peak_y * 0.02, height + peak_y * 0.02], color='#9aa2b2', linewidth=1.2)
    ax.plot([right, right], [height - peak_y * 0.02, height + peak_y * 0.02], color='#9aa2b2', linewidth=1.2)
    ax.text(
        mu, height, f"  {text}  ",
        color='#d0d6e0', fontsize=9, ha='center', va='center',
        backgroundcolor='#20242c'
    )

# 8. Clean up borders and display
ax.set_ylim(0, peak_y * 1.48)
ax.set_xlim(mu - 4.3 * sigma, mu + 4.3 * sigma)
ax.yaxis.set_visible(False)
for spine in ['top', 'right', 'left']:
    ax.spines[spine].set_visible(False)
ax.spines['bottom'].set_color('#8a92a0')

plt.tight_layout()
plt.show()
