"""Μετρά προϊόντα και υπολογίζει το συνολικό κόστος των αγορών και σταματάει όταν ο χρήστης βάλει 0."""
from itertools import count

# Initialize variables
total_cost = 0
count = 0
STOP_PRICE = 0

# Data input
price = float(input("Εισάγετε την τιμή του προϊόντος (ή 0 για έξοδο): "))

# Data processing and output
while price != STOP_PRICE:
    total_cost += price
    count += 1
    price = float(input("Εισάγετε την τιμή του προϊόντος (ή 0 για έξοδο): "))

print(f"Το συνολικό κόστος των αγορών είναι: {total_cost}")
print(f"Το πλήθος των αγορών είναι: {count}")