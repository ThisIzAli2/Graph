import numpy as np
import matplotlib.pyplot as plt


# Parameters
L0 = 100          # initial lumens
k = 0.000077      # rate constant in s^-1 for 3-hour glow
threshold = 10    # human visibility threshold

# Time array (0 to 3 hours in seconds)
t = np.linspace(0, 3*3600, 1000)

# Brightness decay
L = L0 * np.exp(-k * t)


# Find threshold crossing (if occurs within 3 hours)
below_threshold = np.where(L <= threshold)[0]
if below_threshold.size > 0:
    threshold_time = t[below_threshold[0]]
else:
    threshold_time = t[-1]

# Convert to minutes
t_min = t / 60

# Points to mark (in minutes)
# marks = [30, 60, 90, 120, 180]
marks = [30, 90,180]


# Compute corresponding brightness values
L_marks = L[np.searchsorted(t_min, marks)]

# Plot
plt.figure(figsize=(9,6))
plt.plot(t_min, L, label='Brightness decay', color='blue', linewidth=2)
plt.axhline(y=threshold, color='red', linestyle='--', label='Visibility threshold (10 lm)')
if threshold_time < 3*3600:
    plt.axvline(x=threshold_time/60, color='orange', linestyle='--',
                label=f'Threshold time ≈ {threshold_time/60:.1f} min')

# Mark specific time points and annotate coordinates
for i, (x, y) in enumerate(zip(marks, L_marks)):
    plt.scatter(x, y, color='black', zorder=5)
    plt.text(x, y + 3, f"({x:.0f}, {y:.1f})", ha='center', fontsize=9, color='black')

plt.title("Glow Stick Brightness vs Time (3 Hours, in Minutes)")
plt.xlabel("Time (minutes)")
plt.ylabel("Brightness (lm)")
plt.xlim(0, 180)
plt.ylim(0, L0*1.1)
plt.xticks([0, 30, 60, 90, 120, 150, 180])
plt.grid(True)
plt.legend()
plt.show()
