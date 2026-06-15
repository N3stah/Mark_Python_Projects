from tkinter import *
from time import *

def update_clock():
    # Fetch and format current time (12-hour format, minutes, seconds, AM/PM)
    time_string = strftime("%I:%M:%S %p")
    time_label.config(text=time_string)

    # Fetch and format the current day of the week
    day_string = strftime("%A")
    day_label.config(text=day_string)

    # Fetch and format the current date
    date_string = strftime("%B %d, %Y")
    date_label.config(text=date_string)

    # Call this function again after 1000 milliseconds (1 second)
    window.after(1000, update_clock)

# Initialize the main window
window = Tk()
window.title("Bro Code Digital Clock")
window.configure(bg="black")

# Create and style the time display
time_label = Label(window, font=("Arial", 50, "bold"), fg="#00FF00", bg="black")
time_label.pack(pady=(10, 0))

# Create and style the day display
day_label = Label(window, font=("Consolas", 20), fg="#FFFFFF", bg="black")
day_label.pack()

# Create and style the date display
date_label = Label(window, font=("Arial", 18), fg="#888888", bg="black")
date_label.pack(pady=(0, 10))

# Start the continuous update loop
update_clock()

# Run the application
window.mainloop()