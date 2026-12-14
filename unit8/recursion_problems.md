# Unit 8 Prepare - Task 1: Recognising Recursion

**Recursion** is when a problem is solved by breaking it into a **smaller version of the same problem**.
In programming, a recursive function is a function that calls itself.

Every recursive solution has two parts:

- **Base case:** the smallest version of the problem, which can be answered straight away. This is where the recursion stops.
- **Recursive case:** the step that breaks the problem into a smaller sub-problem of the same kind and calls itself on it. Each call must move closer to the base case.

---

## Part 1: Real-world problems with recursive characteristics

### Mathematical sequences

| Problem | Recurring sub-problem (pattern) | Base case | Recursive case |
|---------|--------------------------------|-----------|----------------|
| **Factorial** `5! = 5 x 4 x 3 x 2 x 1` | `5!` contains `4!`, which contains `3!` ... | `0! = 1` | `n! = n x (n-1)!` |
| **Fibonacci sequence** `0, 1, 1, 2, 3, 5, 8, 13...` | Each number is built from the two before it | `fib(0) = 0`, `fib(1) = 1` | `fib(n) = fib(n-1) + fib(n-2)` |
| **Powers** `2^5 = 2 x 2 x 2 x 2 x 2` | `2^5` is `2 x 2^4` | `x^0 = 1` | `x^n = x x x^(n-1)` |
| **Sum of a list** `[4, 7, 2]` | The sum is the first item plus the sum of the rest | Empty list has sum 0 | `sum(list) = first + sum(rest)` |
| **Sum of digits** `472 -> 4 + 7 + 2` | The last digit plus the digit sum of the number without it | A single digit is its own sum | `digits(472) = 2 + digits(47)` |

### Fractals (shapes made of smaller copies of themselves)

| Problem | Recurring sub-problem (pattern) | Base case | Recursive case |
|---------|--------------------------------|-----------|----------------|
| **Sierpinski triangle** | A triangle made of 3 smaller Sierpinski triangles | Depth 0: draw one plain triangle | Draw 3 half-size Sierpinski triangles in the corners |
| **Koch snowflake** | Each line is replaced by 4 shorter lines with a bump in the middle | Depth 0: draw a straight line | Draw 4 Koch curves, each 1/3 the length |
| **Tree branches** | Every branch splits into two smaller branches, which split again | The branch is too short, so draw a leaf | Draw a branch, then two smaller trees from its end |
| **Romanesco broccoli / fern leaves** | Each part of the plant looks like the whole plant | The smallest bud or leaflet | Each section grows smaller copies of itself |

### Everyday and computing problems

| Problem | Recurring sub-problem (pattern) | Base case | Recursive case |
|---------|--------------------------------|-----------|----------------|
| **Russian nesting dolls** | Opening a doll reveals a smaller doll | The smallest doll does not open | Open the doll and repeat with the one inside |
| **Folders on a computer** | A folder contains files and more folders, which contain files and folders... | A folder with no sub-folders | Size of folder = its files + size of each sub-folder |
| **Family tree** | Each person has parents, who have their own family trees | A person with no recorded parents | Ancestors = parents + ancestors of each parent |
| **Palindromes** `racecar` | Remove the first and last letter: `aceca` must also be a palindrome | 0 or 1 letters left | First = last letter, and the middle is a palindrome |
| **Towers of Hanoi** | Moving 3 discs means moving 2 discs, then 1, then 2 again | Move 1 disc directly | Move n-1 discs aside, move the biggest, move n-1 back on top |
| **Binary search** | Searching half of a sorted list is the same task on a smaller list | The list is empty, or the middle item is the target | Search the left or right half |
| **Two mirrors facing each other** | Each reflection contains a smaller reflection | The reflection becomes too small to see | A mirror shows a smaller copy of the whole scene |

---

## Part 2: Patterns I identified

1. **The problem contains a smaller copy of itself.** `5!` contains `4!`; a folder contains smaller folders; a Sierpinski triangle contains smaller Sierpinski triangles.
2. **The problem gets smaller every step.** The number goes down by one, the list loses an item, or the shape gets smaller. This guarantees it reaches the base case.
3. **There is always a point where it stops.** The smallest doll, `0! = 1`, or a branch too short to split. Without it, the recursion would go on forever.
4. **The answers are combined on the way back.** `5! = 5 x 4!` cannot be finished until `4!` is known, so each step waits for the smaller answer and then uses it.
5. **Some problems split into one sub-problem, others into several.** Factorial makes one smaller call; Fibonacci makes two; the Sierpinski triangle makes three. Problems that split into several are often called **tree recursion**.

---

## Part 3: How recursion works - tracing factorial(4)

Each call waits for the call below it. When the base case is reached, the
answers are passed back up and multiplied together.

```mermaid
flowchart TD
    A["factorial(4)"] -->|"4 x factorial(3)"| B["factorial(3)"]
    B -->|"3 x factorial(2)"| C["factorial(2)"]
    C -->|"2 x factorial(1)"| D["factorial(1)"]
    D -->|"1 x factorial(0)"| E["factorial(0) = 1 (base case)"]
    E -.->|"returns 1"| D2["factorial(1) = 1"]
    D2 -.->|"returns 1"| C2["factorial(2) = 2"]
    C2 -.->|"returns 2"| B2["factorial(3) = 6"]
    B2 -.->|"returns 6"| A2["factorial(4) = 24"]
```

```
factorial(4)
= 4 x factorial(3)
= 4 x (3 x factorial(2))
= 4 x (3 x (2 x factorial(1)))
= 4 x (3 x (2 x (1 x factorial(0))))
= 4 x 3 x 2 x 1 x 1
= 24
```

---

## Part 4: Principles of recursion

- **The call stack:** every time a function calls itself, Python stores that call on the *call stack* until it finishes. The calls are completed in reverse order (last in, first out).
- **A base case is essential:** without one, or with one that is never reached, the function keeps calling itself until Python stops it with a `RecursionError` (the default limit is about 1000 calls).
- **Recursion vs iteration:** anything done with recursion can also be done with a loop.
  - Recursion is often **shorter and clearer** for problems that are naturally recursive, such as folders, trees and fractals.
  - Loops usually use **less memory** and are faster, because they do not build up a call stack.
- **Repeated work:** simple recursive Fibonacci calculates the same values many times. `fib(5)` works out `fib(3)` twice and `fib(2)` three times. Saving answers that have already been found (**memoisation**) fixes this.

### When recursion is a good choice
- The data has a nested, tree-like shape (folders, family trees, menus inside menus).
- The problem can be naturally described in terms of smaller versions of itself (fractals, Towers of Hanoi).
- "Divide and conquer" problems that split the work in half (binary search, merge sort).

### When a loop is usually better
- Simple counting or going through a list once.
- Very deep problems that would go past the recursion limit.

---

## Part 5: Examples in code
`recursion_examples.py` in this folder has working Python versions of factorial,
Fibonacci (with and without memoisation), sum of digits, palindromes, Towers of
Hanoi and a text Sierpinski triangle.

## Sources
- Python documentation - Defining Functions: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
- Python documentation - sys.getrecursionlimit: https://docs.python.org/3/library/sys.html#sys.getrecursionlimit
- Python documentation - functools.lru_cache: https://docs.python.org/3/library/functools.html#functools.lru_cache
