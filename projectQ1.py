menu = {
    1: ("Chips", 20),
    2: ("Cookies", 30),
    3: ("Soda", 25),
    4: ("Juice", 35),
    5: ("Water", 10)
}

selected_items = []
total = 0

print("===== MENU =====")
for num, (item, price) in menu.items():
    print(f"{num}. {item} - ${price}")

while True:
    choice = input("\nEnter item number (or 'done'): ").lower()

    if choice == "done":
        break

    if choice.isdigit() and int(choice) in menu:
        item, price = menu[int(choice)]
        selected_items.append((item, price))
        total += price
        print(f"{item} added.")
    else:
        print("Invalid choice.")

print("\n===== RECEIPT =====")
for item, price in selected_items:
    print(f"{item}: ${price}")

print(f"\nTotal Cost: ${total}")