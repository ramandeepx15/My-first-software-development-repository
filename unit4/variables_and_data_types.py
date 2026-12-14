# Unit 4 - Prepare Task 1: Variables, data types and basic arithmetic

# Part 1: Basic arithmetic with variables
a = 20
b = 6

print("--- Part 1: Basic Arithmetic ---")
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** 2 = {a ** 2}")

# Part 2: Data types
whole_number = 42
decimal_number = 3.14
name = "Python"
is_learning = True

print("\n--- Part 2: Data Types ---")
print(f"{whole_number} is {type(whole_number).__name__}")
print(f"{decimal_number} is {type(decimal_number).__name__}")
print(f"'{name}' is {type(name).__name__}")
print(f"{is_learning} is {type(is_learning).__name__}")

print(f"int + float: {whole_number} + {decimal_number} = {whole_number + decimal_number}")
print(f"string * int: '{name}' * 2 = {name * 2}")
print(f"string + string: '{name}' + ' rocks' = {name + ' rocks'}")
print(f"bool + int: {is_learning} + 1 = {is_learning + 1}")
print(f"int to string: str({whole_number}) = '{str(whole_number)}'")
print(f"string to int: int('10') + 5 = {int('10') + 5}")

# Part 3: User input stored in variables
print("\n--- Part 3: User Input ---")
user_name = input("Enter your name: ")

while True:
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        break
    except ValueError:
        print("Invalid input. Please enter numbers only.")

print(f"\nHello {user_name}, here are your results:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")

if num2 != 0:
    print(f"{num1} / {num2} = {num1 / num2:.2f}")
else:
    print("Division by zero is not allowed.")

is_bigger = num1 > num2
print(f"Is the first number bigger than the second? {is_bigger}")
