"""Console-based Hangman game for CodeAlpha Internship (Task 1)."""

import random

WORDS: list[str] = ["python", "coding", "module", "syntax", "laptop"]
MAX_WRONG_GUESSES: int = 6


def choose_word(words: list[str] = WORDS) -> str:
    """Return a randomly selected word from the predefined word list."""
    if not words:
        raise ValueError("Word list cannot be empty.")
    return random.choice(words)


def format_display_word(secret_word: str, guessed_letters: list[str]) -> str:
    """Format the secret word with underscores for unguessed letters."""
    display_chars: list[str] = []
    for letter in secret_word:
        if letter in guessed_letters:
            display_chars.append(letter)
        else:
            display_chars.append("_")
    return " ".join(display_chars)


def is_word_guessed(secret_word: str, guessed_letters: list[str]) -> bool:
    """Return True if every letter in secret_word has been guessed."""
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True


def get_valid_guess(guessed_letters: list[str]) -> str:
    """Prompt until the user enters a valid, unguessed ASCII letter."""
    while True:
        raw_input = input("Guess a letter: ")
        guess = raw_input.strip().lower()

        if not guess:
            print("Input cannot be empty. Please enter a single letter (a-z).")
        elif len(guess) != 1:
            print("Please enter only one letter at a time.")
        elif not (guess.isascii() and guess.isalpha()):
            print("Invalid character. Enter a letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
        else:
            return guess


def process_guess(
    secret_word: str,
    guessed_letters: list[str],
    guess: str,
) -> bool:
    """Record a guess and return True if it appears in secret_word."""
    if guess not in guessed_letters:
        guessed_letters.append(guess)
    return guess in secret_word


def ask_play_again() -> bool:
    """Ask the player whether they want to play another round."""
    while True:
        choice = input("Do you want to play again? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Invalid choice. Please enter 'y' or 'n'.")


def play_game(secret_word: str | None = None) -> bool:
    """Run a single round of Hangman and return True if the player wins."""
    target_word = secret_word if secret_word is not None else choose_word()
    guessed_letters: list[str] = []
    wrong_guesses = 0

    print("\n--- New Game ---")
    print(f"I have chosen a {len(target_word)}-letter word.")
    print(f"You have {MAX_WRONG_GUESSES} wrong guesses allowed.")

    while wrong_guesses < MAX_WRONG_GUESSES and not is_word_guessed(
        target_word, guessed_letters
    ):
        remaining = MAX_WRONG_GUESSES - wrong_guesses
        guessed_display = (
            ", ".join(sorted(guessed_letters)) if guessed_letters else "None"
        )

        print(f"\nWord: {format_display_word(target_word, guessed_letters)}")
        print(f"Remaining wrong guesses: {remaining}")
        print(f"Guessed letters: {guessed_display}")

        guess = get_valid_guess(guessed_letters)
        if process_guess(target_word, guessed_letters, guess):
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.")

    if is_word_guessed(target_word, guessed_letters):
        print(f"\nCongratulations! You guessed the word: {target_word}")
        return True

    print(f"\nGame over! You ran out of guesses. The word was: {target_word}")
    return False


def main() -> None:
    """Run the Hangman game loop with graceful exit handling."""
    print("================================")
    print("      Welcome to Hangman!       ")
    print("================================")

    try:
        while True:
            play_game()
            if not ask_play_again():
                print("Thanks for playing Hangman! Goodbye.")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame exited. Thanks for playing Hangman!")


if __name__ == "__main__":
    main()
