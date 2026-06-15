# Bro Code Python Full Course — Project: Concession Stand Program

# 1. Define the menu using a Dictionary {Key: Value}
menu = {
    "popcorn": 6.00,
    "soda": 3.25,
    "chips": 2.50,
    "pretzel": 4.00,
    "candy": 3.00
}

cart = []
total = 0

print("--------- MENU ---------")
# .items() returns both the key and value during a loop
for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("------------------------\n")

# 2. Gather user choices
while True:
    food = input("Select an item (q to quit): ").strip().lower()
    if food == "q":
        break
    # Check if the entered food exists as a valid Key inside our menu dictionary
    elif menu.get(food) is not None:
        cart.append(food)
    else:
        print("Sorry, that item is not on the menu.")

print("\n----- YOUR ORDER -----")

# 3. Calculate total by looking up prices dynamically from the menu keys
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print(f"\n\nTotal amount due is: ${total:.2f}")