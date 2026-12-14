"""Διαβάζει την ηλικία και διαβάζει την ηλικιακή κατηγορία."""

# Data input
age = int(input("Ηλικία:"))

# Data processing and output
if age < 12:
    print("Παιδί")
elif age < 18:
    print("Έφηβος")
else:
    print("Ενήλικας")