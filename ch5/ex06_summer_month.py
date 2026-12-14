"""Ελέγχει αν ο μήνας είναι καλοκαιρινός ή όχι."""

# Data Initialization
FIRST_SUMMER_MONTH = 6
LAST_SUMMER_MONTH = 8

# Data input
month = int(input("Δώσε τον αριθμό του μήνα:"))

# Data processing and output
if FIRST_SUMMER_MONTH <= month <= LAST_SUMMER_MONTH:
    print("Ο μήνας είναι καλοκαιρινός!")
else:
    print("Ο μήνας δεν είναι καλοκαιρινός!")