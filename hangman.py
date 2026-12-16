"""Simple text-based Hangman game.

Concepts used: random, while loop, if-else, strings, lists.
Run with:  python hangman.py
"""

import random

WORDS = ["python", "hangman", "program", "keyboard", "computer"]
MAX_WRONG = 6


def show_word(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t h _ n'."""
    display = []
    for letter in word:
        if letter in guessed:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def play_round():
    word = random.choice(WORDS)
    guessed = []          # every letter the player has tried
    wrong = 0             # number of incorrect guesses

    print("\n=== HANGMAN ===")
    print(f"Guess the {len(word)}-letter word. You can miss {MAX_WRONG} times.\n")

    while wrong < MAX_WRONG:
        print(show_word(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        print(f"Guessed so far: {', '.join(sorted(guessed)) if guessed else 'none'}")

        guess = input("Guess a letter: ").strip().lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print(f"You already guessed '{guess}'.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

        # Win check: no hidden letters left
        if "_" not in show_word(word, guessed):
            print(f"You win! The word was '{word}'.")
            return

    print(f"Game over! The word was '{word}'.")


def main():
    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
