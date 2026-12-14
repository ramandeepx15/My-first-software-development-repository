# Unit 6 - Prepare Task 1: Examples of the scenarios in function_scenarios.md


def calculate_price(price, quantity=1, discount=0):
    """Return the total price after a percentage discount."""
    total = price * quantity
    return total - total * discount / 100


def get_grade(mark):
    """Return the letter grade for a mark out of 100."""
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    return "F"


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def calculate_bmi(weight_kg, height_m):
    """Return BMI rounded to 1 decimal place."""
    return round(weight_kg / height_m ** 2, 1)


def withdraw(balance, amount):
    """Return the new balance and a message; the balance cannot go below zero."""
    if amount > balance:
        return balance, "Insufficient funds"
    return balance - amount, "Withdrawal successful"


def min_and_max(*numbers):
    """Return the smallest and largest of any number of values."""
    return min(numbers), max(numbers)


def print_heading(title):
    """Print a title in the same style every time."""
    print(f"\n=== {title} ===")


print_heading("Shop checkout")
basket = [("Notebook", 2.50, 4), ("Pen", 1.20, 10), ("Bag", 15.00, 1)]
for item, price, quantity in basket:
    print(f"{item}: {calculate_price(price, quantity):.2f}")
print(f"Bag with 20% discount: {calculate_price(15.00, discount=20):.2f}")

print_heading("Student grades")
for student, mark in {"Raman": 82, "Sara": 65, "Ben": 48, "Lina": 35}.items():
    print(f"{student}: {mark} -> {get_grade(mark)}")

print_heading("Temperature readings")
for reading in [0, 21.5, 37, 100]:
    print(f"{reading} C = {celsius_to_fahrenheit(reading):.1f} F")

print_heading("BMI")
print(f"70 kg, 1.75 m -> BMI {calculate_bmi(70, 1.75)}")
print(f"Keyword arguments: BMI {calculate_bmi(height_m=1.60, weight_kg=55)}")

print_heading("Bank account")
balance = 100
for amount in [30, 90]:
    balance, message = withdraw(balance, amount)
    print(f"Withdraw {amount}: {message}, balance is now {balance}")

print_heading("Returning more than one value")
lowest, highest = min_and_max(14, 3, 27, 9)
print(f"Lowest: {lowest}, highest: {highest}")

print_heading("A function with no return")
result = print_heading("Test")
print(f"print_heading returned: {result}")

input("\nPress Enter to exit...")
