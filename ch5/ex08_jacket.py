"""Προτείνει ρούχα για να φορέσει κάποιος ανάλογα με τον καιρό."""

# Data Initialization
JACKET_TEMP = 15

# Data input
temperature = int(input("Ποια είναι η θερμοκρασία σήμερα; "))

# Data processing and output
if temperature <= JACKET_TEMP:
    print("Σου προτείνω να φορέσεις ένα μπουφάν.")
else:
    print("Δεν χρειάζεσαι μπουφάν σήμερα.")