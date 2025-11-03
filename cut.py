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

# Plot
plt.figure(figsize=(8,5))
plt.plot(t/60, L, label='Brightness decay', color='blue', linewidth=2)
plt.axhline(y=threshold, color='red', linestyle='--', label='Visibility threshold (10 lm)')
if threshold_time < 3*3600:
    plt.axvline(x=threshold_time/60, color='orange', linestyle='--',
                label=f'Threshold time ≈ {threshold_time/60:.1f} min')

plt.title("Glow Stick Brightness vs Time (First 3 Hours, in Minutes)")
plt.xlabel("Time (minutes)")
plt.ylabel("Brightness (lm)")
plt.xlim(0, 180)  # 3 hours = 180 minutes
plt.ylim(0, L0*1.1)
plt.grid(True)
plt.legend()
plt.show()
