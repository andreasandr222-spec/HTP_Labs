"""Μετρά βαθμούς μέχρι να δωθεί το -1"""

# Data initialization
STOP_VALUE = -1
count = 0

# Data input
grade = int(input("Βαθμός: (-1 για τέλος)"))

# Data processing and output
while grade != STOP_VALUE:
    count = count + 1  # count += 1
    grade = int(input("Βαθμός (-1 για το τέλος):"))

print(f"Καταχωρήθηκαν {count} βαθμοί")