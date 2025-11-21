import random
import sys
import time
from typing import List, Optional, Set
from ascii_art import STAGES

# List of secret words
WORDS = [
    "python", "git", "github", "snowman", "meltdown",
    "winter", "frosty", "snowflake", "blizzard"
]


def clear_screen() -> None:
    """Clear the terminal screen."""
    print('\033c', end='')


def get_random_word() -> str:
    """Selects a random word from the list."""
    return random.choice(WORDS)


def get_valid_letter(guessed_letters: Set[str]) -> str:
    """Get a valid letter guess from the user."""
    while True:
        guess = input(
            "\nGuess a letter (or 'quit' to exit): "
        ).lower().strip()

        if guess == 'quit':
            print("\nThanks for playing! Goodbye! 👋")
            sys.exit(0)

        if not guess:
            print("Please enter a letter.")
            continue

        if len(guess) != 1:
            print("Please enter exactly one letter.")
            continue

        if not guess.isalpha():
            print("Please enter a letter from A-Z.")
            continue

        if guess in guessed_letters:
            print(f"You've already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def display_game_state(
        mistakes: int,
        max_mistakes: int,
        secret_word: str,
        guessed_letters: Set[str],
        message: str = ''
) -> None:
    """Display the current game state with improved formatting."""
    clear_screen()

    # Display header
    print("❄️ " * 15)
    print(" " * 5 + "SNOWMAN MELTDOWN" + " " * 5)
    print("❄️" * 15 + "\n")

    # Display snowman and word progress
    snowman_lines = STAGES[mistakes].split('\n')

    # Build word display with color coding
    display_word = []
    for letter in secret_word:
        if letter in guessed_letters:
            # Green for correct guesses
            display_word.append(f"\033[1;32m{letter}\033[0m")
        else:
            display_word.append("_")

    # Display snowman and word side by side
    print(" " * 5 + "Snowman:" + " " * 15 + "Word:")
    print(" " * 5 + "-" * 8 + " " * 13 + "-" * 5)

    for i in range(max(6, len(secret_word) * 2)):  # Adjust height as needed
        snowman_line = snowman_lines[i] if i < len(snowman_lines) else ""
        word_line = f"  {' '.join(display_word)}" if i == 0 else ""
        print(f"{snowman_line:<25}{word_line}")

    # Display game info
    print(f"\n{'Mistakes:':<12} {mistakes}/{max_mistakes}")

    # Display guessed letters
    if guessed_letters:
        print("\nGuessed letters: ", end="")
        for letter in 'abcdefghijklmnopqrstuvwxyz':
            if letter in guessed_letters:
                color = "\033[1;32m" if letter in secret_word else "\033[1;31m"
                print(f"{color}{letter}\033[0m ", end="")
            else:
                print(f"{letter} ", end="")
        print("\n")

    # Display any messages
    if message:
        print(f"\n{message}")


def play_round() -> bool:
    """Play one round of the Snowman game."""
    secret_word = get_random_word()
    guessed_letters = set()
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    message = f"The secret word has {len(secret_word)} letters. " \
              f"You can make {max_mistakes} mistakes before the snowman melts!"

    while mistakes < max_mistakes:
        display_game_state(
            mistakes,
            max_mistakes,
            secret_word,
            guessed_letters,
            message
        )

        # Get and validate user input
        guess = get_valid_letter(guessed_letters)
        guessed_letters.add(guess)

        # Check if guess is correct
        if guess not in secret_word:
            mistakes += 1
            message = (
                f"\033[1;31mOops! '{guess}' is not in the word.\033[0m"
            )

            # Check if game over
            if mistakes >= max_mistakes:
                display_game_state(
                    mistakes,
                    max_mistakes,
                    secret_word,
                    guessed_letters,
                    f"\033[1;31mGame Over! The word was: {secret_word}\n"
                    "The snowman has melted! ☃️💧\033[0m"
                )
                return False
        else:
            message = f"\033[1;32mGood guess! '{guess}' is in the word!\033[0m"

            # Check if won
            if all(letter in guessed_letters for letter in secret_word):
                display_game_state(
                    mistakes,
                    max_mistakes,
                    secret_word,
                    guessed_letters,
                    """\033[1;32m\nCongratulations!
                    "You saved the snowman! 🎉\033[0m"""
                )
                return True

    return False


def ask_play_again() -> bool:
    """Ask the user if they want to play again."""
    while True:
        response = input(
            "\nWould you like to play again? (yes/no): "
        ).lower().strip()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        print("Please enter 'yes' or 'no'.")


def play_game() -> None:
    """Main game loop with replay functionality."""
    clear_screen()
    print("\n" + "❄️ " * 10)
    print(" " * 5 + "WELCOME TO SNOWMAN MELTDOWN!")
    print("❄️" * 10 + "\n")
    print("Guess the word before the snowman melts!")
    print("Type 'quit' at any time to exit the game.\n")

    input("Press Enter to start playing...")

    while True:
        play_round()
        if not ask_play_again():
            print("\nThanks for playing! Goodbye! 👋")
            break

        clear_screen()
