import numpy as np
import matplotlib.pyplot as plt

# Parameters
R = 1000      # Ohms
C = 1e-6      # Farads
V = 5         # Volts
tau = R * C   # Time constant

# Time range
t = np.linspace(0, 0.01, 1000)

# Discharging equation: Vc(t) = V * exp(-t/RC)
Vc = V * np.exp(-t / tau)

# Plot
plt.plot(t, Vc, color="orange")
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("RC Discharging Curve")
plt.grid(True)
plt.show()