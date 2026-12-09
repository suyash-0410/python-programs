# ABC classification of inventory items
import matplotlib.pyplot as plt

# Inventory data
items = ["Cement", "Steel", "Sand", "Bricks", "Tiles"]
annual_demand = [5000, 2000, 8000, 10000, 1500]
unit_cost = [350, 6000, 1200, 8, 45]

# Calculate Annual Consumption Value
ACV = []
for d, c in zip(annual_demand, unit_cost):
    ACV.append(d * c)

# Combine item data
data = list(zip(items, ACV))

# Sort by highest ACV
data.sort(key=lambda x: x[1], reverse=True)

# Separate values
items_sorted = [i[0] for i in data]
values_sorted = [i[1] for i in data]

# Total value
total = sum(values_sorted)

# Calculate cumulative %
cumulative = []
running = 0

for v in values_sorted:
    running += v
    cumulative.append(running / total * 100)


# ABC classification
categories = []

for p in cumulative:
    if p <= 70:
        categories.append("A")
    elif p <= 90:
        categories.append("B")
    else:
        categories.append("C")


# Display table
print("Item        ACV        Category")

for i in range(len(items_sorted)):
    print(f"{items_sorted[i]:10} {values_sorted[i]:10} {categories[i]}")


# -------- Pareto Chart --------

plt.bar(items_sorted, values_sorted)

plt.ylabel("Annual Consumption Value")
plt.xlabel("Items")

plt.twinx()

plt.plot(items_sorted, cumulative, color="red", marker="o")
plt.ylabel("Cumulative Percentage (%)")
plt.title("ABC Analysis - Pareto Chart")
plt.show()
