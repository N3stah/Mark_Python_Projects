import sys
from google import genai

# Paste your actual key directly between these quotes:
MY_SECRET_KEY = "GEMINI_API_KEY"

if MY_SECRET_KEY == "YOUR_ACTUAL_KEY_HERE" or not MY_SECRET_KEY:
    print("❌ Error: Please open ai_assistant.py and paste your actual Gemini API key inside the script!")
    sys.exit(1)

print("--- Initializing Gemini AI Client ---")
# Feed the key directly to the Gemini Client tool
client = genai.Client(api_key=MY_SECRET_KEY)

print("🤖 AI Ready! Ask me anything (type 'quit' to exit):\n")

while True:
    user_prompt = input("You: ")
    if user_prompt.lower() == "quit":
        print("Goodbye!")
        break
        
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_prompt,
        )
        print(f"\nGemini: {response.text}\n")
        
    except Exception as e:
        print(f"An error occurred: {e}")