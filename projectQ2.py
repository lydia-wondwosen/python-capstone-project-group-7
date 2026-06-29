groceries = {
    "apple": 10,
    "banana": 5,
    "milk": 25,
    "bread": 20,
    "eggs": 15
}

cart = {}

while True:
    item = input("\nEnter item name (or 'checkout'): ").lower()

    if item == "checkout":
        break

    if item in groceries:
        qty = int(input("Quantity: "))

        if item in cart:
            cart[item] += qty
        else:
            cart[item] = qty
    else:
        print("Item not found.")

print("\n===== FINAL BILL =====")

total = 0

for item, qty in cart.items():
    subtotal = groceries[item] * qty
    total += subtotal

    print(
        f"{item.title()} | Qty: {qty} | "
        f"Unit Price: ${groceries[item]} | "
        f"Subtotal: ${subtotal}"
    )

print(f"\nTotal Amount: ${total}")