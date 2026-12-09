# Stress-Strain curve plotter (needs stress_strain.csv with columns: strain, stress)
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read CSV data
data = pd.read_csv("stress_strain.csv")

# Extract strain and stress
strain = data["strain"]
stress = data["stress"]

# Plot stress-strain curve
plt.plot(strain, stress, marker='o')

plt.xlabel("Strain")
plt.ylabel("Stress (MPa)")
plt.title("Stress-Strain Curve")
plt.grid()

plt.show()


#
# Peak Stress
#
peak_stress = np.max(stress)
print("Peak Stress =", round(peak_stress, 2), "MPa")


#
# Modulus of Elasticity
# (Slope of the first 5 points)
#
E, _ = np.polyfit(strain[:5], stress[:5], 1)

print("Modulus of Elasticity =", round(E, 2), "MPa")


#
# Toughness
# (Area under curve)
#
# np.trapz was renamed np.trapezoid in NumPy 2.0
trapezoid = getattr(np, "trapezoid", None) or np.trapz
toughness = trapezoid(stress, strain)

print("Toughness =", round(toughness, 2))
