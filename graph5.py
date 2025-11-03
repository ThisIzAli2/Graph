import numpy as np
import matplotlib.pyplot as plt

# Time array in seconds (3 hours)
t = np.linspace(0, 3*3600, 1000)

# Initial intensity
I0 = 100  # arbitrary units

# Rate constant (example, can vary with temp)
k = 2.6e-4  # s^-1

# Intensity decay function
I = I0 * np.exp(-k * t)

# Plot
plt.figure(figsize=(8,5))
plt.plot(t/3600, I, color='green', linewidth=2)
plt.title("Chemiluminescence Intensity Decay over Time at 295 kelvin")
plt.xlabel("Time (hours)")
plt.ylabel("Intensity (a.u.)")
plt.grid(True)
plt.show()
