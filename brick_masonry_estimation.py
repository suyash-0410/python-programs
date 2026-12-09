print("BRICK MASONRY ESTIMATION (As per IS Standards)")
print("")

# Input wall dimensions
L = float(input("Enter Wall Length (m): "))
H = float(input("Enter Wall Height (m): "))
T = float(input("Enter Wall Thickness (m): "))

# Standard values (IS practice)
bricks_per_m3 = 500  # bricks
mortar_percent = 0.30  # 30%
dry_factor = 1.33  # Dry volume factor

# Volume of masonry
V = L * H * T

# Number of bricks
N = V * bricks_per_m3

# Mortar volumes
Vm_wet = mortar_percent * V
Vm_dry = Vm_wet * dry_factor

# Output
print("\n----- ESTIMATION RESULT -----")

print(f"Volume of Masonry = {V:.3f} m³")

print(f"Number of Bricks = {int(N)} Nos")

print(f"Wet Mortar Volume = {Vm_wet:.3f} m³")

print(f"Dry Mortar Volume = {Vm_dry:.3f} m³")

print("")
