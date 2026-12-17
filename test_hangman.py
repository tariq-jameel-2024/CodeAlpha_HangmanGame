"""Unit tests for the console-based Hangman game."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import hangman


class TestWordSelection(unittest.TestCase):
    """Tests for word list constraints and random selection."""

    def test_predefined_words_count_and_format(self) -> None:
        self.assertEqual(len(hangman.WORDS), 5)
        for word in hangman.WORDS:
            self.assertTrue(word.isascii() and word.isalpha())
            self.assertEqual(word, word.lower())

    def test_max_wrong_guesses_is_six(self) -> None:
        self.assertEqual(hangman.MAX_WRONG_GUESSES, 6)

    def test_choose_word_returns_word_from_list(self) -> None:
        selected = hangman.choose_word()
        self.assertIn(selected, hangman.WORDS)

    def test_choose_word_raises_on_empty_list(self) -> None:
        with self.assertRaises(ValueError):
            hangman.choose_word([])


class TestDisplayAndWinDetection(unittest.TestCase):
    """Tests for word display formatting and win condition detection."""

    def test_format_display_word_no_guesses(self) -> None:
        self.assertEqual(hangman.format_display_word("python", []), "_ _ _ _ _ _")

    def test_format_display_word_partial_guesses(self) -> None:
        self.assertEqual(
            hangman.format_display_word("python", ["p", "t", "h", "n"]),
            "p _ t h _ n",
        )

    def test_format_display_word_repeated_letters(self) -> None:
        self.assertEqual(
            hangman.format_display_word("letter", ["e", "t"]),
            "_ e t t e _",
        )

    def test_format_display_word_all_guessed(self) -> None:
        self.assertEqual(
            hangman.format_display_word("coding", ["c", "o", "d", "i", "n", "g"]),
            "c o d i n g",
        )

    def test_is_word_guessed_false_when_incomplete(self) -> None:
        self.assertFalse(hangman.is_word_guessed("python", ["p", "y", "t"]))

    def test_is_word_guessed_true_when_complete_with_extra_guesses(self) -> None:
        self.assertTrue(
            hangman.is_word_guessed(
                "module", ["m", "o", "d", "u", "l", "e", "x", "z"]
            )
        )


class TestGuessLogicAndValidation(unittest.TestCase):
    """Tests for guess processing and console input validation."""

    def test_process_guess_correct_and_incorrect(self) -> None:
        guessed: list[str] = []
        self.assertTrue(hangman.process_guess("python", guessed, "p"))
        self.assertEqual(guessed, ["p"])
        self.assertFalse(hangman.process_guess("python", guessed, "z"))
        self.assertEqual(guessed, ["p", "z"])

    def test_process_guess_does_not_duplicate(self) -> None:
        guessed = ["p"]
        self.assertTrue(hangman.process_guess("python", guessed, "p"))
        self.assertEqual(guessed, ["p"])

    def test_get_valid_guess_rejects_invalid_and_normalizes(self) -> None:
        guessed = ["a"]
        inputs = ["", "   ", "1", "@", "ab", "a", "  B  "]
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(stdout):
            result = hangman.get_valid_guess(guessed)

        self.assertEqual(result, "b")
        output = stdout.getvalue()
        self.assertIn("empty", output.lower())
        self.assertIn("only one letter", output.lower())
        self.assertIn("invalid character", output.lower())
        self.assertIn("already guessed 'a'", output.lower())

    def test_ask_play_again_validation(self) -> None:
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=["maybe", " Y "]), redirect_stdout(
            stdout
        ):
            self.assertTrue(hangman.ask_play_again())

        with patch("builtins.input", side_effect=["no"]), redirect_stdout(stdout):
            self.assertFalse(hangman.ask_play_again())


class TestGameFlow(unittest.TestCase):
    """Integration tests for full rounds and graceful exit handling."""

    def test_play_game_win_ignores_invalid_and_duplicate_guesses(self) -> None:
        # Word is "code"; 5 wrong guesses plus invalid/repeated inputs should still win.
        inputs = [
            "",
            "12",
            "c",
            "c",  # duplicate, no penalty
            "x",
            "q",
            "w",
            "z",
            "k",  # 5 wrong guesses (< 6)
            "o",
            "d",
            "e",
        ]
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(stdout):
            won = hangman.play_game(secret_word="code")

        self.assertTrue(won)
        self.assertIn("Congratulations! You guessed the word: code", stdout.getvalue())

    def test_play_game_loss_after_six_wrong_guesses(self) -> None:
        inputs = ["a", "b", "e", "f", "g", "i"]
        stdout = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(stdout):
            won = hangman.play_game(secret_word="python")

        self.assertFalse(won)
        self.assertIn(
            "Game over! You ran out of guesses. The word was: python",
            stdout.getvalue(),
        )

    def test_main_handles_keyboard_interrupt_gracefully(self) -> None:
        stdout = io.StringIO()
        with patch("hangman.play_game", side_effect=KeyboardInterrupt), redirect_stdout(
            stdout
        ):
            hangman.main()

        self.assertIn("Game exited. Thanks for playing Hangman!", stdout.getvalue())

    def test_main_handles_eof_error_gracefully(self) -> None:
        stdout = io.StringIO()
        with patch("hangman.play_game", side_effect=EOFError), redirect_stdout(stdout):
            hangman.main()

        self.assertIn("Game exited. Thanks for playing Hangman!", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
