# Unit 3 - Consolidate Task 1: Shape area calculator

import math


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def rectangle_area():
    length = get_positive_number("Enter the length: ")
    width = get_positive_number("Enter the width: ")
    return length * width


def triangle_area():
    base = get_positive_number("Enter the base: ")
    height = get_positive_number("Enter the height: ")
    return 0.5 * base * height


def circle_area():
    radius = get_positive_number("Enter the radius: ")
    return math.pi * radius ** 2


shapes = {
    "1": ("Rectangle", rectangle_area),
    "2": ("Triangle", triangle_area),
    "3": ("Circle", circle_area),
}

while True:
    print("\n--- Shape Area Calculator ---")
    for key, (name, _) in shapes.items():
        print(f"{key}. {name}")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "4":
        print("Goodbye!")
        break
    elif choice in shapes:
        name, calculate = shapes[choice]
        area = calculate()
        print(f"The area of the {name.lower()} is {area:.2f}")
    else:
        print("Invalid choice. Please enter a number from 1 to 4.")
