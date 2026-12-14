# Unit 7 - Consolidate Task 1: Guess the Number (two modes)

import random

LOW = 1
HIGH = 100
MAX_ATTEMPTS = 7


def get_guess(prompt, previous_guesses):
    """Keep asking until the guess is a new whole number between LOW and HIGH."""
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("Please enter a whole number.")
            continue
        guess = int(text)
        if guess < LOW or guess > HIGH:
            print(f"Your guess must be between {LOW} and {HIGH}.")
            continue
        if guess in previous_guesses:
            print("You already guessed that number. Try another one.")
            continue
        return guess


def heat_hint(guess, secret):
    """Return a hint about how close the guess is."""
    distance = abs(guess - secret)
    if distance <= 3:
        return "Very hot!"
    elif distance <= 10:
        return "Warm"
    elif distance <= 25:
        return "Cold"
    return "Freezing!"


def player_guesses():
    """Mode 1: the player guesses the computer's number. Return attempts used, or None if lost."""
    secret = random.randint(LOW, HIGH)
    guesses = []
    print(f"\nI'm thinking of a number between {LOW} and {HIGH}. You have {MAX_ATTEMPTS} attempts.")

    attempts = 0
    while attempts < MAX_ATTEMPTS:
        attempts += 1
        guess = get_guess(f"Attempt {attempts}/{MAX_ATTEMPTS}: ", guesses)
        guesses.append(guess)

        if guess == secret:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            return attempts

        direction = "Higher" if guess < secret else "Lower"
        print(f"{direction} - {heat_hint(guess, secret)}")

    print(f"Out of attempts! The number was {secret}.")
    print("Your guesses: " + ", ".join(str(g) for g in guesses))
    return None


def computer_guesses():
    """Mode 2: the computer guesses the player's number using higher/lower answers."""
    print(f"\nThink of a number between {LOW} and {HIGH}. I'll guess it!")
    input("Press Enter when you are ready...")

    low, high = LOW, HIGH
    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = (low + high) // 2
        while True:
            answer = input(f"Attempt {attempt}: Is it {guess}? (h = higher, l = lower, c = correct): ").strip().lower()
            if answer in ("h", "l", "c"):
                break
            print("Please type h, l or c.")

        if answer == "c":
            print(f"I got it in {attempt} attempt(s)!")
            return
        if answer == "h":
            low = guess + 1
        else:
            high = guess - 1

        if low > high:
            print("Those answers don't add up - did you change your number?")
            return
    else:
        print("I ran out of attempts. You win this time!")


def main():
    best_score = None
    games_played = 0
    games_won = 0

    print("=== Guess the Number ===")
    while True:
        print("\n1. I guess the computer's number")
        print("2. The computer guesses my number")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            games_played += 1
            result = player_guesses()
            if result is not None:
                games_won += 1
                if best_score is None or result < best_score:
                    best_score = result
                    print("New best score!")
            print(f"Won {games_won} of {games_played} game(s). Best score: {best_score or '-'}")
        elif choice == "2":
            computer_guesses()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
