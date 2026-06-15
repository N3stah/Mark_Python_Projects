# --- Bro Code Track: — Compound Interest Calculator ---

principle = 0
rate = 0
time = 0

# 1. Validate Principle Input using continuous while loops
while principle <= 0:
    try:
        principle = float(input("Enter the principle amount (KES/USD): "))
        if principle <= 0:
            print("Principle must be greater than zero.\n")
    except ValueError:
        print("Invalid input. Please enter a numerical value.\n")

# 2. Validate Interest Rate Input
while rate <= 0:
    try:
        rate = float(input("Enter the interest rate (%): "))
        if rate <= 0:
            print("Interest rate must be greater than zero.\n")
    except ValueError:
        print("Invalid input. Please enter a numerical value.\n")

# 3. Validate Time Input
while time <= 0:
    try:
        time = int(input("Enter the time period in years: "))
        if time <= 0:
            print("Time period must be greater than zero.\n")
    except ValueError:
        print("Invalid input. Please enter a whole number.\n")

# 4. Perform the Compound Interest Formula: A = P * (1 + R/100)^T
total = principle * pow((1 + rate / 100), time)

print("\n--- Financial Calculation Investment Summary ---")
print(f"Initial Investment (Principle): {principle:,.2f}")
print(f"Estimated Interest Rate:         {rate}%")
print(f"Time Horizon:                   {time} years")
print(f"Total Accumulated Balance:      {total:,.2f}")
print(f"Net Profit Earned:              {(total - principle):,.2f}")