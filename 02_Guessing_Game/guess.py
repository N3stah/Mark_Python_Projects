import random

# 1. Generate a random number between 1 and 50
secret_number = random.randint(1, 50)
attempts = 0

print("--- Welcome to the Number Guessing Game! ---")
print("I am thinking of a number between 1 and 50.")

# 2. Start a loop that keeps going until the user guesses right
while True:
    # Get the user's guess and convert it from text to a whole number (integer)
    guess = int(input("\nTake a guess: "))
    attempts += 1  # Track how many tries it takes
    
    # 3. Check the guess
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"🎉 Awesome job! You guessed it in {attempts} attempts!")
        break  # This breaks out of the loop and ends the game