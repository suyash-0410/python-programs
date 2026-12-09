# Fluid Mechanics Programs

These two Python programs are part of my Civil Engineering coursework on fluid mechanics. Fluid mechanics explains how water moves through pipes and how it rises in narrow tubes, and both topics come up often in water supply, drainage, and site work.

The first program calculates the head loss in a pipe for a range of flow conditions. The second calculates the surface tension of water from the height it rises in tubes of different radius. I wrote them so I could repeat the calculations quickly and check my hand solutions against the code.

## Programs in this folder

| File | What it calculates | Typical use |
|---|---|---|
| `friction_factor.py` | Friction factor and total head loss for several Reynolds numbers | Estimating energy loss in a pipe for a given flow condition |
| `surface_tension.py` | Surface tension of water from capillary rise, with a plot of rise against tube radius | Checking the surface tension of water from a capillary tube experiment |

## 1. Friction Factor and Head Loss (`friction_factor.py`)

This program finds the friction factor and the total head loss for a pipe at five Reynolds numbers: 500, 1500, 5000, 20000 and 50000. The pipe and flow data are fixed in the code and are not entered by the user.

### Fixed inputs

| Quantity | Symbol | Value |
|---|---|---|
| Pipe length | L | 50 m |
| Pipe diameter | D | 0.1 m |
| Velocity | V | 2 m/s |
| Gravity | g | 9.81 m/s² |
| Minor loss coefficient | K | 2 |

### Friction factor

The program chooses the formula according to the Reynolds number.

For laminar flow, where Re < 2000:

$$f = \frac{64}{Re}$$

For turbulent flow, where Re ≥ 2000, the program uses the Blasius equation:

$$f = \frac{0.316}{Re^{0.25}}$$

### Head loss

The major head loss is found with the Darcy-Weisbach equation:

$$h_f = \frac{f \, L \, V^2}{D \times 2g}$$

The minor loss at the fittings is:

$$h_m = K \frac{V^2}{2g}$$

The total head loss is the sum of the two:

$$h_{total} = h_f + h_m$$

### Results

With the fixed data, the program prints the following values. These were checked by hand, and the program output should match them.

| Reynolds number | Friction factor | Total head loss (m) |
|---|---|---|
| 500 | 0.1280 | 13.45 |
| 1500 | 0.0427 | 4.76 |
| 5000 | 0.0376 | 4.24 |
| 20000 | 0.0266 | 3.12 |
| 50000 | 0.0211 | 2.56 |

### Limitations

- The velocity and the pipe data are fixed, so the Reynolds numbers are entered directly rather than calculated from velocity, diameter and viscosity. Changing the velocity in the code does not change the Reynolds numbers in the list.
- The Blasius equation is valid for turbulent flow in smooth pipes with Reynolds numbers from about 4000 to 100000. The program applies it from Re = 2000, so results between 2000 and 4000 are approximate.
- The formula is for smooth pipes only. For rough pipes, the friction factor depends on the relative roughness and should be read from the Moody diagram or calculated with the Colebrook equation.
- Only one minor loss coefficient is used for all fittings combined.

## 2. Surface Tension from Capillary Rise (`surface_tension.py`)

This program calculates the surface tension of water from the height to which it rises in capillary tubes. When a narrow tube is placed in water, the water climbs up the tube. The height depends on the surface tension, the density of the liquid, the tube radius and the contact angle. This is known as Jurin's law.

### Formula

The program rearranges Jurin's law to find the surface tension:

$$T = \frac{h \, \rho \, g \, r}{2 \cos\theta}$$

where:

- h is the capillary rise (m)
- ρ is the density of water, 1000 kg/m³
- g is gravity, 9.81 m/s²
- r is the tube radius (m)
- θ is the contact angle, set to 0° for clean water, so cos θ = 1

### Data used

| Tube radius (m) | Capillary rise (m) |
|---|---|
| 0.0005 | 0.030 |
| 0.0007 | 0.025 |
| 0.0010 | 0.020 |

### Results

The program prints a table of radius, height and surface tension. For the three tubes above, the calculated values are:

| Radius (m) | Height (m) | Surface tension (N/m) |
|---|---|---|
| 0.000500 | 0.030 | 0.0736 |
| 0.000700 | 0.025 | 0.0858 |
| 0.001000 | 0.020 | 0.0981 |

Clean water at about 20 °C has a surface tension of around 0.072 N/m. The first result is close to this value. The other two are higher, which suggests that the rise heights in the data are less accurate than the calculation, or that the contact angle is not exactly zero. Treat these figures as a comparison exercise, not a precise measurement.

### Plot

The program also plots capillary rise against tube radius. The plot is a visual check that the rise falls as the radius increases, as Jurin's law predicts. The plot does not affect the calculated surface tension.

### Limitations

- The contact angle is fixed at 0°, which is only accurate for water on clean glass.
- The density is fixed at 1000 kg/m³, which holds only for water at about 4 °C. Surface tension also changes with temperature, and the program does not account for this.
- The program does not calculate the average surface tension from the three tubes. Each row is calculated separately.

## Requirements

- Python 3.8 or newer
- `matplotlib` for the plot in `surface_tension.py`
- `numpy`, which is imported in `surface_tension.py`. It is not used in the calculation, but the program will not run without it installed.

Install both with:

```bash
pip install matplotlib numpy
```

## How to run

Open a terminal in this folder and run either program by name:

```bash
python friction_factor.py
```

```bash
python surface_tension.py
```

`friction_factor.py` prints its table in the terminal. `surface_tension.py` prints its table and then opens a plot window, which must be closed before the program ends.

## Author

Suyash Waghchoure
B.E. Civil Engineering, JIT Nashik (Savitribai Phule Pune University)
