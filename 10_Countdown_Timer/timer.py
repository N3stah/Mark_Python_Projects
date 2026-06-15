import time

# 1. Ask user for input in seconds
my_time = int(input("Enter the time in seconds: "))

print("\n--- Countdown Commencing ---")

# 2. Use a reverse range loop: range(start, stop, step)
# Counts from my_time down to 0, decreasing by 1 each iteration
for x in range(my_time, -1, -1):
    
    # divmod(x, 60) divides x by 60 and returns a tuple: (quotient, remainder)
    minutes, seconds = divmod(x, 60)
    hours, minutes = divmod(minutes, 60)
    
    # \r is the carriage return. It returns the cursor to the start of the line.
    # end="\r" prevents Python from jumping to a new line on the next print.
    print(f"{hours:02}:{minutes:02}:{seconds:02}", end="\r")
    
    # Pause execution for exactly 1 second
    time.sleep(1)

print("\n⏰ TIME'S UP! ⏰")