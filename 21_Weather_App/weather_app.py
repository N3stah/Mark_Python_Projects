import sys
import tkinter as tk
from tkinter import messagebox
import requests
import sqlite3
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather App + SQL 🌦️")
        self.root.geometry("400x600") # Adjusted slightly taller for history button
        self.root.configure(bg="#2c3e50")
        
        # 🔑 PASTE YOUR WORKING OPENWEATHERMAP API KEY HERE
        self.api_key = "YOUR_OPENWEATHERMAP_API_KEY_HERE"
        
        # Initialize SQL Database Connection
        self.init_db()
        
        self.create_widgets()

    def init_db(self):
        # Connects to database file (automatically creates it in your current project directory)
        self.conn = sqlite3.connect("weather_log.db")
        self.cursor = self.conn.cursor()
        
        # Execute raw SQL syntax to initialize our log table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT,
                temperature REAL,
                description TEXT,
                timestamp TEXT
            )
        ''')
        self.conn.commit()

    def create_widgets(self):
        # Title Label
        title_label = tk.Label(
            self.root, 
            text="Weather App", 
            font=("Helvetica", 28, "bold"), 
            bg="#2c3e50", 
            fg="#ecf0f1"
        )
        title_label.pack(pady=20)

        # City Input Entry Frame
        input_frame = tk.Frame(self.root, bg="#2c3e50")
        input_frame.pack(pady=10)

        self.city_entry = tk.Entry(
            input_frame, font=("Helvetica", 16), width=18, justify="center"
        )
        self.city_entry.pack(side=tk.LEFT, padx=5)
        self.city_entry.focus()

        # Get Weather Button
        get_weather_btn = tk.Button(
            input_frame, 
            text="Get Weather", 
            font=("Helvetica", 12, "bold"), 
            bg="#3498db", 
            fg="white", 
            activebackground="#2980b9", 
            activeforeground="white",
            command=self.get_weather
        )
        get_weather_btn.pack(side=tk.LEFT, padx=5)

        # Temperature Display Label
        self.temperature_label = tk.Label(
            self.root, text="", font=("Helvetica", 50, "bold"), bg="#2c3e50", fg="#e74c3c"
        )
        self.temperature_label.pack(pady=10)

        # Weather Emoji Label
        self.emoji_label = tk.Label(
            self.root, text="", font=("Segoe UI Emoji", 75), bg="#2c3e50"
        )
        self.emoji_label.pack(pady=10)

        # Description Label
        self.description_label = tk.Label(
            self.root, text="", font=("Helvetica", 18, "italic"), bg="#2c3e50", fg="#ecf0f1"
        )
        self.description_label.pack(pady=10)

        # 📜 View History Button (SQL Read Trigger)
        history_btn = tk.Button(
            self.root,
            text="📜 View Database Log (SQL)",
            font=("Helvetica", 11, "bold"),
            bg="#7f8c8d",
            fg="white",
            activebackground="#95a5a6",
            activeforeground="white",
            command=self.show_history
        )
        history_btn.pack(side=tk.BOTTOM, pady=25)

    def get_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            self.display_error("Bad Request\nPlease check your input")
            return

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"

        try:
            response = requests.get(url)

            if response.status_code == 404:
                self.display_error("City not found!")
                return
            elif response.status_code == 400:
                self.display_error("Bad Request\nPlease check your input")
                return

            weather_data = response.json()

            temperature = weather_data["main"]["temp"]
            weather_id = weather_data["weather"][0]["id"]
            description = weather_data["weather"][0]["description"].title()

            # Update UI labels with API response values
            self.temperature_label.config(text=f"{round(temperature)}°C", font=("Helvetica", 50, "bold"))
            self.description_label.config(text=description, fg="#ecf0f1")
            self.emoji_label.config(text=self.get_weather_emoji(weather_id))

            # 🗳️ SQL Data Entry Command (Logs the raw string data into database permanently)
            self.log_to_database(weather_data["name"], temperature, description)

        except requests.exceptions.ConnectionError:
            self.display_error("Network connection error")

    def log_to_database(self, city, temp, desc):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Executing a standard SQL INSERT command using binding tuples to prevent security vulnerabilities
        self.cursor.execute('''
            INSERT INTO weather_history (city, temperature, description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (city, temp, desc, now))
        self.conn.commit()

    def show_history(self):
        # Executing a standard SQL SELECT command tracking data logs in reverse chronological sequence
        self.cursor.execute("SELECT city, temperature, description, timestamp FROM weather_history ORDER BY id DESC LIMIT 5")
        rows = self.cursor.fetchall()
        
        if not rows:
            messagebox.showinfo("SQL Log", "The database is empty! Search some valid cities first.")
            return
            
        history_text = "Last 5 Database Records (SQL):\n\n"
        for row in rows:
            history_text += f"📍 {row[0]} | {round(row[1])}°C | {row[2]}\n⏰ Logged: {row[3]}\n{'-'*38}\n"
            
        messagebox.showinfo("SQL Log Viewer", history_text)

    def get_weather_emoji(self, weather_id):
        if 200 <= weather_id <= 232: return "⛈️"
        elif 300 <= weather_id <= 321: return "🌧️"
        elif 500 <= weather_id <= 531: return "🌧️"
        elif 600 <= weather_id <= 622: return "❄️"
        elif 701 <= weather_id <= 781: return "🌫️"
        elif weather_id == 800: return "☀️"
        elif 801 <= weather_id <= 804: return "☁️"
        return ""

    def display_error(self, message):
        self.temperature_label.config(text=message, font=("Helvetica", 16, "bold"))
        self.emoji_label.config(text="")
        self.description_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()