# Staircase Estimation Program
import math

# Taking inputs
floor_height = float(input("Enter floor height (m): "))
riser_height = float(input("Enter riser height (m): "))
tread_length = float(input("Enter tread length (m): "))
stair_width = float(input("Enter stair width (m): "))
waist_thickness = float(input("Enter waist slab thickness (m): "))

# Calculate number of risers
risers = floor_height / riser_height

# Number of treads
treads = risers - 1

# Total horizontal length
horizontal_length = treads * tread_length

# Length of staircase slope
slope_length = math.sqrt((horizontal_length**2) + (floor_height**2))

# Concrete volume
volume = slope_length * stair_width * waist_thickness

# Display results
print("\n--- Staircase Estimation ---")
print(f"Number of Risers = {risers:.0f}")
print(f"Number of Treads = {treads:.0f}")
print(f"Total Concrete Volume = {volume:.3f} m³")
