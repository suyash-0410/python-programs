# STRAIN ENERGY CALCULATOR
# Name  : OMKAR SHIRSATH
# Class : SE CIVIL
# Roll  : 22

print("STRAIN ENERGY CALCULATOR")
print("1. Axial Loading")
print("2. Bending")
print("3. Torsion")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    P = float(input("Enter Load (N): "))
    L = float(input("Enter Length (m): "))
    A = float(input("Enter Area (m^2): "))
    E = float(input("Enter Young's Modulus (N/m^2): "))

    U = (P**2 * L) / (2 * A * E)

    print("Strain Energy (Axial) =", U, "Joules")

elif choice == 2:
    M = float(input("Enter Bending Moment (Nm): "))
    L = float(input("Enter Length (m): "))
    E = float(input("Enter Young's Modulus (N/m^2): "))
    I = float(input("Enter Moment of Inertia (m^4): "))

    U = (M**2 * L) / (2 * E * I)

    print("Strain Energy (Bending) =", U, "Joules")

elif choice == 3:
    T = float(input("Enter Torque (Nm): "))
    L = float(input("Enter Length (m): "))
    G = float(input("Enter Modulus of Rigidity (N/m^2): "))
    J = float(input("Enter Polar Moment (m^4): "))

    U = (T**2 * L) / (2 * G * J)

    print("Strain Energy (Torsion) =", U, "Joules")

else:
    print("Invalid Choice!")
