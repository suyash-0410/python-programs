# Construction Management Programs

These are the Python programs I wrote for the construction management part of my Civil Engineering coursework. Each one covers a practical decision or calculation that a site or project manager deals with, such as planning the schedule, controlling material costs, judging whether a project is worth doing, and finding the point where a project stops losing money.

I wrote them to make the calculations quicker and easier to repeat, and to check my hand calculations against the code.

## Programs in this folder

| File | What it does | Typical use |
|---|---|---|
| `pert_analysis.py` | Estimates project duration using PERT | Planning construction activities and finding the critical path |
| `abc_analysis.py` | Classifies items into A, B and C categories | Controlling material and inventory spending |
| `cost_benefit_analysis.py` | Compares the costs and benefits of a project | Deciding whether a project or option is worth doing |
| `break_even_plot.py` | Finds and plots the break-even point | Understanding how many units must be sold or built to cover costs |

## 1. PERT Analysis (`pert_analysis.py`)

PERT (Program Evaluation and Review Technique) deals with uncertainty in activity durations. Instead of one time estimate, it asks for three:

- **a**: optimistic time (everything goes well)
- **m**: most likely time
- **b**: pessimistic time (things go wrong)

The expected time for each activity is:

$$t_e = \frac{a + 4m + b}{6}$$

The variance, which shows how uncertain that estimate is, is:

$$\sigma^2 = \left(\frac{b - a}{6}\right)^2$$

The program adds up the expected times along each path through the network to find the project duration. The longest path is the **critical path**, because any delay on it delays the whole project. Activities on that path deserve the most attention from the site team.

**Concepts used:** expected duration, variance, critical path, project completion probability.

## 2. ABC Analysis (`abc_analysis.py`)

ABC analysis is based on the idea that a small number of items usually account for most of the money spent. The program ranks materials by their annual consumption value (quantity multiplied by unit cost) and sorts them into three groups:

- **Class A:** the few high-value items that make up roughly 70 to 80 percent of total value. These need tight control, frequent checks and careful ordering.
- **Class B:** the middle group, which needs moderate control.
- **Class C:** the many low-value items that make up a small share of the spending. These can be ordered in bulk with simpler checks.

**Concepts used:** annual consumption value, cumulative percentage, inventory control priority.

## 3. Cost-Benefit Analysis (`cost_benefit_analysis.py`)

This program compares what a project costs with what it returns, so the decision rests on numbers instead of instinct. It works with the initial cost, the annual benefits and costs over the project life, and a discount rate to bring future amounts to present value.

From these it calculates the figures used to judge a project, such as the benefit-cost ratio. A ratio above 1 means the benefits outweigh the costs.

**Concepts used:** present value, discounting, benefit-cost ratio.

## 4. Break-Even Analysis (`break_even_plot.py`)

Break-even analysis finds the volume at which total revenue equals total cost, so a project or product makes neither a profit nor a loss.

The break-even quantity is:

$$Q_{BE} = \frac{F}{P - V}$$

where F is fixed cost, P is the selling price per unit, and V is the variable cost per unit. The program calculates this value and plots the revenue and cost lines so the break-even point is easy to see.

**Concepts used:** fixed and variable costs, contribution margin, break-even point.

## Requirements

- Python 3.8 or newer
- `matplotlib` for the plot in `break_even_plot.py`

Install it with:

```bash
pip install matplotlib
```

## How to run

Open a terminal in this folder and run any program by name, for example:

```bash
python pert_analysis.py
```

Each program asks for its inputs in the terminal. Enter the values as they are requested, and the results appear on screen. The break-even program also opens a graph window.

## Notes

The formulas follow standard construction management and engineering economics methods. The examples I used for testing were taken from class problems and my own practice sums. Check results against your textbook or a hand calculation before using them for an exam or a real project.

## Author

Suyash Waghchoure
B.E. Civil Engineering, JIT Nashik (Savitribai Phule Pune University)
