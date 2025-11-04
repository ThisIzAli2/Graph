import numpy as np
import matplotlib.pyplot as plt

# Parameters
L0 = 100
k = 0.000077
threshold = 10
k_uncertainty = 0.05 * k  # ±5%

# Time array (0 to 3 hours in seconds)
t = np.linspace(0, 3*3600, 100)
t_min = t / 60

# Central brightness decay
L = L0 * np.exp(-k * t)

# Uncertainty (scatter)
np.random.seed(0)  # for reproducible scatter
L_scatter = L * (1 + np.random.uniform(-0.05, 0.05, size=L.shape))

# Linear approximation of bounds (using first and last points)
L_upper_lin = np.linspace(L0, L0 * np.exp(-(k - k_uncertainty) * t[-1]), len(t))
L_lower_lin = np.linspace(L0, L0 * np.exp(-(k + k_uncertainty) * t[-1]), len(t))

# Threshold crossing
below_threshold = np.where(L <= threshold)[0]
threshold_time = t[below_threshold[0]] if below_threshold.size > 0 else t[-1]

# Plot
plt.figure(figsize=(10,6))
plt.plot(t_min, L, label='Brightness decay', color='blue', linewidth=2)
plt.scatter(t_min, L_scatter, color='cyan', alpha=0.6, label='±5% uncertainty (scatter)')
plt.plot(t_min, L_upper_lin, '--', color='green', label='Upper bound (linear approx)')
plt.plot(t_min, L_lower_lin, '--', color='red', label='Lower bound (linear approx)')

# Threshold line
plt.axhline(y=threshold, color='orange', linestyle='--', label='Visibility threshold (10 lm)')
plt.axvline(x=threshold_time/60, color='purple', linestyle='--',
            label=f'Threshold time ≈ {threshold_time/60:.1f} min')

# Labels and settings
plt.title("Glow Stick Brightness with Scatter Uncertainty & Linear Bounds")
plt.xlabel("Time (minutes)")
plt.ylabel("Brightness (lumens)")
plt.xlim(0, 180)
plt.ylim(0, L0*1.1)
plt.grid(True)
plt.legend()
plt.show()
