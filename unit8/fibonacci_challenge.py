# Unit 8 - Consolidate Task 1: Fibonacci coding challenge with recursion

import sys
import time

NAIVE_LIMIT = 32
call_count = 0


def fib_naive(n):
    """Plain recursion: simple, but recalculates the same values many times."""
    global call_count
    call_count += 1
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n, memo=None):
    """Recursion with memoisation: each value is calculated once and stored."""
    global call_count
    call_count += 1
    if memo is None:
        memo = {0: 0, 1: 1}
    if n in memo:
        return memo[n]
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_iterative(n):
    """A loop version, for comparison with the recursive ones."""
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def run_and_measure(function, n):
    """Run a Fibonacci function and return (result, number of calls, seconds taken)."""
    global call_count
    call_count = 0
    start = time.perf_counter()
    result = function(n)
    return result, call_count, time.perf_counter() - start


def get_number(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Please enter a whole number from {low} to {high}.")


def show_call_tree(n, prefix="", is_last=True):
    """Print every call fib_naive(n) makes, to show the repeated sub-problems."""
    branch = "`-- " if is_last else "|-- "
    label = f"fib({n})" + ("  <- base case" if n <= 1 else "")
    print(prefix + branch + label)
    if n > 1:
        child_prefix = prefix + ("    " if is_last else "|   ")
        show_call_tree(n - 1, child_prefix, False)
        show_call_tree(n - 2, child_prefix, True)


def option_calculate():
    print("\n1. Plain recursion")
    print("2. Recursion with memoisation")
    print("3. Loop (iterative)")
    method = input("Choose a method: ").strip()

    if method == "1":
        n = get_number(f"n (0-{NAIVE_LIMIT}): ", 0, NAIVE_LIMIT)
        result, calls, seconds = run_and_measure(fib_naive, n)
    elif method == "2":
        n = get_number("n (0-5000): ", 0, 5000)
        try:
            result, calls, seconds = run_and_measure(fib_memo, n)
        except RecursionError:
            print(f"RecursionError: n = {n} needs more nested calls than Python allows "
                  f"(limit {sys.getrecursionlimit()}). Use the loop version for large n.")
            return
    elif method == "3":
        n = get_number("n (0-5000): ", 0, 5000)
        result, calls, seconds = run_and_measure(fib_iterative, n)
        calls = "-"
    else:
        print("Invalid choice.")
        return

    print(f"\nfib({n}) = {result}")
    print(f"Function calls: {calls}")
    print(f"Time taken: {seconds:.6f} seconds")


def option_sequence():
    count = get_number("How many Fibonacci numbers (1-50)? ", 1, 50)
    sequence = [fib_memo(i) for i in range(count)]
    print(", ".join(str(number) for number in sequence))


def option_compare():
    print(f"\n{'n':>4} | {'Plain calls':>12} {'Plain time':>12} | {'Memo calls':>10} {'Memo time':>11} | {'Loop time':>10}")
    print("-" * 75)
    for n in [5, 10, 15, 20, 25, 30]:
        _, naive_calls, naive_time = run_and_measure(fib_naive, n)
        _, memo_calls, memo_time = run_and_measure(fib_memo, n)
        _, _, loop_time = run_and_measure(fib_iterative, n)
        print(f"{n:>4} | {naive_calls:>12,} {naive_time:>11.5f}s | {memo_calls:>10} {memo_time:>10.6f}s | {loop_time:>9.6f}s")

    print("\nPlain recursion makes about 1.6 times more calls each time n goes up by 1,")
    print("because it solves the same sub-problems again and again.")
    print("Memoisation needs only about 2n calls, because each value is solved once.")


def option_call_tree():
    n = get_number("Show the call tree for fib(n), n from 1 to 6: ", 1, 6)
    print()
    show_call_tree(n)
    _, calls, _ = run_and_measure(fib_naive, n)
    print(f"\nTotal calls: {calls}. Notice how the same fib values appear more than once.")


def main():
    options = {
        "1": ("Calculate a Fibonacci number", option_calculate),
        "2": ("Show the Fibonacci sequence", option_sequence),
        "3": ("Compare performance", option_compare),
        "4": ("Show the recursive call tree", option_call_tree),
    }

    print("=== Fibonacci Coding Challenge ===")
    while True:
        print("\nMenu:")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice in options:
            options[choice][1]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
