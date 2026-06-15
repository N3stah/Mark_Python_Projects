from tkinter import *

def start():
    global running
    if not running:
        update()
        running = True

def stop():
    global running
    if running:
        stopwatch_label.after_cancel(update_time)
        running = False

def reset():
    global running
    if running:
        stopwatch_label.after_cancel(update_time)
        running = False
    global count
    count = 0
    stopwatch_label.config(text="00:00:00:00")

def update():
    global count
    count += 1
    
    # Math logic for Centiseconds (1/100th of a second)
    # count increments every 10ms, so 100 counts = 1 second
    centiseconds = count % 100
    seconds = int(count / 100) % 60
    minutes = int(count / 6000) % 60
    hours = int(count / 360000)
    
    # Format to include the extra 2-digit field
    stopwatch_label.config(text=f"{hours:02}:{minutes:02}:{seconds:02}:{centiseconds:02}")
    
    global update_time
    # Update every 10ms for a "mini second" feel
    update_time = stopwatch_label.after(10, update)

# Window Setup
window = Tk()
window.title("Mark's Precision Stopwatch")
window.configure(bg="black")

running = False
count = 0

# Styled Label
stopwatch_label = Label(window, text="00:00:00:00", font=("Consolas", 60), fg="#00FF00", bg="black")
stopwatch_label.pack(pady=20)

# Button Frame
frame = Frame(window, bg="black")
frame.pack(pady=10)

start_button = Button(frame, text="Start", font=("Arial", 15), width=8, command=start)
start_button.pack(side=LEFT, padx=5)

stop_button = Button(frame, text="Stop", font=("Arial", 15), width=8, command=stop)
stop_button.pack(side=LEFT, padx=5)

reset_button = Button(frame, text="Reset", font=("Arial", 15), width=8, command=reset)
reset_button.pack(side=LEFT, padx=5)

window.mainloop()