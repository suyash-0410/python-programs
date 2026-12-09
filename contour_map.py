# Contour map from survey data (needs contour.csv with columns: point, x, y, z)

# Import pandas library to read CSV files
import pandas as pd

# Import matplotlib to create graphs and plots
import matplotlib.pyplot as plt

# Import numpy for numerical operations
import numpy as np

# Import griddata for interpolation (to create smooth contour surface)
from scipy.interpolate import griddata


# Read the CSV file containing survey data
data = pd.read_csv("contour.csv")
print(data.head(1))

# Extract X coordinates from CSV
x = data["x"]

# Extract Y coordinates from CSV
y = data["y"]

# Extract Z values (RL / elevation)
z = data["z"]


# Create evenly spaced values between minimum and maximum X
# This will help create a smooth grid for plotting
xi = np.linspace(x.min(), x.max(), 100)

# Create evenly spaced values between minimum and maximum Y
yi = np.linspace(y.min(), y.max(), 100)

# Convert X and Y into a 2D grid
# Required for contour plotting
xi, yi = np.meshgrid(xi, yi)


# Interpolate the elevation values on the grid
# 'cubic' method gives smoother contours
zi = griddata((x, y), z, (xi, yi), method='cubic')


# Define contour levels (interval of 2 RL units)
levels = np.arange(z.min(), z.max(), 2)


# Draw filled contours with terrain color map
# This gives color shading similar to topographic maps
plt.contourf(xi, yi, zi, levels=levels, cmap="terrain")


# Draw contour lines on top of filled contours
contours = plt.contour(xi, yi, zi, levels=levels, colors="black", linewidths=0.5)


# Label contour lines with RL values
plt.clabel(contours, inline=True, fontsize=8)


# Plot original survey points
plt.scatter(x, y, s=15)


# Label X axis
plt.xlabel("X Coordinate")

# Label Y axis
plt.ylabel("Y Coordinate")

# Title of the graph
plt.title("Contour Map")


# Add color bar showing elevation values
plt.colorbar(label="Elevation (RL)")


# Display the plot
plt.show()
