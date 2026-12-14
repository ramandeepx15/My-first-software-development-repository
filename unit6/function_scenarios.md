# Unit 6 Prepare - Task 1: Functions in Python

## Part 1: Real-world scenarios that repeat an action

| # | Scenario | Action repeated | How a function helps |
|---|----------|-----------------|----------------------|
| 1 | Shop checkout | Working out the price of each item with tax and discount | `calculate_price(price, quantity, discount)` is written once and used for every item in the basket |
| 2 | Student grades | Turning a mark into a grade (A, B, C...) for every student | `get_grade(mark)` keeps the grading rules in one place, so a rule change only needs one edit |
| 3 | Sign-up form | Checking that every input (name, email, age) is valid | `get_valid_number(prompt)` asks again until the input is correct, instead of repeating the same loop for each question |
| 4 | Temperature app | Converting Celsius to Fahrenheit for every reading | `celsius_to_fahrenheit(c)` returns the result, so it can be printed, saved or used in other sums |
| 5 | Bank account | Depositing and withdrawing money many times | `deposit(balance, amount)` and `withdraw(balance, amount)` hold the rules, such as not going below zero |
| 6 | Fitness tracker | Calculating BMI for each person or each week | `calculate_bmi(weight, height)` gives the same correct formula every time |
| 7 | Reports | Printing the same style of heading or table many times | `print_heading(title)` keeps the layout consistent across the whole program |

### Where I have already needed functions
In Units 3 to 5 the same input check was needed many times (for example asking
for a length, a width, a quantity and a price). Writing it once as
`get_positive_number(prompt)` and calling it for each question made the code
shorter and meant fixing a bug in only one place.

### Benefits of using functions
- **No repetition (DRY - Don't Repeat Yourself):** code is written once and reused.
- **Easier to read:** a good name like `calculate_bmi()` explains what the code does.
- **Easier to fix and change:** a change in the function updates every place that uses it.
- **Easier to test:** each function can be checked on its own with known inputs.
- **Teamwork:** different people can work on different functions.

---

## Part 2: Research - fundamentals of functions

### 1. Defining and calling a function
A function is a named block of code that runs only when it is called.
It is defined with the `def` keyword, a name, brackets and a colon. The body is indented.

```python
def greet():
    print("Hello!")

greet()   # calling the function runs the code inside it
```

### 2. Parameters and arguments
- A **parameter** is the variable name in the function definition.
- An **argument** is the actual value passed in when the function is called.

```python
def greet(name):          # name is a parameter
    print(f"Hello, {name}!")

greet("Raman")            # "Raman" is an argument
```

Types of parameters and arguments:

| Type | Example | Meaning |
|------|---------|---------|
| Positional | `area(5, 3)` | Values are matched to parameters in order |
| Keyword | `area(width=3, length=5)` | Values are matched by name, so order does not matter |
| Default value | `def power(n, exp=2):` | The parameter is optional; if left out, 2 is used |
| `*args` | `def total(*numbers):` | Accepts any number of positional arguments as a tuple |
| `**kwargs` | `def profile(**details):` | Accepts any number of keyword arguments as a dictionary |

### 3. Return values
`return` sends a value back to the code that called the function, and ends the function.

```python
def add(a, b):
    return a + b

result = add(2, 3)   # result is 5
```

- A function with no `return` statement returns `None`.
- `print()` only shows a value on screen; `return` gives the value back so it can be stored and reused.
- A function can return several values as a tuple: `return minimum, maximum`.

### 4. Scope
- Variables created inside a function are **local**: they only exist while the function runs.
- Variables created outside all functions are **global**. Functions can read them, but it is better
  to pass values in as parameters and get results back with `return`.

### 5. Docstrings
A docstring is a string on the first line of a function that explains what it does.
It can be read with `help(function_name)`.

```python
def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32
```

### 6. Built-in functions vs user-defined functions
- **Built-in:** already provided by Python, such as `print()`, `len()`, `input()`, `round()`.
- **User-defined:** written by the programmer with `def`, such as the examples above.

---

## Part 3: Examples in code
`functions_examples.py` in this folder puts several of the scenarios above into
working code, showing parameters, default values, keyword arguments, return
values and returning more than one value.

## Sources
- Python documentation - Defining Functions: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
- Python documentation - More on Defining Functions (default, keyword and arbitrary arguments): https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions
- W3Schools - Python Functions: https://www.w3schools.com/python/python_functions.asp
