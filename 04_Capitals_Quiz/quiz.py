import random

# 1. A dictionary holding data as "Key": "Value" pairs
quiz_data = {
    "Kenya": "Nairobi",
    "France": "Paris",
    "Japan": "Tokyo",
    "Canada": "Ottawa",
    "Brazil": "Brasilia",
    "Australia": "Canberra"
}

# Convert the dictionary keys into a list so we can pick countries randomly
countries = list(quiz_data.keys())

print("--- Welcome to the World Capitals Quiz! ---")
print("Type 'quit' at any time to exit.\n")

score = 0
total_questions = 0

while True:
    # Pick a random country from our list
    country = random.choice(countries)
    correct_answer = quiz_data[country]
    
    user_answer = input(f"What is the capital city of {country}? ").strip()
    
    # Check if user wants to quit
    if user_answer.lower() == 'quit':
        break
        
    total_questions += 1
    
    # 2. Check the answer (using .lower() on both sides to avoid capitalization errors)
    if user_answer.lower() == correct_answer.lower():
        print("✨ Correct! Fantastic job.\n")
        score += 1
    else:
        print(f"❌ Incorrect. The correct answer is {correct_answer}.\n")

# Show final summary stats when they quit
print("\n--- Game Over ---")
if total_questions > 0:
    print(f"Your final score: {score}/{total_questions} ({int(score/total_questions * 100)}%)")
else:
    print("You didn't answer any questions!")
print("Thanks for playing!")