"""Χωρίζει συνολικά τα λεπτά σε ολόκληρες ώρες και υπόλοιπα λεπτά."""

# Data input
total_minutes = int(input("Δώσε το συνολικό αριθμό των λεπτών: "))

# Data processing
hours = total_minutes // 60
minutes = total_minutes % 60

# Data output
print(f"{total_minutes} λεπτά ισούνται με {hours} ώρες και {minutes} λεπτά.")