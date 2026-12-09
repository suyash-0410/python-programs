# Calculate surface tension from capillary rise
import numpy as np
import math
import matplotlib.pyplot as plt

# Constants
rho = 1000   # density of water (kg/m3)
g = 9.81     # gravity (m/s2)
theta = 0    # contact angle for water (degrees)

# Convert angle to radians
theta = math.radians(theta)

# Input data
radii = [0.0005, 0.0007, 0.001]   # tube radii in meters
heights = [0.03, 0.025, 0.02]     # capillary rise in meters

print("Radius (m)\tHeight (m)\tSurface Tension (N/m)")

for r, h in zip(radii, heights):
    T = (h * rho * g * r) / (2 * math.cos(theta))

    print(f"{r:.6f}\t{h:.3f}\t\t{T:.4f}")

# Plot
plt.scatter(radii, heights)

plt.xlabel("Tube Radius (m)")
plt.ylabel("Capillary Rise (m)")
plt.title("Capillary Rise vs Tube Radius")

plt.show()
