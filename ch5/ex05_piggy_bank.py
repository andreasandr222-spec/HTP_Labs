"""Αθροίζει τα νομίσματα που υπάρχουν σε ένα κουμπαρά και ελέγχει στόχο 50 ευρώ."""

# Data Initialization
total = 0
TARGET = 50
STOP_VALUE = 0

# Data input
coin = int(input("Κατάθεση: "))

# Data processing and output
while coin != STOP_VALUE:
    total += coin
    if total >= TARGET:
        print(f"Συνολικό ποσό: {total} ευρώ. Στόχος επιτευχθείς!")
        break
    else:
        print(f"Συνολικό ποσό: {total} ευρώ. Στόχος όχι επιτευχθείς! Λείπουν {TARGET - total} ευρώ.")
        coin = int(input("Κατάθεση: "))