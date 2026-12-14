# Unit 3 - Task 1: Calculate the area of a rectangle


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")


length = get_positive_number("Enter the length of the rectangle: ")
width = get_positive_number("Enter the width of the rectangle: ")

area = length * width

print(f"The area of the rectangle is {area:.2f}")
