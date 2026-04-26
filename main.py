import random
import os
import sys

WORDS = [
    "python",
    "hangman",
    "developer",
    "console",
    "project",
    "function",
    "integer",
    "variable"
]

HIDDEN_SYMBOL = "_"
MAX_ATTEMPTS = 6

stages = [
    """
       -----
       |   |
           |
           |
           |
           |
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    """
]

def choose_word_random():
    return random.choice(WORDS)

def is_word_guessed(secret_word, guessed_letters):
    return all(letter in guessed_letters for letter in secret_word)

def get_guessed_word(secret_word, guessed_letters):
    return "".join(letter if letter in guessed_letters else HIDDEN_SYMBOL
                   for letter in secret_word)

def get_available_letters(guessed_letters):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letter for letter in alphabet if letter not in guessed_letters)

def hints_match(pattern, candidate):
    if len(pattern) != len(candidate):
        return False
    for p, c in zip(pattern, candidate):
        if p != HIDDEN_SYMBOL and p != c:
            return False
    return True

def show_possible_matches(pattern):
    return [word for word in WORDS if hints_match(pattern, word)]

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def hangman(secret_word):
    guessed_letters = []
    mistakes = 0
    while not is_word_guessed(secret_word, guessed_letters) and mistakes < MAX_ATTEMPTS:
        clear_screen()
        print(stages[mistakes])
        print("Word:", get_guessed_word(secret_word, guessed_letters))
        print("Available letters:", get_available_letters(guessed_letters))
        sys.stdout.write("Guess a letter or '?' for a hint: ")
        sys.stdout.flush()
        guess = sys.stdin.readline().strip().lower()
        if guess == "?":
            pattern = get_guessed_word(secret_word, guessed_letters)
            matches = show_possible_matches(pattern)
            print("Possible matches:", ", ".join(matches) or "No matches found")
            sys.stdout.write("Press Enter to continue...")
            sys.stdout.flush()
            sys.stdin.readline()
            continue
        if len(guess) != 1 or not guess.isalpha():
            continue
        if guess in guessed_letters:
            continue
        guessed_letters.append(guess)
        if guess not in secret_word:
            mistakes += 1
    clear_screen()
    print(stages[mistakes])
    if is_word_guessed(secret_word, guessed_letters):
        print("You won!")
    else:
        print(f"You lost. The word was: {secret_word}")

def main():
    secret_word = choose_word_random()
    hangman(secret_word)

if __name__ == "__main__":
    main()