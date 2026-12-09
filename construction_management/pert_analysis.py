# PERT: expected time and variance of activities

# Activities
activities = ["A", "B", "C", "D"]

# Time estimates
O = [2, 4, 3, 5]    # Optimistic
M = [4, 5, 6, 7]    # Most likely
P = [8, 6, 9, 11]   # Pessimistic

print("Activity\tExpected Time\tVariance")

for i in range(len(activities)):
    TE = (O[i] + 4*M[i] + P[i]) / 6
    variance = ((P[i] - O[i]) / 6) ** 2

    print(f"{activities[i]}\t\t{TE:.2f}\t\t{variance:.3f}")
