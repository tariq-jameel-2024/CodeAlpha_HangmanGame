# CodeAlpha_HangmanGame

A clean, console-based Hangman game built in Python for **CodeAlpha Python Programming Internship — Task 1: Hangman Game**.

## Overview

This project implements a classic text-based Hangman game using only the Python Standard Library. The program randomly selects one word from a predefined list of 5 words and challenges the player to guess it one letter at a time before reaching 6 incorrect guesses.

## Features

- **Predefined Word Pool:** Selects randomly from 5 hardcoded words (`python`, `coding`, `module`, `syntax`, `laptop`) using Python's `random` module.
- **6 Wrong Guesses Limit:** Tracks remaining wrong guesses and reveals the secret word if the player runs out of attempts.
- **Live Turn Feedback:** Displays current word progress (`_ _ _ _ _ _`), remaining wrong guesses, and sorted previously guessed letters on every turn.
- **Input Validation:** Normalizes input with `.strip().lower()` and rejects empty inputs, numbers, symbols, multi-character strings, and repeated guesses without penalizing the player.
- **Replayability:** Prompts the user to play again (`y/n`) after each round.
- **Graceful Exit:** Handles `KeyboardInterrupt` (`Ctrl+C`) and `EOFError` (`Ctrl+D` / `Ctrl+Z`) cleanly.
- **Zero External Dependencies:** Uses only Python 3 standard library modules (`random`, `typing`, `unittest`).

## Project Structure

```text
CodeAlpha_HangmanGame/
├── hangman.py        # Main game logic and CLI entry point
├── test_hangman.py   # Unit tests using Python's built-in unittest module
└── README.md         # Project documentation
```

## How to Run the Game

Ensure you have **Python 3** installed, then run:

```bash
python hangman.py
```

On Linux/macOS systems where `python3` is used:

```bash
python3 hangman.py
```

## How to Run Unit Tests

Run the `unittest` suite from the project root:

```bash
python -m unittest test_hangman.py
```

Or with `python3` and verbose output:

```bash
python3 -m unittest -v test_hangman.py
```

## Sample Terminal Output

```text
================================
      Welcome to Hangman!       
================================

--- New Game ---
I have chosen a 6-letter word.
You have 6 wrong guesses allowed.

Word: _ _ _ _ _ _
Remaining wrong guesses: 6
Guessed letters: None
Guess a letter: p
Good guess! 'p' is in the word.

Word: p _ _ _ _ _
Remaining wrong guesses: 6
Guessed letters: p
Guess a letter: a
Wrong guess! 'a' is not in the word.

Word: p _ _ _ _ _
Remaining wrong guesses: 5
Guessed letters: a, p
Guess a letter: 12
Please enter only one letter at a time.
Guess a letter: p
You already guessed 'p'. Please choose another letter.
Guess a letter: y
Good guess! 'y' is in the word.
...
Congratulations! You guessed the word: python
Do you want to play again? (y/n): n
Thanks for playing Hangman! Goodbye.
```

## Python Concepts Demonstrated

- `random.choice()` for random word selection
- `while` loops for game rounds, input validation, and replay prompts
- `if-elif-else` conditional branching for validation and win/loss checks
- Strings (`str`) and string formatting
- Lists (`list`) for storing predefined words, guessed letters, and display characters
- Modular, testable functions with `unittest` coverage
