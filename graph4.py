import numpy as np
import matplotlib.pyplot as plt

def glow_stick_decay(k, T, hours=3):
    """
    Plots the chemiluminescent decay of a glow stick.
    
    Parameters:
    k      : float : decay constant at given temperature (per minute)
    T      : float : temperature in Celsius (for display only)
    hours  : int   : total duration to simulate in hours
    """
    # Time array in minutes
    t = np.linspace(0, hours*60, 1000)
    
    # Initial intensity
    I0 = 1.0  # normalized
    
    # Intensity vs time
    I = I0 * np.exp(-k * t)
    
    # Plot
    plt.figure(figsize=(8,5))
    plt.plot(t/60, I, color='green', linewidth=2)
    plt.title(f"Glow Stick Chemiluminescence Decay\nTemperature: {T} °C, k = {k:.4f} min⁻¹")
    plt.xlabel("Time (hours)")
    plt.ylabel("Relative Glow Intensity")
    plt.grid(True)
    plt.ylim(0,1.05)
    plt.xlim(0, hours)
    plt.show()
    
    return t, I

# Example usage:
# Assume k increases slightly with temperature, e.g., k = 0.0176 * exp(0.03*(T-20))
T_example = 25  # Celsius
k_example = 0.0176 * np.exp(0.03*(T_example-20))
glow_stick_decay(k_example, T_example, hours=5)
