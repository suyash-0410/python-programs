import math

# Input staff data
s = float(input("Enter staff intercept (m): "))

# Input angle in DMS
deg = int(input("Enter degrees: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

RL_instrument = float(input("Enter RL of instrument station (m): "))
staff_reading = float(input("Enter central staff reading (m): "))

# Convert DMS to decimal degree
theta_deg = deg + (minutes / 60) + (seconds / 3600)

# Convert degree to radians
theta = math.radians(theta_deg)

# Constants
K = 100
C = 0

# Horizontal distance
D = K * s * (math.cos(theta)**2) + C * math.cos(theta)

# Vertical difference
V = (K * s * math.sin(2 * theta)) / 2 + C * math.sin(theta)

# RL of staff station
RL_staff = RL_instrument + V - staff_reading

# Output
print("\nResults")
print(f"Horizontal Distance = {D:.3f} m")
print(f"Vertical Difference = {V:.3f} m")
print(f"RL of Staff Point = {RL_staff:.3f} m")
