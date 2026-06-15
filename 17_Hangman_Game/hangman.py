import random
from words import words

# Multi-line visual assets representing the stages of hangman
hangman_art = {
    0: ("     ",
        "     ",
        "     "),
    1: ("  o  ",
        "     ",
        "     "),
    2: ("  o  ",
        "  |  ",
        "     "),
    3: ("  o  ",
        " /|  ",
        "     "),
    4: ("  o  ",
        " /|\\ ",
        "     "),
    5: ("  o  ",
        " /|\\ ",
        " /   "),
    6: ("  o  ",
        " /|\\ ",
        " / \\ ")
}

def main():
    chosen_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    is_running = True

    print("🎮 Welcome to Python Hangman! 🎮")

    while is_running:
        # Display the visual gallows stage
        print("\n" + "-" * 20)
        for line in hangman_art[wrong_guesses]:
            print(line)
        print("-" * 20)

        # Build out the mystery word display line (e.g., _ _ _ s _ a)
        display_word = ""
        for letter in chosen_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)

        # Win Condition Check
        if "_" not in display_word:
            print(f"\n🎉 CONGRATULATIONS! You guessed the word: {chosen_word}!")
            break

        # Solicit User Guess
        guess = input("\nEnter a letter: ").lower().strip()

        # Input error validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid entry. Please enter a single alphabetical letter.")
            continue
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try another one.")
            continue

        guessed_letters.add(guess)

        # Check if the guess was wrong
        if guess not in chosen_word:
            wrong_guesses += 1
            print(f"❌ '{guess}' is not in the word.")

        # Lose Condition Check
        if wrong_guesses == len(hangman_art) - 1:
            print("\n" + "-" * 20)
            for line in hangman_art[wrong_guesses]:
                print(line)
            print("-" * 20)
            print(f"💀 GAME OVER! The word was: '{chosen_word}'")
            break

if __name__ == '__main__':
    main()