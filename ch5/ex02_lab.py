"""Διαβάζει θερμοκρασία και εμφανίζει εάν υπάρχει παγωνιά."""

# Data input
temperature = int(input("Θερμοκρασία:"))

# Data processing and output
if temperature <0:
    print("Έχει παγωνιά!")
else:
    print("Δέν έχει παγωνιά!")