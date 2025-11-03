import numpy as np
import matplotlib.pyplot as plt

# Time settings
t_hours = 3                   # Duration in hours
t = np.linspace(0, t_hours, 1000)  # Time in hours

# Glowstick parameters (realistic units)
I0 = 1000  # Initial brightness in µW/cm² (approximate)
k = 0.8    # Decay constant per hour (so that glow lasts ~3 hours)

# Brightness over time (first-order kinetics)
I = I0 * np.exp(-k * t)







# Plot
plt.figure(figsize=(8,5))
plt.plot(t, I, color='blue', linewidth=2)
plt.title("Glowstick Brightness Over Time")
plt.xlabel("Time (hours)")
plt.ylabel("Brightness (µW/cm²)")
plt.grid(True)
plt.show()
