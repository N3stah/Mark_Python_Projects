import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Import the database functions we built in database.py
import database

# 1. Look back at Project 6's folder to read your hidden .env key file
dotenv_path = os.path.expanduser("~/Mark_Python_Projects/06_Currency_Converter/.env")
load_dotenv(dotenv_path=dotenv_path)

MY_SECRET_KEY = os.getenv("GEMINI_API_KEY")

if not MY_SECRET_KEY:
    print("❌ Error: Could not find GEMINI_API_KEY. Please verify your .env file path.")
    sys.exit(1)

# 2. Initialize our SQLite infrastructure
database.init_db()

print("--- Initializing Persistent Gemini AI Client ---")
try:
    client = genai.Client(api_key=MY_SECRET_KEY)
except Exception as e:
    print(f"❌ Failed to initialize client: {e}")
    sys.exit(1)

print("🤖 Chat System Active! Type 'quit' to exit.")
print("💡 Fun fact: I will remember what you tell me, even if you close this terminal!\n")

while True:
    user_prompt = input("You: ").strip()
    if not user_prompt:
        continue
    if user_prompt.lower() == "quit":
        print("Goodbye!")
        break

    try:
        # 3. Pull the last 10 messages from the database to build our context memory
        raw_history = database.get_chat_history(limit=10)
        
        # Convert the raw database rows into objects the GenAI SDK recognizes
        formatted_history = []
        for msg in raw_history:
            formatted_history.append(
                types.Content(role=msg["role"], parts=[types.Part.from_text(text=msg["parts"][0])])
            )

        # 4. Append our current live prompt to the ongoing conversation structure
        formatted_history.append(
            types.Content(role="user", parts=[types.Part.from_text(text=user_prompt)])
        )

        # 5. Send the entire conversation history to the model using gemini-2.5-flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=formatted_history,
        )

        print(f"\nGemini: {response.text}\n")

        # 6. PERSISTENCE: Save both sides of the conversation to SQLite for next time
        database.save_message(role="user", content=user_prompt)
        database.save_message(role="model", content=response.text)

    except Exception as e:
        print(f"\n❌ System Alert: {e}\n")