import numpy as np
import matplotlib.pyplot as plt

# Parameters from your data
L0 = 100           # initial lumens
k = 0.00026        # rate constant in s^-1
threshold = 10     # visibility threshold in lumens

# Time array (0 to 3 hours in seconds)
t = np.linspace(0, 3*3600, 1000)

# Brightness decay
L = L0 * np.exp(-k * t)

# Find when brightness drops below threshold
threshold_time = t[L <= threshold][0]  # first time below threshold

# Plot
plt.figure(figsize=(8,5))
plt.plot(t/60, L, label='Brightness decay', color='green', linewidth=2)
plt.axhline(y=threshold, color='red', linestyle='--', label='Visibility threshold (10 lm)')
plt.axvline(x=threshold_time/60, color='orange', linestyle='--', label=f'Threshold time ≈ {threshold_time/60:.1f} min')
plt.title("Chemiluminescence Brightness vs Time at 22°C")
plt.xlabel("Time (minutes)")
plt.ylabel("Brightness (lm)")
plt.grid(True)
plt.legend()
plt.show()
