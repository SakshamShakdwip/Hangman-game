# 🎯 Hangman (Python)

A simple, text-based Hangman game for the terminal. Guess the hidden word one letter at a time before you run out of attempts.

No external libraries, no files, no APIs. Just plain Python.

## Features

- Random word chosen from a built-in list of 5 words
- 6 incorrect guesses allowed
- Live display of the word with blanks, e.g. `p _ t h _ n`
- Shows the letters you've already guessed
- Input validation (single letters only, no repeated guesses)
- Play again option after each round

## Requirements

- Python 3.6 or newer

## Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/sakshamshakdwip/hangman-game.git
cd hangman-game

# 2. Run the game
python hangman.py
```

On some systems you may need to use `python3 hangman.py` instead.

## How to Play

1. The game picks a secret word and shows one `_` for each letter.
2. Type a single letter and press **Enter**.
3. If the letter is in the word, it is revealed. If not, you lose one attempt.
4. Reveal the whole word before using all 6 wrong guesses to win.
5. After the round, type `y` to play again or anything else to quit.

## Example Gameplay

```text
=== HANGMAN ===
Guess the 6-letter word. You can miss 6 times.

_ _ _ _ _ _
Wrong guesses left: 6
Guessed so far: none
Guess a letter: p
Good job! 'p' is in the word.

p _ _ _ _ _
Wrong guesses left: 6
Guessed so far: p
Guess a letter: z
Sorry, 'z' is not in the word.

p _ _ _ _ _
Wrong guesses left: 5
Guessed so far: p, z
Guess a letter: ...

You win! The word was 'python'.
```

## Python Concepts Used

| Concept | Where it's used |
| --- | --- |
| `random` | Picking a random word with `random.choice` |
| `while` loop | Main game loop and the play-again loop |
| `if` / `else` | Checking guesses, validating input, win/lose conditions |
| Strings | `.strip()`, `.lower()`, `.isalpha()`, `.join()`, f-strings |
| Lists | The word bank and the list of guessed letters |

## Project Structure

```text
hangman-game/
├── hangman.py   # The game
├── README.md    # Project documentation
├── LICENSE      # MIT License
└── .gitignore   # Files Git should ignore
```

## Customizing

- **Change the words:** edit the `WORDS` list at the top of `hangman.py`.
- **Change the difficulty:** edit `MAX_WRONG` to allow more or fewer wrong guesses.

## Ideas for Improvement

- Add ASCII-art hangman stages
- Add difficulty levels or word categories
- Load words from a file
- Track win/loss score across rounds

## License

This project is licensed under the [MIT License](LICENSE).
