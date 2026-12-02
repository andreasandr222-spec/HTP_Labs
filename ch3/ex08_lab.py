"""Μοιράζει ισόποσα κομμάτια πίτσας και υπολογίζει το υπόλοιπο."""

# Data input
slices = int(input("Πόσα κομμάτια πίτσας υπάρχουν; "))
people = int(input("Πόσα άτομα θα μοιραστούν την πίτσα; "))

# Data processing
slices_per_person = slices // people
remaining_slices = slices % people

# Data output
print(f"Κάθε άτομο θα πάρει {slices_per_person} κομμάτια πίτσας.")
print(f"Θα μείνουν {remaining_slices} κομμάτια πίτσας.")