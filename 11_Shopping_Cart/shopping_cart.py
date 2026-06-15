# Bro Code Python Full Course — Project: Shopping Cart Program

foods = []
prices = []
total = 0

# 1. Loop infinitely to gather items until the user chooses to break
while True:
    food = input("Enter a food to buy (q to quit): ").strip()
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of {food}: $"))
        foods.append(food)
        prices.append(price)

print("\n----- YOUR CART -----")

# 2. Iterate through your lists to display your items cleanly
for food in foods:
    print(food, end=" ")

# 3. Sum up the prices collection
for price in prices:
    total += price

print(f"\n\nYour total is: ${total:,.2f}")