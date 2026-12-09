# Calculate friction factor and head loss in a pipe
import math

# Pipe parameters
L = 50      # pipe length (m)
D = 0.1     # pipe diameter (m)
V = 2       # velocity (m/s)
g = 9.81    # gravity (m/s2)
K = 2       # minor loss coefficient

# Reynolds numbers to analyze
Re_values = [500, 1500, 5000, 20000, 50000]

print("Reynolds No.\tFriction Factor\tTotal Head Loss (m)")

for Re in Re_values:

    # Laminar flow
    if Re < 2000:
        f = 64 / Re

    # Turbulent flow
    else:
        f = 0.316 / (Re ** 0.25)

    # Major head loss
    hf = (f * L * V**2) / (D * 2 * g)

    # Minor loss
    hm = K * (V**2 / (2 * g))

    # Total loss
    h_total = hf + hm

    print(f"{Re:10}\t{f:.4f}\t\t{h_total:.3f}")
