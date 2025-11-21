import random

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]
# Snowman ASCII Art stages
STAGES = [
    # Stage 0: Full snowman
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
    ( : ) 
    """,
    # Stage 1: Bottom part starts melting
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
    """,
    # Stage 2: Only the head remains
    """
     ___  
    /___\\ 
    (o o) 
    """,
    # Stage 3: Snowman completely melted
    """
     ___  
    /___\\ 
    """
]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    """Display the current game state including the snowman and word progress.
    
    Args:
        mistakes (int): Number of incorrect guesses made
        secret_word (str): The word to be guessed
        guessed_letters (list): List of letters that have been guessed
    """
    # Display the snowman stage for the current number of mistakes
    print(STAGES[mistakes])
    
    # Build a display version of the secret word with underscores for unguessed letters
    display_word = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
    
    # Display the word with spaces between letters for better readability
    print(f"Word: {display_word}")
    
    # Show which letters have been guessed (for player reference)
    if guessed_letters:
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
    
    print()  # Add an extra newline for better spacing


def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("Welcome to Snowman Meltdown!")
    print(f"The secret word has {len(secret_word)} letters. You can make {max_mistakes} mistakes before the snowman melts!\n")

    while mistakes < max_mistakes and any(letter not in guessed_letters for letter in secret_word):
        # Display current game state
        display_game_state(mistakes, secret_word, guessed_letters)
        
        # Get and validate user input
        while True:
            guess = input("Guess a letter: ").lower()
            if len(guess) == 1 and guess.isalpha():
                if guess in guessed_letters:
                    print("You've already guessed that letter!")
                else:
                    break
            else:
                print("Please enter a single letter.")
        
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess not in secret_word:
            mistakes += 1
            print(f"Oops! '{guess}' is not in the word. Mistakes: {mistakes}/{max_mistakes}")
        else:
            print(f"Good guess! '{guess}' is in the word!")
    
    # Game over message
    display_game_state(mistakes, secret_word, guessed_letters)
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You saved the snowman! 🎉")
    else:
        print(f"\nGame Over! The word was: {secret_word}")
        print("The snowman has melted! ☃️💧")


if __name__ == "__main__":
    play_game()
