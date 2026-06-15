# Bro Code Python Full Course — Project: Dice Roller Program
import random

# Define ASCII art layouts for all 6 faces of a standard die inside a dictionary
dice_art = {
    1: ("●       ●",
        "    ●    ",
        "●       ●"),
    2: ("●       ●",
        "  ●   ●  ",
        "●       ●"),
    3: ("●       ●",
        "●   ●   ●",
        "●       ●"),
    4: ("●   ●   ●",
        "  ●   ●  ",
        "●   ●   ●"),
    5: ("●   ●   ●",
        "●   ●   ●",
        "●   ●   ●"),
    6: ("●   ●   ●",
        "● ● ● ● ●",
        "●   ●   ●")
}

rolls = []
total = 0

# 1. Ask how many dice the user wants to throw simultaneously
try:
    num_of_dice = int(input("How many dice would you like to roll? "))
except ValueError:
    print("Please enter a valid whole number.")
    exit()

# 2. Roll random integers between 1 and 6 for each request
for i in range(num_of_dice):
    roll = random.randint(1, 6)
    rolls.append(roll)
    total += roll

print("\n--- ROLLING DICE ---")

# 3. Print the top, middle, and bottom lines of the ASCII faces side-by-side
for row in range(3):
    for roll in rolls:
        print(dice_art[roll][row], end="    ")
    print()  # Move to the next row line down

# 4. Print the raw numeric breakdown summary
print(f"\nResulting breakdown: {rolls}")
print(f"Total Combined Value: {total}")