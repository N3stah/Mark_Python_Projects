# Python Mastery: 22-Project Portfolio 🚀

A comprehensive collection of 22 Python projects completed as a professional development assignment. This repository tracks my engineering progression starting from basic terminal operations up to multi-threaded desktop graphical interfaces utilizing database layers and public web integrations.

## 🛠 Tech Stack
* **Language:** Python 3.14
* **GUI Framework:** Tkinter
* **Database:** SQLite (SQL)
* **Networking:** Requests Library (APIs)
* **OS:** Linux Ubuntu

## ⚙️ Global Execution Details
1. Ensure you have the Python runtime environment configured.
2. Activate the virtual environment from the workspace core:
   ```bash
   source ~/Mark_Python_Projects/06_Currency_Converter/.venv/bin/activate


   📁 Project Portfolio Breakdown (00-21)
00_Test_Setup
Description: A simple validation script used to verify the correct installation of Python interpreter paths and check global environment settings.

Tech Stack: Basic console logging, system configuration verification.

01_Mad_Libs
Description: A classic word-game utility that captures user-inputted nouns, verbs, and adjectives to construct a dynamically formatted story.

Tech Stack: Standard string concatenation, console input/output handlers, and variable assignments.

02_Guessing_Game
Description: A classic interactive game where the user attempts to guess a random number between 1 and 50 with directional feedback ("too high" or "too low").

Tech Stack: random module, while loops, conditional logic (if/elif/else), and integer type casting.

03_Rock_Paper_Scissors
Description: A command-line game allowing a user to play against a computer opponent with input normalization and win/loss logic.

Tech Stack: random.choice, string method .lower(), list membership operations (in), and infinite loops with break.

04_Capitals_Quiz
Description: An educational tool that quizzes users on world capitals by randomly selecting pairs from a data set and calculating a final performance percentage.

Tech Stack: Dictionaries for data storage, random.choice, variable incrementing (score tracking), and f-string formatting.

05_To_Do_List
Description: A persistent task management utility that allows users to create and delete items in a list that is automatically saved to and loaded from a local text file.

Tech Stack: File I/O (open, read, write), list manipulation (append, pop), the os module for file path validation, and enumerate for indexing.

06_Currency_Converter
Description: A financial utility designed to handle currency conversions and inquiries using AI-driven natural language processing.

Tech Stack: Google GenAI SDK, environment variable management (python-dotenv), and REST API integration.

07_Web_Scraper
Description: An automated script that extracts quotes and author names from a public website and displays them in a cleaned terminal format.

Tech Stack: HTTP requests (requests), HTML parsing (BeautifulSoup), list slicing, and exception handling.

08_Persistent_AI_Chat
Description: A sophisticated chatbot that maintains conversation context across sessions by storing chat history in a local database.

Tech Stack: Google GenAI SDK (gemini-2.5-flash), SQL database management (sqlite3), persistent storage architecture, and modular Python imports.

09_Compound_Interest_Calculator
Description: A financial tool that calculates the total accumulated balance and net profit of an investment using the compound interest formula with robust input validation.

Tech Stack: while loops for continuous input validation, try/except blocks for error handling, and mathematical functions like pow().

10_Countdown_Timer
Description: A terminal utility that provides a real-time, formatted countdown from a user-specified number of seconds.

Tech Stack: time module, mathematical tuple unpacking (divmod), and carriage return (\r) for in-place UI updates.

11_Shopping_Cart
Description: A simple point-of-sale simulator that captures multiple food items and prices to generate a formatted receipt and total.

Tech Stack: Parallel lists, while loops for data entry, and advanced f-string float formatting (currency).

12_Concession_Stand
Description: A point-of-sale simulator for a food stand that allows users to build a cart and calculates the total cost based on a fixed menu.

Tech Stack: Dictionary lookups, list aggregation, and formatted string output (f-strings).

13_Dice_Roller
Description: A visual simulator that rolls multiple dice and displays the results using side-by-side ASCII art representations for a better user experience.

Tech Stack: Nested for loops, dictionary-based graphical mapping, and the random module.

14_Banking_Program
Description: A modular console application that simulates a standard ATM experience, allowing users to check balances, deposit funds, and perform withdrawals.

Tech Stack: Functional programming (modularizing logic into standalone definitions), conditional control flow, and local state management within a main execution loop.

15_Slot_Machine
Description: A gambling simulator where users bet virtual currency on a 3-reel system with varying payout multipliers for matching symbols.

Tech Stack: random.choice, list comprehensions for reel generation, nested conditional logic for payout calculation, and game loop mechanics.

16_Encryption_Program
Description: A security-focused utility that implements a substitution cipher to encrypt and decrypt user messages using a deterministic, shuffled character key.

Tech Stack: String manipulation, the string module, list indexing, and deterministic random seeding (random.seed).

17_Hangman_Game
Description: A word-guessing game matching single character inputs against an internal mystery vocabulary array until guesses run short.

Tech Stack: List operations, conditional testing trackers, membership parameters, string reconstruction logic.

18_Alarm_Clock
Description: A frequency synthesis script that programmatically generates a pulsing 1000Hz digital alarm sound saved in WAV format.

Tech Stack: wave module for audio file creation, struct for binary data packing, and math.sin for waveform generation.

19_Digital_Clock_Program
Description: A desktop application that provides a live-updating display of the current time, day of the week, and calendar date using a stylized GUI.

Tech Stack: GUI development (tkinter), local time formatting (time.strftime), and recursive UI refreshing with .after().

20_Stopwatch_Program
Description: A precision time-tracking tool featuring start, stop, and reset functionality with accuracy down to the centisecond (1/100th of a second).

Tech Stack: Graphical User Interface (tkinter), global state management, mathematical time conversion (divmod), and high-frequency recursion.

21_Weather_App
Description: A graphical desktop application that provides real-time weather updates via external web endpoints and logs user history tracking metrics into permanent local rows.

Tech Stack: GUI engineering (tkinter), Object-Oriented Programming (OOP), REST web APIs (requests), and local relational table persistence (sqlite3).

