# Statistical Analysis of Cement / Aggregate Test Data

import numpy as np
from scipy import stats

# Sample test data (students can replace these with lab data)

specific_gravity = np.array([2.60, 2.65, 2.62, 2.64, 2.63])
strength = np.array([32, 35, 34, 33, 36])  # Compressive strength in MPa


#
# Mean Calculation
#

mean_sg = np.mean(specific_gravity)
mean_strength = np.mean(strength)


#
# Standard Deviation
#

std_sg = np.std(specific_gravity)
std_strength = np.std(strength)


#
# Mode (Most Frequent Value)
#

mode_strength = stats.mode(strength)


#
# Display Results
#

print("----- Statistical Analysis -----")

print("\nSpecific Gravity Analysis")
print("Mean Specific Gravity =", round(mean_sg, 3))
print("Standard Deviation =", round(std_sg, 3))

print("\nStrength Analysis")
print("Mean Strength =", round(mean_strength, 2), "MPa")
print("Standard Deviation =", round(std_strength, 2))

print("Most Frequent Strength =", mode_strength.mode)


#
# Simple Material Classification
#

if mean_sg >= 2.6:
    print("\nAggregate Type: Normal Weight Aggregate")
else:
    print("\nAggregate Type: Lightweight Aggregate")


if mean_strength >= 33:
    print("Cement Quality: Good Strength")
else:
    print("Cement Quality: Low Strength")
