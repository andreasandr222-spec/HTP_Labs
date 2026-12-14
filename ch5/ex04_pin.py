"""Ζητάει το PIN και ελέγχει αν είναι σωστό."""

# Data initialization
SECRET_PIN = 1234

# Data input
pin = int(input("Δώσε το PIN:"))

# Data processing and output
while pin != SECRET_PIN:
    print("Το PIN είναι λάθος!")
    pin = int(input("Δώσε το PIN:"))
print("Το PIN είναι σωστό!")