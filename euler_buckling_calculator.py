# BUCKLING LOAD ON COLUMN USING EULER'S THEORY
import math

print("EULER BUCKLING (WITH SECTION TYPE)")

print("1. Rectangular Section")
print("2. Circular Section")

sec = int(input("Choose section (1/2): "))

E = float(input("Enter Young's Modulus (N/m^2): "))
L = float(input("Enter Length (m): "))

if sec == 1:
    b = float(input("Enter Breadth (m): "))
    d = float(input("Enter Depth (m): "))

    I = (b * d**3) / 12

elif sec == 2:
    d = float(input("Enter Diameter (m): "))

    I = (math.pi * d**4) / 64

else:
    print("Invalid section")
    exit()

print("\nEnd Conditions:")
print("1. Hinged-Hinged")
print("2. Fixed-Free")
print("3. Fixed-Hinged")
print("4. Fixed-Fixed")

c = int(input("Choose (1-4): "))

K_values = {1: 1.0, 2: 2.0, 3: 0.7, 4: 0.5}

K = K_values.get(c, None)

if K is None:
    print("Invalid choice")
    exit()

Leff = K * L
Pcr = (math.pi**2 * E * I) / (Leff**2)

print("\nMoment of Inertia =", I, "m^4")
print("Effective Length =", Leff, "m")
print("Buckling Load =", Pcr / 1000, "kN")
