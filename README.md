# Civil Engineering Python Programs

A collection of 16 Python programs that solve common civil engineering problems, from structural mechanics and estimation to surveying, material testing and data analysis.

## Programs

| # | File | What it does |
|---|------|--------------|
| 1 | `strain_energy_calculator.py` | Calculates strain energy stored in a member under axial loading, bending or torsion. |
| 2 | `euler_buckling_calculator.py` | Finds the critical buckling load of a column using Euler's theory, for rectangular or circular sections and four end conditions. |
| 3 | `brick_masonry_estimation.py` | Estimates masonry volume, number of bricks, and wet and dry mortar volume for a wall. |
| 4 | `staircase_estimation.py` | Estimates the number of risers and treads and the concrete volume for a staircase. |
| 5 | `break_even_plot.py` | Plots cost against quantity for brick, fly ash brick and concrete block to show their break-even points. |
| 6 | `cost_benefit_analysis.py` | Computes the benefit-cost ratio for several projects and checks whether each is economically feasible. |
| 7 | `contour_map.py` | Builds a contour map with elevation shading from survey data in a CSV file (`contour.csv`). |
| 8 | `tacheometry.py` | Calculates horizontal distance, vertical difference and staff-point RL from tacheometric readings. |
| 9 | `statistical_analysis.py` | Computes mean, standard deviation and mode of cement and aggregate test data, then classifies the material. |
| 10 | `stress_strain_plotter.py` | Plots a stress-strain curve from a CSV file (`stress_strain.csv`) and finds peak stress, modulus of elasticity and toughness. |
| 11 | `surface_tension.py` | Calculates the surface tension of water from capillary rise in tubes of different radii and plots rise against radius. |
| 12 | `friction_factor.py` | Finds the friction factor and total head loss in a pipe for laminar and turbulent flow at different Reynolds numbers. |
| 13 | `abc_analysis.py` | Classifies inventory items into A, B and C categories by annual consumption value and draws a Pareto chart. |
| 14 | `pert_analysis.py` | Calculates expected time and variance for project activities using PERT estimates. |
| 15 | `concrete_strength_regression.py` | Trains a linear regression model to predict concrete compressive strength from mix proportions (`concrete1.csv`). |
| 16 | `deflection_regression.py` | Trains a linear regression model to predict beam deflection from load, span, E and I (`deflection.csv`). |

## Requirements

- Python 3.9 or newer
- Libraries: `numpy`, `pandas`, `scipy`, `matplotlib`, `scikit-learn`, `openpyxl`

```
pip install numpy pandas scipy matplotlib scikit-learn openpyxl
```

## How to run

```
python strain_energy_calculator.py
```

Programs 7, 10, 15 and 16 read a CSV file, so keep that file in the same folder as the script.
