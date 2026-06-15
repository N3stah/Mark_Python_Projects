import random

# 1. A list of available choices
choices = ["rock", "paper", "scissors"]

print("--- Welcome to Rock, Paper, Scissors! ---")

while True:
    # Get user input and convert it to lowercase so "Rock" or "ROCK" still works
    user_choice = input("\nChoose rock, paper, or scissors (or type 'quit' to exit): ").lower()
    
    if user_choice == "quit":
        print("Thanks for playing! Goodbye.")
        break
        
    # Check if the user typed something valid
    if user_choice not in choices:
        print("Invalid choice! Please spell check your entry.")
        continue  # Skips the rest of the loop and asks them again
        
    # Computer makes a random choice from the list
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")
    
    # 2. Determine the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("🎉 You win!")
    else:
        print("💻 Computer wins!")