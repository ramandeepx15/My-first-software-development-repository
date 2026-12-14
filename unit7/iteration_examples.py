# Unit 7 - Prepare Task 1: The pseudocode from iteration_scenarios.md in Python

print("=== 1. Climbing the stairs (for loop) ===")
steps = 12
for step in range(1, steps + 1):
    print(f"Step {step}", end="  ")
print("\nReached the top")

print("\n=== 2. Shopping list (for each) ===")
shopping_list = ["milk", "bread", "eggs", "rice"]
for item in shopping_list:
    print(f"Put {item} in the basket")
print("Going to the checkout")

print("\n=== 3. Washing the dishes (while loop) ===")
sink = ["plate", "cup", "bowl", "fork"]
while sink:
    dish = sink.pop()
    print(f"Washed the {dish}, {len(sink)} left")
print("All dishes clean")

print("\n=== 4. Press-ups (nested loops) ===")
for set_number in range(1, 4):
    reps = ""
    for rep in range(1, 11):
        reps += f"{rep} "
    print(f"Set {set_number}: {reps}- rest")

print("\n=== 5. Entering a PIN (while with a limit) ===")
stored_pin = "1234"
attempts = 0
correct = False
while not correct and attempts < 3:
    pin = input("Enter your PIN (hint: 1234): ")
    attempts += 1
    if pin == stored_pin:
        correct = True
    else:
        print(f"Wrong PIN. {3 - attempts} attempt(s) left.")
print("Access granted" if correct else "Card blocked")

print("\n=== 6. Snoozing an alarm (repeat until) ===")
snoozes = 0
while True:
    print("Alarm ringing!")
    choice = input("Type 'snooze' or 'get up': ").strip().lower()
    if choice == "snooze":
        snoozes += 1
        print("Sleeping 10 more minutes...")
    if choice == "get up":
        break
print(f"Good morning! You snoozed {snoozes} time(s).")

input("\nPress Enter to exit...")
