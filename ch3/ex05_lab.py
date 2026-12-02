"""Μετατροπή ημερών σε ώρες και λεπτά."""

# Data input
days = int(input("Δώσε τον αριθμό των ημερών: "))

# Data processing
hours = days * 24
minutes = hours * 60

# Data output
print(f"{days} ημέρες ισούνται με {hours} ώρες ή {minutes} λεπτά.")