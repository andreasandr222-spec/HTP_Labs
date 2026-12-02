"""Υπολογίζει το εμβαδόν και την περίμετρο ορθογωνίου."""

# Data input
length = int(input("Δώσε το μήκος του ορθογωνίου: "))
width = int(input("Δώσε το πλάτος του ορθογωνίου: "))

# Data processing
area = length * width
perimeter = 2 * (length + width)

# Data output
print(f"Εμβαδόν: {area} \nΠερίμετρος: {perimeter}")
