# Estimation Programs

These two Python programs are part of my Civil Engineering coursework on estimation. Estimation means working out how much material a piece of work will need before construction starts. The quantities these programs produce are the starting point for ordering material and building a cost sheet.

The folder has two programs: one for brick masonry walls and one for the concrete in a staircase. Both ask for dimensions in the terminal, do the calculation, and print the results. I wrote them so I can repeat a calculation quickly with different dimensions and check my hand calculations against the code.

## Programs in this folder

| File | What it calculates | Typical use |
|---|---|---|
| `brick_masonry_estimation.py` | Volume of masonry, number of bricks, wet and dry mortar | Ordering bricks, cement and sand for a wall |
| `staircase_estimation.py` | Number of risers and treads, inclined length, concrete volume | Checking staircase geometry and ordering concrete for the waist slab |

## 1. Brick Masonry Estimation (`brick_masonry_estimation.py`)

This program estimates the quantities for a single brick wall. You enter the length, height and thickness in metres.

**Inputs**

- Wall length, L (m)
- Wall height, H (m)
- Wall thickness, T (m)

**Assumptions built into the program**

- 500 bricks per cubic metre of masonry
- Mortar takes up 30 percent of the wall volume (wet)
- Dry volume factor of 1.33 to convert wet mortar to the dry quantity you need to order

**Calculation**

The program works through these steps:

**Step 1: Volume of masonry**

$$V = L \times H \times T$$

**Step 2: Number of bricks**

$$N = V \times 500$$

The result is printed as a whole number.

**Step 3: Mortar**

$$V_{mortar,wet} = 0.30 \times V$$

$$V_{mortar,dry} = V_{mortar,wet} \times 1.33$$

**Example**

For a wall 4 m long, 3 m high and 0.23 m thick:

- Volume = 4 × 3 × 0.23 = 2.760 m³
- Bricks = 2.760 × 500 = 1380 nos
- Wet mortar = 0.30 × 2.760 = 0.828 m³
- Dry mortar = 0.828 × 1.33 = 1.101 m³

**Limitations**

- The program does not deduct door and window openings. For a wall with openings, subtract their volume yourself before running it, or treat the result as a slightly high estimate.
- No wastage allowance is added to the brick count. For ordering, add about 5 percent for breakage and cutting.
- The 500 bricks per cubic metre and the 30 percent mortar figure are fixed values. They suit the common brick size and joint thickness used in practice, but they are not calculated from the brick dimensions.

## 2. Staircase Estimation (`staircase_estimation.py`)

This program estimates the number of steps and the concrete needed for a waist slab staircase. The waist slab is the sloping slab under the steps.

**Inputs**

- Floor height, H (m)
- Riser height, R (m)
- Tread length, T (m)
- Stair width, W (m)
- Waist slab thickness, t (m)

**Calculation**

**Step 1: Number of risers and treads**

$$n_{risers} = \frac{H}{R}$$

$$n_{treads} = n_{risers} - 1$$

The number of risers is shown rounded to a whole number. The calculations use the exact value.

**Step 2: Horizontal length of the flight**

$$L_{horizontal} = n_{treads} \times T$$

**Step 3: Sloping length of the slab**

$$L_{slope} = \sqrt{L_{horizontal}^2 + H^2}$$

**Step 4: Concrete volume**

$$V = L_{slope} \times W \times t$$

**Example**

For a floor height of 3.0 m, riser 0.15 m, tread 0.30 m, width 1.0 m and waist thickness 0.12 m:

- Risers = 3.0 ÷ 0.15 = 20
- Treads = 20 − 1 = 19
- Horizontal length = 19 × 0.30 = 5.70 m
- Sloping length = √(5.70² + 3.0²) = 6.441 m
- Concrete volume = 6.441 × 1.0 × 0.12 = 0.773 m³

**Limitations**

- The volume covers only the waist slab. It does not include the concrete in the steps themselves, which are triangular in section, so the total concrete will be somewhat higher. Add the step volume separately if you need an accurate figure.
- The program does not check whether the riser and tread suit comfortable stair proportions, such as the 2R + T rule used in practice. Check this separately.
- If the floor height is not an exact multiple of the riser height, the number of risers will not be a whole number. The program does not round it or adjust the riser height, so the rise must be made equal in the actual layout.
- No wastage allowance is added to the concrete. Add one before ordering.
- The program does not include landings or a separate waist slab for them.

## Requirements

- Python 3.8 or newer
- Uses only the built-in `math` module, so no extra libraries are needed

## How to run

Open a terminal in this folder and run either program by name:

```bash
python brick_masonry_estimation.py
```

```bash
python staircase_estimation.py
```

Each program asks for its inputs one at a time. Enter values in metres. The results appear on screen.

## Checking the results

Estimates depend on the inputs and the allowances. Before ordering material for a real job, check one sample wall or staircase by hand and compare it with the program output. Adjust the wastage and dry-volume figures to suit local practice and the site.

## Author

Suyash Waghchoure
B.E. Civil Engineering, JIT Nashik (Savitribai Phule Pune University)
