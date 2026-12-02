"""Διαβάζει 3 ακεραίους αριθμούς και εμφανίζει τον μέσο όρο τους."""

# Data input
num1 = int(input("Δώσε τον πρώτο ακέραιο: "))
num2 = int(input("Δώσε τον δεύτερο ακέραιο: "))
num3 = int(input("Δώσε τον τρίτο ακέραιο: "))

# Data processing
average = (num1 + num2 + num3) // 3

# Data output
print(f"Ο μέσος όρος των αριθμών είναι: {average}")