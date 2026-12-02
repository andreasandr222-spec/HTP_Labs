"""Διαβάζει 3 ακεραίους από το χρήστη και εμφανίζει τον μέγιστο και τον ελάχιστο."""

# Data input
num1 = int(input("Δώσε τον πρώτο ακέραιο: "))
num2 = int(input("Δώσε τον δεύτερο ακέραιο: "))
num3 = int(input("Δώσε τον τρίτο ακέραιο: "))

# Data processing
max_num = max(num1, num2, num3)
min_num = min(num1, num2, num3)

# Data output
print(f"Ο μέγιστος ακέραιος είναι: {max_num}.")
print(f"Ο ελάχιστος ακέραιος είναι: {min_num}.")