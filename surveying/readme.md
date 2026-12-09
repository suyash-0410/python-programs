# Surveying Programs

These two Python programs are part of my Civil Engineering coursework on surveying. Surveying is the work of finding positions and levels on the ground, and it underpins setting out a building, preparing a site plan and checking the levels of a site before construction starts.

The first program calculates the horizontal distance and height difference to a staff point using the tacheometric (stadia) method. The second reads survey points from a file and draws a contour map of the site. I wrote them so I can repeat the calculations quickly and check my field and office work against the code.

## Programs in this folder

| File | What it calculates | Typical use |
|---|---|---|
| `tacheometry.py` | Horizontal distance, vertical difference and reduced level (RL) of a staff point | Finding the distance and level of a point from a single instrument station |
| `contour_map.py` | Contour map of a site, with filled colour bands, labelled contour lines and the survey points | Showing the shape of the ground from a set of spot levels |

## 1. Tacheometry (`tacheometry.py`)

Tacheometry, also called the stadia method, finds distance and height from a theodolite reading without chaining the ground. The instrument has stadia hairs, and the staff intercept between them, multiplied by a constant, gives the distance. The vertical angle gives the height difference.

**Inputs**

- Staff intercept, s (m): the difference between the upper and lower stadia readings
- Vertical angle, θ, entered as degrees, minutes and seconds
- RL of the instrument station (m)
- Central staff reading (m): the reading on the middle hair

The program converts the angle to decimal degrees and then to radians:

$$\theta_{deg} = d + \frac{m}{60} + \frac{s_{sec}}{3600}$$

**Assumptions built into the program**

- Multiplying constant K = 100
- Additive constant C = 0
- The line of sight is inclined at angle θ, and the staff is held vertically

**Calculation**

**Step 1: Horizontal distance**

$$D = K \, s \cos^2\theta + C \cos\theta$$

**Step 2: Vertical difference between the instrument axis and the staff point**

$$V = \frac{K \, s \sin 2\theta}{2} + C \sin\theta$$

**Step 3: RL of the staff point**

$$RL_{staff} = RL_{instrument} + V - h$$

where h is the central staff reading. The program prints D, V and RL_staff to three decimal places.

**Example**

For a staff intercept of 1.250 m, a vertical angle of 10° 00' 00", an instrument RL of 100.000 m and a central staff reading of 1.500 m:

- θ = 10°, cos θ = 0.98481, cos²θ = 0.96985, sin 2θ = 0.34202
- D = 100 × 1.250 × 0.96985 = 121.231 m
- V = 100 × 1.250 × 0.34202 ÷ 2 = 21.376 m
- RL = 100.000 + 21.376 − 1.500 = 119.876 m

**Sign convention**

Angles above the horizontal are positive and give a rise. Because sin 2θ changes sign with θ, a depression angle entered as a negative value gives a negative V, which means the staff point is below the instrument. The distance uses cos²θ, which is the same for positive and negative angles.

**Limitations**

- The constant K = 100 and the additive constant C = 0 are fixed in the code. Many instruments have a stadia constant of 100 but some do not, and C is seldom zero in practice. Check both against the instrument's specification.
- The program takes the staff intercept directly. It does not calculate it from the upper and lower readings, so subtract those yourself before running it.
- The program does not check the input angle for range or for a zero intercept.
- The angle must be read as a vertical angle to the line of sight. A horizontal angle or a zenith angle will give wrong results without any warning.
- The formula assumes the staff is held vertical. A staff held out of plumb introduces an error that the program does not correct.

## 2. Contour Map (`contour_map.py`)

This program reads survey points from a file called `contour.csv`, interpolates the elevation across the site, and draws a contour map. The file must be in the same folder and must have four columns named `point`, `x`, `y` and `z`, where z is the reduced level of each point.

**Steps the program follows**

1. Reads the CSV file and prints its first row as a check.
2. Creates a 100 × 100 grid covering the full range of x and y.
3. Interpolates the z values onto the grid using SciPy's `griddata` with the cubic method. Cubic interpolation gives smooth contours.
4. Sets the contour levels from the minimum to the maximum z value, at intervals of 2 RL units.
5. Draws filled colour bands using the terrain colour map, with black contour lines on top.
6. Labels the contour lines with their RL values and marks the original survey points with dots.
7. Adds axis labels, a title and a colour bar showing elevation.

**Interpreting the map**

Each contour line joins points that have the same RL. Closely spaced contours mean a steep slope, and widely spaced contours mean a gentle slope. Closed rings show a hill or a depression, and the labels show which way the ground falls.

**Limitations**

- The contour interval is fixed at 2 RL units in the code. A site with a small total height range may need a smaller interval, and a large site may need a bigger one.
- The levels are created with `np.arange`, which stops just before the maximum value. If the highest point is not reached by the interval, the top contour may be missing from the map. Check the colour bar against the highest RL in the file.
- Cubic interpolation can overshoot between survey points, so the contours can show small bumps that do not exist on the ground. The result is most reliable near the survey points and less reliable in large gaps between them.
- The grid is only drawn within the area covered by the points. Outside the convex hull of the points, the interpolation returns no value, so the map has blank corners and edges.
- The map has no north arrow, scale bar or grid coordinates in real-world units. The axes show whatever units the x and y values use in the file.
- The program does not check the data for duplicate points or for z values that are clearly wrong.

## Requirements

- Python 3.8 or newer
- `pandas` for reading the CSV file in `contour_map.py`
- `numpy` and `scipy` for interpolation in `contour_map.py`
- `matplotlib` for plotting in `contour_map.py`
- `math`, which is built in, for `tacheometry.py`, so no extra libraries are needed for it

Install the libraries for the contour program with:

```bash
pip install pandas numpy scipy matplotlib
```

## How to run

Open a terminal in this folder and run either program by name:

```bash
python tacheometry.py
```

```bash
python contour_map.py
```

`tacheometry.py` asks for its inputs one at a time, then prints the results. `contour_map.py` needs `contour.csv` in the same folder. It opens the plot window and prints the first row of the data in the terminal.

## Checking the results

For the tacheometry program, compare the output with a hand calculation using the example above, and check the sign of V for a depression angle. For the contour map, check the RL range shown on the colour bar against the lowest and highest z values in `contour.csv`, and look at the contour lines near the survey points to confirm they match the recorded levels.

## Author

Suyash Waghchoure
B.E. Civil Engineering, JIT Nashik (Savitribai Phule Pune University)
