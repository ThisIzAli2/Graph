import numpy as np
import matplotlib.pyplot as plt

# Parameters
L0 = 100          # initial lumens
k = 0.000077   # rate constant in s^-1 for 3-hour glow
threshold = 10    # human visibility threshold

# Time array (0 to 10 hours in seconds) for a zoomed-out view
t = np.linspace(0, 10*3600, 2000)

# Brightness decay
L = L0 * np.exp(-k * t)

# Find threshold crossing
below_threshold = np.where(L <= threshold)[0]
if below_threshold.size > 0:
    threshold_time = t[below_threshold[0]]
else:
    threshold_time = t[-1]

# Plot
plt.figure(figsize=(10,6))
plt.plot(t/3600, L, label='Brightness decay', color='blue', linewidth=2)
plt.axhline(y=threshold, color='red', linestyle='--', label='Visibility threshold (10 lm)')
plt.axvline(x=threshold_time/3600, color='orange', linestyle='--', label=f'Threshold time ≈ {threshold_time/3600:.1f} h')
plt.title("Glow Stick Brightness vs Time (Zoomed-Out View)")
plt.xlabel("Time (hours)")
plt.ylabel("Brightness (lm)")
plt.ylim(0, L0*1.1)  # add 10% above initial for a better view
plt.grid(True)
plt.legend()
plt.show()
