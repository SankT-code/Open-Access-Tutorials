import numpy as np
import matplotlib.pyplot as plt

# Gravitational constant (m^3 kg^-1 s^-2)
G = 6.67430e-11

# Planet names
planets = [
    "Mercury", "Venus", "Earth", "Mars",
    "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"
]

# Planetary masses (kg)
M = np.array([
    3.3011e23, 4.8675e24, 5.9722e24,
    6.4171e23, 1.8982e27, 5.6834e26,
    8.6810e25, 1.02413e26, 1.303e22
])

# Mean planetary radii (m)
R = np.array([
    2.4397e6, 6.0518e6, 6.3710e6,
    3.3895e6, 6.9911e7, 5.8232e7,
    2.5362e7, 2.4622e7, 1.1883e6
])

# Radial distance: 1 to 10 planetary radii
r_factor = np.linspace(1, 10, 500)

# Plot
plt.figure(figsize=(12, 7))

for i in range(len(planets)):

    r = r_factor * R[i]

    # Gravitational acceleration
    g = G * M[i] / r**2

    plt.plot(r_factor, g, linewidth=2, label=planets[i])

plt.xlabel("Radial distance (r / R)", fontsize=13)
plt.ylabel("Gravitational acceleration (m/s²)", fontsize=13)

plt.title("Gravitational Acceleration vs Radial Distance", fontsize=15)

plt.yscale("log")
plt.grid(True, which="both", linestyle="--", alpha=0.5)

plt.legend(fontsize=10)
plt.tight_layout()
plt.show()
