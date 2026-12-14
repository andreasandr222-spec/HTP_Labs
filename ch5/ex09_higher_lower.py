"""O παίκτης καλείται να μαντέψει έναν μυστικό αριθμό μεταξύ 1 και 50."""

# Data Initialization
SECRET = 25
found = False
attempts = 0

# Data input, processing and output
while not found:
    guess = int(input("Μάντεψε έναν αριθμό μεταξύ 1 και 50: "))
    attempts += 1

    if guess == SECRET:
        found = True
        print(f"Συγχαρητήρια! Βρήκες τον αριθμό {SECRET} σε {attempts} προσπάθειες.")
    elif guess < SECRET:
        print("Ο αριθμός που μάντεψες είναι μικρότερος από τον μυστικό αριθμό. Προσπάθησε ξανά.")
    else:
        print("Ο αριθμός που μάντεψες είναι μεγαλύτερος από τον μυστικό αριθμό. Προσπάθησε ξανά.")