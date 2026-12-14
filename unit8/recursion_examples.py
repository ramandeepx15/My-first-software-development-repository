# Unit 8 - Prepare Task 1: Recursive solutions to the problems in recursion_problems.md

import time
from functools import lru_cache


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@lru_cache(maxsize=None)
def fibonacci_memo(n):
    """Same as fibonacci(), but each answer is saved so it is only worked out once."""
    if n <= 1:
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


def sum_of_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_of_digits(n // 10)


def is_palindrome(word):
    word = word.lower()
    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])


def hanoi(discs, start, spare, end, moves):
    """Add the moves needed to move discs from start to end into the moves list."""
    if discs == 0:
        return
    hanoi(discs - 1, start, end, spare, moves)
    moves.append(f"Move disc {discs} from {start} to {end}")
    hanoi(discs - 1, spare, start, end, moves)


def sierpinski(depth):
    """Return the lines of a Sierpinski triangle made of 3 smaller copies of itself."""
    if depth == 0:
        return ["*"]
    smaller = sierpinski(depth - 1)
    padding = " " * (2 ** (depth - 1))
    top = [padding + line + padding for line in smaller]
    bottom = [line + " " + line for line in smaller]
    return top + bottom


def nesting_dolls(size, level=1):
    indent = "  " * level
    if size == 1:
        print(indent + "Doll 1 - the smallest, it does not open")
        return
    print(indent + f"Doll {size} - open it...")
    nesting_dolls(size - 1, level + 1)


print("=== Factorial ===")
for n in [0, 1, 5, 10]:
    print(f"{n}! = {factorial(n)}")

print("\n=== Fibonacci sequence ===")
print(", ".join(str(fibonacci(n)) for n in range(15)))

print("\n=== Fibonacci speed: plain vs memoised ===")
start = time.perf_counter()
plain = fibonacci(28)
plain_time = time.perf_counter() - start
start = time.perf_counter()
memo = fibonacci_memo(28)
memo_time = time.perf_counter() - start
print(f"fibonacci(28)      = {plain}  in {plain_time:.4f} seconds")
print(f"fibonacci_memo(28) = {memo}  in {memo_time:.6f} seconds")

print("\n=== Sum of digits ===")
for n in [472, 9, 123456]:
    print(f"{n} -> {sum_of_digits(n)}")

print("\n=== Palindromes ===")
for word in ["racecar", "Level", "python", "a"]:
    print(f"{word}: {is_palindrome(word)}")

print("\n=== Russian nesting dolls ===")
nesting_dolls(5)

print("\n=== Towers of Hanoi (3 discs) ===")
moves = []
hanoi(3, "A", "B", "C", moves)
for move in moves:
    print(move)
print(f"Total moves: {len(moves)}")

print("\n=== Sierpinski triangle (depth 3) ===")
for line in sierpinski(3):
    print(line)

input("\nPress Enter to exit...")
