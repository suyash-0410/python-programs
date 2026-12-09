# Strength of Materials Programs

These four Python programs are part of my Civil Engineering coursework on strength of materials. The subject deals with how members such as bars, beams and columns carry loads, how much they deform, and when they fail. The programs cover strain energy stored in a member, the deflection of a beam, the buckling load of a column, and the stress-strain behaviour of a material.

Two of the programs are calculators that ask for values in the terminal. The other two work from data files. I wrote them so I can repeat calculations quickly with different values and check my hand solutions against the code.

## Programs in this folder

| File | What it does | Typical use |
|---|---|---|
| `strain_energy_calculator.py` | Strain energy for axial loading, bending and torsion | Checking the energy stored in a member under one type of load |
| `euler_buckling_calculator.py` | Euler buckling load for a column with a rectangular or circular section and four end conditions | Finding the load at which a slender column buckles |
| `stress_strain_plotter.py` | Stress-strain curve from a data file, with peak stress, modulus of elasticity and toughness | Reading the main properties of a material from a test record |
| `deflection_regression.py` | Linear regression model that predicts beam deflection from load, span, modulus and second moment of area | Exploring how the beam variables relate to deflection |

## 1. Strain Energy (`strain_energy_calculator.py`)

Strain energy is the energy a member stores when it is loaded and deforms elastically. The program asks you to choose one of three load types and then enters the values for that case. It uses the standard expression for each case, assuming a uniform section and a constant load along the length.

**Axial loading**

The member is loaded along its axis with a load P. The inputs are the load in newtons, the length in metres, the area in square metres and Young's modulus in N/m².

$$U = \frac{P^2 L}{2AE}$$

**Bending**

The member carries a bending moment M. The inputs are the moment in newton-metres, the length, Young's modulus and the second moment of area I in m⁴.

$$U = \frac{M^2 L}{2EI}$$

**Torsion**

The member is twisted by a torque T. The inputs are the torque in newton-metres, the length, the modulus of rigidity G and the polar moment of area J in m⁴.

$$U = \frac{T^2 L}{2GJ}$$

**Example (axial)**

For a load of 10 000 N on a member 2 m long, with an area of 0.001 m² and E = 2 × 10¹¹ N/m²:

$$U = \frac{(10\,000)^2 \times 2}{2 \times 0.001 \times 2 \times 10^{11}} = 0.5 \text{ J}$$

**Limitations**

- The formulas assume the load, section and material are constant along the length. A member with changing section or a varying load needs integration over its length, which the program does not do.
- The program does not check for stresses beyond the elastic limit. The energy formulas are valid only while the material behaves elastically.
- Invalid entries, such as a zero area or a negative length, are not checked.

## 2. Euler Buckling (`euler_buckling_calculator.py`)

A slender column under compression can fail suddenly by buckling, which happens well before the material reaches its crushing stress. Euler's theory gives the load at which the column starts to buckle. The program asks for the section, the material and the length, and then the end conditions.

**Section**

For a rectangular section with breadth b and depth d, the program uses the second moment of area about the axis of bending:

$$I = \frac{b d^3}{12}$$

For a circular section of diameter d:

$$I = \frac{\pi d^4}{64}$$

**End conditions and effective length**

The effective length depends on how the ends are restrained. The program uses these values of the effective length factor K:

| End condition | Option | K |
|---|---|---|
| Hinged at both ends | 1 | 1.0 |
| Fixed at one end, free at the other | 2 | 2.0 |
| Fixed at one end, hinged at the other | 3 | 0.7 |
| Fixed at both ends | 4 | 0.5 |

The effective length is:

$$L_{eff} = K \times L$$

**Buckling load**

$$P_{cr} = \frac{\pi^2 E I}{L_{eff}^2}$$

The program prints the second moment of area in m⁴, the effective length in metres, and the buckling load in kN.

**Example**

For a circular column of diameter 0.1 m and length 3 m, hinged at both ends, with E = 2 × 10¹¹ N/m²:

- I = π × 0.1⁴ / 64 = 4.909 × 10⁻⁶ m⁴
- L_eff = 1.0 × 3 = 3 m
- P_cr = π² × 2 × 10¹¹ × 4.909 × 10⁻⁶ / 3² = 1.077 × 10⁶ N, or 1076.6 kN

**Limitations**

- The formula applies only to slender columns that behave elastically. Short columns fail by crushing, and their behaviour is not described by this formula.
- The program does not check whether the column is slender enough for the formula to apply.
- The program assumes a perfectly straight column, a load applied exactly along the axis, and a uniform material.
- The program does not check the section values for a zero or negative input.

## 3. Stress-Strain Curve (`stress_strain_plotter.py`)

This program reads a file called `stress_strain.csv`, which must have two columns named `strain` and `stress`. It plots the stress-strain curve and calculates three properties from the data.

**Peak stress**

The peak stress is the largest value in the stress column. It is shown in MPa.

**Modulus of elasticity**

The modulus is taken as the slope of a straight line fitted to the first five points, using a least-squares fit. This gives the initial slope of the curve. It is shown in MPa.

This method works only if the first five points lie on the straight, elastic part of the curve. If the data starts with a curved region or a setting-in effect, the modulus will be underestimated. The first five points should be checked against the plot.

**Toughness**

Toughness is the area under the stress-strain curve, found with the
