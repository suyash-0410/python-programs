# Plot break-even points for 3 different construction materials
import matplotlib.pyplot as plt

# Quantity
q = list(range(0, 200))

# Cost equations
brick_cost = [50*x + 2000 for x in q]
flyash_cost = [40*x + 3000 for x in q]
block_cost = [35*x + 3500 for x in q]

# Plot
plt.plot(q, brick_cost, label="Brick")
plt.plot(q, flyash_cost, label="Fly Ash Brick")
plt.plot(q, block_cost, label="Concrete Block")

plt.xlabel("Quantity")
plt.ylabel("Total Cost")
plt.title("Break-even Analysis of Construction Materials")
plt.legend()
plt.grid()

plt.show()
