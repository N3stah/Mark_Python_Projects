import os
import sys
from google import genai
from dotenv import load_dotenv

# 1. Load the variables from the local hidden .env file
load_dotenv()

# 2. Extract the key safely out of your system environment
MY_SECRET_KEY = os.getenv("GEMINI_API_KEY")

if not MY_SECRET_KEY:
    print("❌ Error: Could not find GEMINI_API_KEY in your .env file.")
    sys.exit(1)

print("--- AI Currency & Financial Assistant (Secure Mode) ---")

try:
    # 3. Initialize the Google GenAI SDK Client with the secure key
    client = genai.Client(api_key=MY_SECRET_KEY)
except Exception as e:
    print(f"❌ Initialization Error: {e}")
    sys.exit(1)

print("🤖 AI Ready! Ask me about currency conversions (type 'quit' to exit):\n")

while True:
    user_prompt = input("You: ").strip()
    
    if not user_prompt:
        continue
        
    if user_prompt.lower() == "quit":
        print("Goodbye!")
        break
        
    try:
        # 4. Generate content utilizing the gemini-2.0-flash model
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=f"You are a currency and financial conversion assistant. Process this request: {user_prompt}"
        )
        print(f"\nGemini: {response.text}\n")
        
    except Exception as e:
        print(f"\n❌ Generation Error: {e}\n")