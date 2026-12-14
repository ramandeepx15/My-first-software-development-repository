# Unit 7 Prepare - Task 1: Iteration in Everyday Life

**Iteration** means repeating a set of steps. In programming this is done with **loops**.
There are two main kinds:

- **Count-controlled:** the action repeats a set number of times, known before it starts (a `for` loop in Python).
- **Condition-controlled:** the action repeats while (or until) something is true, so the number of repeats is not known in advance (a `while` loop in Python).

---

## Part 1: Everyday situations that involve repetition

| # | Situation | What is repeated | Type of repetition |
|---|-----------|------------------|--------------------|
| 1 | Climbing the stairs | Take one step | Count-controlled (number of steps) |
| 2 | Running laps of a track | Run one lap | Count-controlled (e.g. 4 laps) |
| 3 | Going through a shopping list | Find and pick up the next item | Count-controlled (once for each item) |
| 4 | Marking homework | Mark one student's work | Count-controlled (once for each student) |
| 5 | Washing the dishes | Wash one dish | Condition-controlled (while the sink is not empty) |
| 6 | Boiling a kettle | Keep heating the water | Condition-controlled (until it reaches 100 °C) |
| 7 | Entering a PIN at a cash machine | Ask for the PIN | Condition-controlled (until correct, max 3 tries) |
| 8 | Snoozing an alarm | Sleep 10 more minutes | Condition-controlled (until I get up) |
| 9 | Brushing teeth | Brush each part of the mouth | Count-controlled (e.g. 4 sections) |
| 10 | Waiting at traffic lights | Check the light | Condition-controlled (while the light is red) |
| 11 | Stirring a sauce | Stir once | Condition-controlled (until it thickens) |
| 12 | Doing press-ups | One press-up | Count-controlled (e.g. 3 sets of 10, a loop inside a loop) |

---

## Part 2: Pseudocode

### 1. Climbing the stairs (count-controlled)
```
SET steps TO 12
FOR step FROM 1 TO steps
    take one step up
END FOR
OUTPUT "Reached the top"
```

### 2. Going through a shopping list (for each item)
```
SET shoppingList TO ["milk", "bread", "eggs", "rice"]
FOR EACH item IN shoppingList
    find item in the shop
    put item in the basket
END FOR
go to the checkout
```

### 3. Washing the dishes (condition-controlled)
```
WHILE sink is not empty
    pick up a dish
    wash the dish
    put the dish on the rack
END WHILE
OUTPUT "All dishes clean"
```

### 4. Entering a PIN (condition with a limit)
```
SET attempts TO 0
SET correct TO False
WHILE correct = False AND attempts < 3
    INPUT pin
    SET attempts TO attempts + 1
    IF pin = storedPin THEN
        SET correct TO True
    ELSE
        OUTPUT "Wrong PIN"
    END IF
END WHILE

IF correct = True THEN
    OUTPUT "Access granted"
ELSE
    OUTPUT "Card blocked"
END IF
```

### 5. Snoozing an alarm (repeat until)
The steps run at least once before the condition is checked.
```
REPEAT
    alarm rings
    INPUT choice
    IF choice = "snooze" THEN
        sleep for 10 minutes
    END IF
UNTIL choice = "get up"
OUTPUT "Good morning"
```

### 6. Doing press-ups (a loop inside a loop)
```
FOR set FROM 1 TO 3
    FOR rep FROM 1 TO 10
        do one press-up
    END FOR
    rest for 1 minute
END FOR
```

---

## Part 3: Flowcharts

In each flowchart the arrow going back up is the loop: it sends the flow back to
the decision so the steps repeat.

### Climbing the stairs (count-controlled)
```mermaid
flowchart TD
    A([Start]) --> B[step = 1]
    B --> C{"step <= 12?"}
    C -- Yes --> D[Take one step up]
    D --> E[step = step + 1]
    E --> C
    C -- No --> F[/Output: Reached the top/]
    F --> G([End])
```

### Washing the dishes (condition-controlled)
```mermaid
flowchart TD
    A([Start]) --> B{Is the sink empty?}
    B -- No --> C[Pick up a dish]
    C --> D[Wash the dish]
    D --> E[Put it on the rack]
    E --> B
    B -- Yes --> F[/Output: All dishes clean/]
    F --> G([End])
```

### Entering a PIN (condition with a limit)
```mermaid
flowchart TD
    A([Start]) --> B[attempts = 0]
    B --> C[/Input PIN/]
    C --> D[attempts = attempts + 1]
    D --> E{PIN correct?}
    E -- Yes --> F[/Output: Access granted/]
    E -- No --> G{"attempts < 3?"}
    G -- Yes --> H[/Output: Wrong PIN/]
    H --> C
    G -- No --> I[/Output: Card blocked/]
    F --> J([End])
    I --> J
```

---

## Part 4: What I learned

- Every loop needs a **condition** that decides whether to repeat again.
- With a count-controlled loop, I know the number of repeats before starting, such as 12 stairs or 4 items.
- With a condition-controlled loop, I do not know how many times it will repeat. It depends on something changing, such as the sink becoming empty.
- Something inside a condition-controlled loop **must change**, or the condition will never become false and the loop runs forever (an **infinite loop**). In the PIN example, `attempts` goes up each time, so the loop always ends.
- A **REPEAT UNTIL** loop always runs at least once, but a **WHILE** loop may not run at all if the condition is false at the start.
- Loops can be placed inside other loops (**nested loops**), like sets and reps of press-ups.

### Pseudocode to Python

| Pseudocode | Python |
|------------|--------|
| `FOR step FROM 1 TO 12` | `for step in range(1, 13):` |
| `FOR EACH item IN list` | `for item in shopping_list:` |
| `WHILE condition` | `while condition:` |
| `REPEAT ... UNTIL condition` | `while True:` with `if condition: break` at the end |

`iteration_examples.py` in this folder turns the pseudocode above into Python.
