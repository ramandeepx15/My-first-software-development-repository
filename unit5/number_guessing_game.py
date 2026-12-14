"""
Unit 5 - Prepare Task 1: Number guessing game

The computer picks a secret number and the player tries to guess it.
After each guess the program says whether the secret number is higher or lower.

Built-in libraries used:
- random: picks the secret number and a random message when the player wins
- math:   works out a fair number of attempts for the chosen range
"""

import math
import random

# Difficulty levels: each one maps to the highest number the secret can be
DIFFICULTIES = {
    "1": ("Easy", 10),
    "2": ("Medium", 50),
    "3": ("Hard", 100),
}

WIN_MESSAGES = ["Well done!", "Great guessing!", "You got it!", "Excellent!"]


def get_whole_number(prompt):
    """Keep asking until the user types a valid whole number, then return it."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def calculate_max_attempts(highest):
    """
    Return the number of guesses allowed for a range of 1 to highest.

    With the "higher/lower" hints, the best strategy is to always guess the
    middle of the numbers left, which halves the range every time. The number
    of halvings needed to reach one number is log2(highest), rounded up.
    For 1-100 that is ceil(6.64) = 7 guesses. One extra guess is added to
    give the player a little room for mistakes.
    """
    return math.ceil(math.log2(highest)) + 1


def choose_difficulty():
    """Show the difficulty menu and return the name and upper limit chosen."""
    print("\nChoose a difficulty:")
    for key, (name, highest) in DIFFICULTIES.items():
        print(f"{key}. {name} (1-{highest})")

    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Invalid choice.")


def play_round():
    """Play one full game and return True if the player won."""
    name, highest = choose_difficulty()
    secret = random.randint(1, highest)  # randint includes both ends of the range
    max_attempts = calculate_max_attempts(highest)

    print(f"\n{name} mode: I'm thinking of a number between 1 and {highest}.")
    print(f"You have {max_attempts} attempts.")

    for attempt in range(1, max_attempts + 1):
        guess = get_whole_number(f"Attempt {attempt}/{max_attempts} - your guess: ")

        # Guesses outside the range still use up an attempt, so warn the player
        if guess < 1 or guess > highest:
            print(f"Your guess must be between 1 and {highest}.")
        elif guess < secret:
            print("Higher!")
        elif guess > secret:
            print("Lower!")
        else:
            print(f"{random.choice(WIN_MESSAGES)} The number was {secret}.")
            print(f"You needed {attempt} attempt(s).")
            return True

    # The loop only finishes without returning if every attempt was used
    print(f"Out of attempts! The number was {secret}.")
    return False


def main():
    """Run games until the player chooses to stop, keeping score."""
    print("=== Number Guessing Game ===")
    wins = 0
    games = 0

    while True:
        games += 1
        if play_round():
            wins += 1

        print(f"Score: {wins} win(s) out of {games} game(s).")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


# Only start the game when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()
