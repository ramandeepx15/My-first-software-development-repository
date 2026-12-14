"""
Unit 5 - Consolidate Task 1: Utility Toolkit

A small menu-driven program with three everyday tools:
    1. Password generator  - creates strong random passwords
    2. Text analyser       - counts words, characters and the most common words
    3. Dice roll simulator - rolls dice many times and shows the statistics

Every result is also saved to a history file (toolkit_history.json) so the
user can look back at earlier results, even after closing the program.

The code is written as a shared codebase: each tool is its own function and
all tools are listed in one place (the TOOLS dictionary near the bottom).
To add a new tool, a teammate only needs to:
    1. Write a function that takes no arguments and returns a short summary string
    2. Add one line for it to the TOOLS dictionary
The menu, the history and the error handling will then work for it automatically.

Standard libraries used, and why:
    secrets     - cryptographically secure random choices, safer than random for passwords
    string      - ready-made sets of letters, digits and symbols
    random      - fast random numbers for the dice simulation, where security is not needed
    collections - Counter counts items much faster than a hand-written loop
    statistics  - mean, median and mode without writing the maths ourselves
    re          - regular expressions to split text into words reliably
    json        - saves and loads the history in a readable file format
    datetime    - adds a date and time to each history entry
    time        - measures how long the dice simulation takes
    pathlib     - builds the history file path so it works on Windows, Mac and Linux
"""

import json
import random
import re
import secrets
import statistics
import string
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Settings
# Constants are written in CAPITALS so teammates know not to change them
# while the program runs. Change them here to adjust the whole program.
# ---------------------------------------------------------------------------

# The history file is stored next to this script, wherever the program is run from
HISTORY_FILE = Path(__file__).parent / "toolkit_history.json"

# Only the most recent entries are kept so the file never grows too large
MAX_HISTORY_ENTRIES = 50

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 64


# ---------------------------------------------------------------------------
# Helper functions
# Small reusable pieces that every tool can use, so input checking is
# written once instead of being copied into each tool.
# ---------------------------------------------------------------------------

def get_int_in_range(prompt, low, high):
    """
    Ask the user for a whole number between low and high (inclusive).

    Keeps asking until the input is valid, so the calling code can always
    trust the number it gets back.
    """
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            # int() raises ValueError for input like "abc" or "4.5"
            print("Invalid input. Please enter a whole number.")
            continue

        if low <= value <= high:
            return value
        print(f"Please enter a number between {low} and {high}.")


def ask_yes_no(prompt):
    """Return True if the user answers yes (y), otherwise False."""
    return input(prompt).strip().lower() == "y"


# ---------------------------------------------------------------------------
# History (data persistence)
# ---------------------------------------------------------------------------

def load_history():
    """
    Load the saved history from the JSON file and return it as a list.

    An empty list is returned if the file does not exist yet (first run)
    or if it is damaged, so the program never crashes because of the file.
    """
    if not HISTORY_FILE.exists():
        return []
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        print("Warning: the history file could not be read, starting a new one.")
        return []


def save_to_history(tool_name, summary):
    """Add one result to the history file, keeping only the newest entries."""
    history = load_history()
    history.append({
        # strftime turns the date into text such as "2026-12-14 10:30"
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "tool": tool_name,
        "result": summary,
    })

    # A negative slice keeps the last MAX_HISTORY_ENTRIES items
    history = history[-MAX_HISTORY_ENTRIES:]

    # indent=2 makes the file easy for people to read, not just the program
    HISTORY_FILE.write_text(json.dumps(history, indent=2), encoding="utf-8")


def show_history():
    """Print every saved history entry, oldest first."""
    history = load_history()
    if not history:
        print("No history yet.")
        return

    print("\n--- History ---")
    for entry in history:
        print(f"[{entry['time']}] {entry['tool']}: {entry['result']}")


# ---------------------------------------------------------------------------
# Tool 1: Password generator
# ---------------------------------------------------------------------------

def password_generator():
    """
    Generate a random password with the length and character types chosen
    by the user, and return a short summary for the history.
    """
    length = get_int_in_range(
        f"Password length ({MIN_PASSWORD_LENGTH}-{MAX_PASSWORD_LENGTH}): ",
        MIN_PASSWORD_LENGTH,
        MAX_PASSWORD_LENGTH,
    )
    use_digits = ask_yes_no("Include numbers? (y/n): ")
    use_symbols = ask_yes_no("Include symbols? (y/n): ")

    # Build a list of character groups. Letters are always included.
    groups = [string.ascii_lowercase, string.ascii_uppercase]
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append(string.punctuation)

    # Take one character from each chosen group first. This guarantees the
    # password really contains every type the user asked for, which purely
    # random picking cannot promise.
    password_chars = [secrets.choice(group) for group in groups]

    # Fill the rest of the length from all the allowed characters together
    all_chars = "".join(groups)
    password_chars += [secrets.choice(all_chars) for _ in range(length - len(groups))]

    # Shuffle so the guaranteed characters are not always at the start.
    # SystemRandom uses the same secure source as the secrets module.
    random.SystemRandom().shuffle(password_chars)
    password = "".join(password_chars)

    print(f"\nYour password: {password}")

    # The password itself is NOT saved to history, because storing passwords
    # in a plain text file would be a security risk.
    return f"Generated a {length}-character password"


