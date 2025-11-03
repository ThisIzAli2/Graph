import numpy as np
import matplotlib.pyplot as plt

# Parameters
C0 = 1.0      # initial luminol concentration (arbitrary units)
k = 1.0       # reaction rate constant (s^-1)
t = np.linspace(0, 3*60*60, 1000)  # 0 to 10 seconds

# Glow intensity proportional to reaction rate
I_glow = k * C0 * np.exp(-k * t)

# Plot
plt.plot(t, I_glow, color='blue', linewidth=2)
plt.xlabel('Time (s)')
plt.ylabel('Glow Intensity (a.u.)')
plt.title('Luminol Reaction Glow Intensity vs Time')
plt.grid(True)
plt.show()
