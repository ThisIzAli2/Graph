import numpy as np
import matplotlib.pyplot as plt

# Parameters
L0 = 100          # initial lumens
# k = 0.000213      # rate constant in s^-1 for 3-hour glow
# k = 0.000205     # rate constant in s^-1 for 3-hour glow
# k = 0.000077      # rate constant in s^-1 for 3-hour glow
k = 0.00003209      # rate constant in s^-1 for 3-hour glow

threshold = 10    # human visibility threshold

# Time array (0 to 4 hours in seconds)
t = np.linspace(0, 4*3600, 1000)

# Brightness decay

L = L0 * np.exp(-k * t)

# Find threshold crossing
################################################################################################
#! 
# threshold_time = t[L <= threshold][0]
################################################################################################

below_threshold = np.where(L <= threshold)[0]
if below_threshold.size > 0:
    threshold_time = t[below_threshold[0]]
else:
    threshold_time = t[-1]  # If threshold not reached in 4 hours

# Plot
plt.figure(figsize=(8,5))
plt.plot(t/3600, L, label='Brightness decay', color='blue', linewidth=2)
plt.axhline(y=threshold, color='red', linestyle='--', label='Visibility threshold (10 lm)')
plt.axvline(x=threshold_time/3600, color='orange', linestyle='--', label=f'Threshold time ≈ {threshold_time/3600:.1f} h')
plt.title(" Glow Stick Brightness vs Time (3-hour glow)")
plt.xlabel("Time (hours)")
plt.ylabel("Brightness (lm)")
plt.grid(True)
plt.legend()
plt.show()
