inventory = {
    "P01": {"name": "Mouse", "price": 25.0, "stock": 12},
    "P02": {"name": "Keyboard", "price": 75.5, "stock": 6},
    "P03": {"name": "USB Hub", "price": 30.0, "stock": 4},
}

while True:
    command = input("\n[show / sell / restock / report / exit]: ").strip().lower()

    if command == "exit":
        break

    elif command == "show":
        for code, p in inventory.items():
            print(f"{code}: {p['name']} | ${p['price']} | Stock: {p['stock']}")

    elif command in ("sell", "restock"):
        code = input("Code: ").strip().upper()
        if code not in inventory:
            print("Product not found.")
            continue

        qty = int(input("Quantity: "))
        if qty <= 0:
            print("Quantity must be positive.")
        elif command == "sell" and qty > inventory[code]["stock"]:
            print("Not enough stock.")
        else:
            inventory[code]["stock"] += -qty if command == "sell" else qty
            print(f"Updated {inventory[code]['name']} stock: {inventory[code]['stock']}")

    elif command == "report":
        total_stock = sum(p["stock"] for p in inventory.values())
        total_value = sum(p["price"] * p["stock"] for p in inventory.values())
        print(f"Products: {len(inventory)} | Total Stock: {total_stock} | Total Value: ${total_value:.2f}")

    else:
        print("Invalid command.")