# ---------------------------------------------------------------------------
# Tool 2: Text analyser
# ---------------------------------------------------------------------------

def text_analyser():
    """
    Analyse a piece of text typed by the user and print its statistics.
    Returns a short summary for the history.
    """
    text = input("Enter or paste some text:\n")
    if not text.strip():
        print("No text entered.")
        return "No text analysed"

    # \b[a-z']+\b finds whole words made of letters (and apostrophes, so
    # "don't" counts as one word). Lowercasing first means "The" and "the"
    # are counted as the same word.
    words = re.findall(r"\b[a-z']+\b", text.lower())

    # Sentences are split on . ! or ? and empty pieces are ignored
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

    print("\n--- Text statistics ---")
    print(f"Characters (with spaces):    {len(text)}")
    print(f"Characters (without spaces): {len(text.replace(' ', ''))}")
    print(f"Words:                       {len(words)}")
    print(f"Sentences:                   {len(sentences)}")

    if words:
        # statistics.mean works out the average word length in one call
        average = statistics.mean(len(word) for word in words)
        print(f"Average word length:         {average:.1f} letters")
        print(f"Longest word:                {max(words, key=len)}")

        # Counter counts every word in a single pass, and most_common()
        # returns them already sorted from most to least frequent
        print("\nMost common words:")
        for word, count in Counter(words).most_common(5):
            print(f"  {word:<15} {count}")

    return f"Analysed text with {len(words)} words"


# ---------------------------------------------------------------------------
# Tool 3: Dice roll simulator
# ---------------------------------------------------------------------------

def dice_simulator():
    """
    Roll one or more dice many times and show how often each total appears,
    then return a short summary for the history.
    """
    dice = get_int_in_range("How many dice (1-5)? ", 1, 5)
    sides = get_int_in_range("Sides on each die (4-20)? ", 4, 20)
    rolls = get_int_in_range("How many rolls (1-100000)? ", 1, 100_000)

    # perf_counter is the most precise clock in the time module
    start = time.perf_counter()

    # Each roll is the sum of `dice` random numbers between 1 and `sides`.
    # A list comprehension is faster than appending inside a normal for loop.
    totals = [
        sum(random.randint(1, sides) for _ in range(dice))
        for _ in range(rolls)
    ]

    elapsed = time.perf_counter() - start

    # Counter turns the list of totals into {total: how many times it appeared}
    counts = Counter(totals)

    print(f"\n--- Results for {rolls} rolls of {dice}d{sides} ---")
    print(f"Average: {statistics.mean(totals):.2f}")
    print(f"Median:  {statistics.median(totals)}")
    print(f"Mode:    {statistics.mode(totals)}  (the most common total)")

    # Draw a simple text bar chart. Bars are scaled so the most common total
    # is 40 characters wide, whatever the number of rolls.
    print("\nTotal  Count   Chart")
    highest_count = max(counts.values())
    for total in sorted(counts):
        bar = "#" * round(counts[total] / highest_count * 40)
        print(f"{total:>5}  {counts[total]:>6}  {bar}")

    print(f"\nSimulation took {elapsed:.3f} seconds.")
    return f"Rolled {dice}d{sides} {rolls} times, average {statistics.mean(totals):.2f}"


# ---------------------------------------------------------------------------
# Menu
# To add a new tool, write its function above and add one line here.
# The key is what the user types; the value is (menu label, function).
# ---------------------------------------------------------------------------

TOOLS = {
    "1": ("Password generator", password_generator),
    "2": ("Text analyser", text_analyser),
    "3": ("Dice roll simulator", dice_simulator),
}


def main():
    """Show the menu, run the chosen tool and repeat until the user exits."""
    print("=== Utility Toolkit ===")

    # The two extra options are numbered after the tools, so adding a tool
    # to TOOLS moves them along automatically
    history_option = str(len(TOOLS) + 1)
    exit_option = str(len(TOOLS) + 2)

    while True:
        print("\nMenu:")
        for key, (label, _) in TOOLS.items():
            print(f"{key}. {label}")
        print(f"{history_option}. View history")
        print(f"{exit_option}. Exit")

        choice = input("Choose an option: ").strip()

        if choice in TOOLS:
            label, tool = TOOLS[choice]
            summary = tool()
            save_to_history(label, summary)
        elif choice == history_option:
            show_history()
        elif choice == exit_option:
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


# This check means main() only runs when the file is started directly.
# If a teammate imports this file to reuse a tool, the menu will not start.
if __name__ == "__main__":
    main()
